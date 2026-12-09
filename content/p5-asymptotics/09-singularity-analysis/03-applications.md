---
title: Trees, path length and the square-root law
follows: "6.2.2"
sources: [FlSe09, Knu97, Knu98, GrKn90]
reads_with: [FlSe09:B.1, FlSe09:B.2, GrKn90:3]
requires: [P3, P4, P5.4, P5.7, P5.8]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Trees, path length and the square-root law

### Statement

A rooted tree is built from a root and a set or sequence of smaller trees, and when the choices at the root are counted by a series $\varphi$ with nonnegative coefficients, the generating function $y(z) = \sum y_nz^n$ of the trees by size satisfies one equation, $y = z\varphi(y)$. Theorem P3.9.11 shows that for $\varphi(0) \ne 0$ this equation has exactly one solution that is a power series with $y(0) = 0$. The equation is implicit, so $y$ has no closed form in general. The behaviour of $y$ at its dominant singularity can be read from the equation, and it is the same in almost all cases: a square root.

**Definition P5.9.37 (tree equation).** Let $\varphi(u) = \sum_{k \ge 0}\varphi_ku^k$ be a power series with $\varphi_k \ge 0$ for all $k$ and $\varphi_0 > 0$. The series $y(z) = \sum_{n \ge 1}y_nz^n$ with $y = z\varphi(y)$ is called the solution of the tree equation of $\varphi$.

Node: none · Lean: no statement in the project (not yet stated).

**Example P5.9.38.** Let $\varphi(u) = (1+u)^2$. In a binary tree every node has a left and a right place, each of which is filled with a subtree or left empty, and the tree equation reads $y = z(1+y)^2$. Then $1 + y$ satisfies the equation $C = 1 + zC^2$ of the Catalan generating function, so $y_n = C_n = \frac1{n+1}\binom{2n}{n}$ for $n \ge 1$: the number of binary trees with $n$ nodes.

**Example P5.9.39.** Let $\varphi(u) = 1/(1-u)$. A plane tree is a root with an ordered, possibly empty, list of subtrees, so $y = z/(1-y)$. Then $y_n = C_{n-1}$ is the number of plane trees with $n$ nodes. For $\varphi(u) = e^u$ the root carries an unordered set of subtrees, the nodes are labelled and $y_n = n^{n-1}/n!$ counts rooted labelled trees on $n$ nodes, divided by $n!$.

The shape of $y$ near its singularity is governed by a number $\tau$ defined from $\varphi$, and the hypotheses of the next theorem say that $\tau$ exists and that no periodicity interferes.

**Theorem P5.9.40 (the square-root law).** Let $\varphi$ be as in the Definition, with radius of convergence $R \le \infty$, and suppose that

- (H1) $\varphi_1 > 0$ and $\varphi_k > 0$ for some $k \ge 2$,
- (H2) there is a number $\tau$ with $0 < \tau < R$ and $\tau\varphi'(\tau) = \varphi(\tau)$.

Put $\rho = \tau/\varphi(\tau)$ and $a = \sqrt{2\varphi(\tau)/\varphi''(\tau)}$. Then the solution $y$ of the tree equation has the following properties.

1. The radius of convergence of $y$ is $\rho$, the series $\sum y_n\rho^n$ converges, and $y(\rho) = \tau$.
2. The function $y(\rho w)$ is Delta-analytic, and as $w \to 1$ in a Delta-domain, $y(\rho w) = \tau - a\sqrt{1-w} + O(1-w)$. More precisely, $y(\rho w) = \tau - a\sqrt{1-w} + b(1-w) + O(|1-w|^{3/2})$ for some $b$.
3. $$y_n = \sqrt{\frac{\varphi(\tau)}{2\pi\varphi''(\tau)}}\;\rho^{-n}\,n^{-3/2}\Bigl(1 + O\bigl(n^{-1}\bigr)\Bigr)\qquad(n \to \infty).$$

Node: none · Lean: not yet stated

The number $\tau$ in (H2) is unique when it exists, and it exists for every polynomial $\varphi$ of degree at least $2$ (Exercise 3). The condition (H1) is a convenient sufficient condition and not a necessary one. Its second half excludes the polynomials $\varphi$ of degree $1$, whose solution is a rational function. Its first half excludes periodicity: for $\varphi(u) = 1 + u^2$ the trees have only odd sizes, as in Example P5.9.49 below. But $\varphi_1 = 0$ does not by itself cause periodicity: for $\varphi(u) = 1 + u^2 + u^3$ the sizes $1$, $3$ and $4$ already occur, and the conclusions of the theorem still hold, with a proof that replaces the two terms $y_1z_0$, $y_2z_0^2$ of Step 2 by $y_1z_0$, $y_3z_0^3$ and $y_4z_0^4$, which have the same argument only if $z_0^2 > 0$ and $z_0^3 > 0$, that is, only if $z_0 > 0$. The equation $\tau\varphi'(\tau) = \varphi(\tau)$ says that the implicit function theorem fails at the point $(\rho, \tau)$ of the equation $y = z\varphi(y)$, so that $y$ cannot be continued analytically there. When no such $\tau$ exists, $y$ is singular only where $\varphi$ is, at $R$, and $y_n$ behaves differently (Exercise 3).

A second application deals with a parameter of a tree. The internal path length of a binary tree is the sum over its nodes of the distance to the root, where the root has distance $0$. It is the total cost of searching for every key in a binary search tree.

**Theorem P5.9.41 (path length of binary trees).** Let $P_n$ be the sum of the internal path lengths over all $C_n$ binary trees with $n$ nodes. Then
$$P_n = 4^n - (3n+1)\,C_n = 4^n - 3\binom{2n}{n} + 2C_n.$$
The mean internal path length $P_n/C_n$ of a binary tree with $n$ nodes is
$$\frac{P_n}{C_n} = \sqrt\pi\,n^{3/2} - 3n + \frac{9\sqrt\pi}{8}\,n^{1/2} - 1 + O\bigl(n^{-1/2}\bigr).$$

Node: none · Lean: not yet stated

These are Theorem P4.8.72 and Corollary P4.8.75, which P4 proves by counting the nodes level by level. The proof below reaches the same formulas from one functional equation, which is the route that extends to every simply generated family.

The third application is the cost of binary search trees and of quicksort under the random permutation model. The recurrences are the ones of TAOCP Sections 5.2.2 and 6.2.2, and the transfer theorem produces the leading terms from the generating function. Let $H_n = 1 + \frac12 + \cdots + \frac1n$.

**Theorem P5.9.42 (random binary search trees and quicksort).** Let $I_n$ be the average internal path length of the binary search tree built by inserting a random permutation of $n$ keys, and let $A_n$ be the average number of comparisons of quicksort on $n$ distinct keys in the form where partitioning costs $n + 1$. They are determined by
$$I_0 = A_0 = 0,\qquad I_n = n - 1 + \frac2n\sum_{k=0}^{n-1}I_k,\qquad A_n = n + 1 + \frac2n\sum_{k=0}^{n-1}A_k\qquad(n \ge 1).$$
Then $I_n = 2(n+1)H_n - 4n$ and $A_n = 2(n+1)H_n - 2n$, and
$$I_n = 2n\ln n + (2\gamma - 4)n + 2\ln n + 2\gamma + 1 + O\bigl(n^{-1}\bigr),\qquad A_n = I_n + 2n.$$
Here $\gamma$ is Euler's constant. The generating functions are $\sum I_nz^n = 2(L(z) - z)/(1-z)^2$ and $\sum A_nz^n = 2L(z)/(1-z)^2$.

Node: none · Lean: not yet stated

The closed form of $I_n$ is Theorem P4.8.19, and it is also the mean of quicksort with partitioning cost $n - 1$ in Theorem P4.8.40; P4 obtains it from the ancestor rule and from summation factors. The point here is that the generating functions show the shape $L(z)/(1-z)^2$ at once, and the transfer theorem reads off $2n\ln n$ without solving the recurrence.

The height of a tree, the largest depth of a node, is a maximum and not a sum, and its mean is not the coefficient of one algebraic function. For plane trees the generating functions of the trees of bounded height are rational, and their sum over the height has a singularity of a new type at $z = \frac14$, which the transfer theorem still handles.

**Theorem P5.9.43 (height of plane trees).** Let $\mathrm{E}H_n$ be the mean height, measured in edges, of a plane tree chosen uniformly among the $C_{n-1}$ plane trees with $n$ nodes. Then
$$\mathrm{E}H_n = \sqrt{\pi n} - \frac32 + O\bigl(n^{-1/2}\ln n\bigr).$$
More precisely, with $z = u/(1+u)^2$ and $d(k)$ the number of divisors of $k$,
$$\sum_{n \ge 1}C_{n-1}\,\mathrm{E}H_n\,z^n = \frac{1-u}{1+u}\sum_{k \ge 2}\bigl(d(k) - 1\bigr)u^k.$$

Node: none · Lean: not yet stated

The leading term $\sqrt{\pi n}$ is twice the mean depth $\frac12\sqrt{\pi n}$ of a node (Exercise 5). For binary trees with $n$ nodes the mean height is asymptotic to $2\sqrt{\pi n}$, again twice the mean depth $\sqrt{\pi n}$ of Corollary P4.8.75, and for rooted labelled trees it is asymptotic to $\sqrt{2\pi n}$; both are quoted here without proof.

The last application counts trees without labels and without an order on the children, where the tree equation involves $y(z^2)$, $y(z^3)$, and so on. These terms are analytic in a larger disc, and the square-root law survives.

**Theorem P5.9.44 (Otter).** Let $T_n$ be the number of rooted trees and $F_n$ the number of free trees with $n$ unlabelled nodes, and let $T(z) = \sum_nT_nz^n$. Then
$$T(z) = z\exp\Bigl(\sum_{k \ge 1}\frac{T(z^k)}{k}\Bigr),\qquad \sum_nF_nz^n = T(z) - \frac12T(z)^2 + \frac12T(z^2).$$
The radius of convergence $\rho = 0.33832\,18569\ldots$ of $T$ is the solution of $\rho A(\rho) = 1/e$, where $A(z) = \exp\bigl(\sum_{k \ge 2}T(z^k)/k\bigr)$, and $T(\rho) = 1$. With $\kappa = 1 + \rho A'(\rho)/A(\rho)$ and $a = \sqrt{2\kappa}$,
$$T_n \sim C\rho^{-n}n^{-3/2},\qquad F_n \sim D\rho^{-n}n^{-5/2},\qquad C = \frac{a}{2\sqrt\pi} = 0.43992\,40126\ldots,\qquad D = 2\pi C^3 = 0.53494\,96061\ldots.$$

Node: none · Lean: not yet stated

So $1/\rho = 2.95576\,52857\ldots$ is the growth rate of both counts, and $T_n/F_n \sim (C/D)\,n = 0.8224\,n$: a free tree with $n$ nodes has on average about $0.82\,n$ inequivalent choices of a root, against $n$ for a tree whose only automorphism is the identity.

### Proof

*Proof of the square-root law.* Write $\psi(x) = x/\varphi(x)$ for $0 \le x < R$ and $g(x) = \varphi(x) - x\varphi'(x)$.

*Step 1: the shape of $\psi$.* By (H1) $\varphi''(x) > 0$ for $x > 0$, since $\varphi''(x) = \sum_{k \ge 2}k(k-1)\varphi_kx^{k-2}$ has a positive term. So $g'(x) = -x\varphi''(x) < 0$ for $x > 0$ and $g$ is strictly decreasing on $[0, R)$, with $g(0) = \varphi_0 > 0$. By (H2) $g(\tau) = 0$, so $g > 0$ on $[0, \tau)$ and $\tau$ is unique. Since $\psi' = g/\varphi^2$, the function $\psi$ is strictly increasing on $[0, \tau]$, from $0$ to $\psi(\tau) = \rho$, with $\psi'(\tau) = 0$. Differentiating again and using $g(\tau) = 0$, $\psi''(\tau) = g'(\tau)/\varphi(\tau)^2 = -\tau\varphi''(\tau)/\varphi(\tau)^2 < 0$. Write $s(x)$ for the inverse of $\psi$ on $[0, \rho]$; it maps $[0, \rho]$ onto $[0, \tau]$. Also $\rho\varphi'(\tau) = \tau\varphi'(\tau)/\varphi(\tau) = 1$.

*Step 2: positivity.* The coefficient of $z^n$ in $z\varphi(y)$ is a polynomial with nonnegative coefficients in $y_1, \dots, y_{n-1}$, so $y_n \ge 0$ by induction. Also $y_1 = \varphi_0 > 0$ and $y_2 = \varphi_0\varphi_1 > 0$ by (H1). For a complex $z_0$ at which the series converges absolutely, $|y(z_0)| \le \sum y_n|z_0|^n = y(|z_0|)$, with equality only if all the terms $y_nz_0^n$ with $y_n \ne 0$ have the same argument. The terms $y_1z_0$ and $y_2z_0^2$ have the same argument only if $z_0 > 0$. Hence $|y(z_0)| < y(|z_0|)$ whenever $z_0$ is not a positive real number. This is used on the circle $|z_0| = \rho$, where Step 3 shows that the series converges absolutely.

*Step 3: the radius and the value at $\rho$.* Let $Y_0 = 0$ and $Y_{k+1}(x) = x\varphi(Y_k(x))$ for $0 \le x \le \rho$, as long as $Y_k(x) < R$. If $Y_k(x) \le s(x)$ then $Y_{k+1}(x) \le x\varphi(s(x)) = \psi(s(x))\varphi(s(x)) = s(x)$, since $\varphi$ is increasing on $[0, \infty)$; so by induction all $Y_k(x) \le s(x) \le \tau < R$. As a function of $x$ each $Y_k$ is a power series with nonnegative coefficients, and its coefficients of order up to $k$ are $y_1, \dots, y_k$, because $y - Y_k = O(z^{k+1})$ by the iteration. Hence $\sum_{n \le k}y_nx^n \le Y_k(x) \le \tau$ for all $k$ and all $x \le \rho$. So $\sum_ny_n\rho^n \le \tau$, the radius is at least $\rho$, and $y$ is continuous on $|z| \le \rho$ with $y(\rho) \le \tau$. At $x = \rho$ the identity $y(x) = x\varphi(y(x))$ holds by continuity of both sides on $[0, \rho]$, that is, $\psi(y(\rho)) = \rho = \psi(\tau)$, and $\psi$ is injective on $[0, \tau]$; so $y(\rho) = \tau$. The strict monotonicity of $y$ on $[0, \rho]$ (all $y_n \ge 0$, $y_1 > 0$) gives $y(x) < \tau$ for $x < \rho$.

*Step 4: the expansion at $\rho$.* The function $\psi$ is analytic near $\tau$, because $\tau < R$ and $\varphi(\tau) \ne 0$. By Taylor's theorem and $\psi'(\tau) = 0$ one has $1 - \psi(x)/\rho = (\tau - x)^2E(x)$ with $E$ analytic near $\tau$ and $E(\tau) = -\psi''(\tau)/(2\rho) > 0$. The function $w(x) = (\tau - x)\sqrt{E(x)}$ is analytic near $\tau$ and has $w'(\tau) = -\sqrt{E(\tau)} \ne 0$, so it has an analytic inverse: there are $s_0 > 0$ and an analytic function $Y$ on $|s| < s_0$ with $Y(0) = \tau$ and $w(Y(s)) = s$. Also $Y'(0) = -1/\sqrt{E(\tau)}$, and
$$\frac1{E(\tau)} = \frac{2\rho}{-\psi''(\tau)} = \frac{2\tau\varphi(\tau)^2}{\varphi(\tau)\,\tau\,\varphi''(\tau)} = \frac{2\varphi(\tau)}{\varphi''(\tau)},$$
so $Y'(0) = -a$. Now let $z$ be in the disc $|z| < \rho$ and so close to $\rho$ that $y(z)$ lies in the region where $w$ is defined; this is possible because $y$ is continuous at $\rho$ with $y(\rho) = \tau$. The equation $y = z\varphi(y)$ reads $\psi(y) = z$, that is, $1 - z/\rho = w(y(z))^2$. So $w(y(z)) = \pm\sqrt{1 - z/\rho}$ with the principal root. The sign is locally constant on the connected set $\{|z| < \rho,\ |z - \rho| < \varepsilon\}$ (the intersection of two discs), because the two candidates differ everywhere there ($1 - z/\rho \ne 0$). For real $x$ in this set, $y(x) < \tau$ so $w(y(x)) > 0$ and the sign is $+$. Hence $w(y(z)) = \sqrt{1 - z/\rho}$ and
$$y(z) = Y\bigl(\sqrt{1 - z/\rho}\bigr) = \tau - a\sqrt{1 - z/\rho} + b\,(1 - z/\rho) + O\bigl(|1 - z/\rho|^{3/2}\bigr),$$
where $b = Y''(0)/2$. The right side is an analytic function of $z$ on the disc $|z - \rho| < \varepsilon$ cut along $[\rho, \rho + \varepsilon)$, because $\sqrt{1 - z/\rho}$ is, and $Y$ is analytic. So the identity defines an analytic continuation of $y$ to this slit disc. As $\sqrt{1 - z/\rho}$ is not analytic at $\rho$ and $a \ne 0$, the function $y$ is not analytic at $\rho$, and the radius of convergence is exactly $\rho$.

*Step 5: no other singularity on the circle.* Let $|z_0| = \rho$ and $z_0 \ne \rho$ and put $y_0 = y(z_0)$. By Step 2 and Step 3, $|y_0| < y(\rho) = \tau < R$. The function $F(z, v) = v - z\varphi(v)$ is analytic near $(z_0, y_0)$, $F(z_0, y_0) = 0$, and
$$|z_0\varphi'(y_0)| \le \rho\varphi'(|y_0|) < \rho\varphi'(\tau) = 1,$$
because $\varphi'$ is strictly increasing by (H1). So $\partial F/\partial v = 1 - z_0\varphi'(y_0) \ne 0$. By the analytic implicit function theorem there is an analytic function $\tilde y$ on a disc $N(z_0)$ with $F(z, \tilde y(z)) = 0$ and $\tilde y(z_0) = y_0$, and it is the only solution of $F = 0$ near $(z_0, y_0)$. For $z \in N(z_0)$ with $|z| < \rho$ and $z$ near $z_0$, $y(z)$ is near $y_0$ by continuity and solves the equation, so $y = \tilde y$ there, and by the identity theorem on the connected set $N(z_0) \cap \{|z| < \rho\}$ (a disc cut by a chord) $y = \tilde y$ on all of it. If two such discs overlap, the overlap contains a point of the segment between their centres, which lies in $|z| < \rho$, so the two continuations agree on the overlap. Cover the compact set $\{|z| = \rho,\ |z - \rho| \ge \varepsilon/2\}$ by finitely many discs $N(z_j)$. Then $y$ continues analytically to $U = \{|z| < \rho\} \cup \bigcup_jN(z_j)$, and since $U$ is open and contains the compact set $K = \{|z| \le \rho,\ |z - \rho| \ge \varepsilon/2\}$, it contains all points within some distance $r > 0$ of $K$.

The continuation $Y(\sqrt{1 - z/\rho})$ of Step 4 is defined on the slit disc $\{|z - \rho| < \varepsilon\} \setminus [\rho, \rho + \varepsilon)$. On the part $\{\varepsilon/2 < |z - \rho| < \varepsilon,\ |z| < \rho + r/2\}$ of the slit disc, which lies in $U$, the two continuations are both analytic, they agree on $|z| < \rho$, and the set is connected (an annular sector that is cut only near the slit) and meets $|z| < \rho$; so they agree throughout. Therefore $y$ is analytic on the union of $U$ and the slit disc. This union contains $\rho\,\Delta(\pi/4, \eta')$ for $\eta' > 0$ small enough: a point of this domain either lies in the slit disc or has $|z - \rho| \ge \varepsilon$ and $|z| < \rho(1 + \eta')$, so it is within $\rho\eta'$ of a point of $K$ and lies in $U$ when $\rho\eta' < r$. This proves the first claim of part 2. Together with Step 4 it also shows that the radius is exactly $\rho$, which completes part 1.

*Step 6: the coefficients.* The function $f(w) = y(\rho w) - \tau$ is Delta-analytic and satisfies $f(w) = -a(1-w)^{1/2} + b(1 - w) + O(|1-w|^{3/2})$ in the domain. The term $b(1-w)$ is a polynomial of degree $1$ and contributes nothing to $f_n$ for $n \ge 2$. By the Corollary P5.9.24 with $\alpha_0 = -\frac12$ and $\gamma = -\frac32$, $f_n = -a\binom{n - 3/2}{n} + O(n^{-5/2})$. By Theorem P5.9.7 with $\alpha = -\frac12$ and $\Gamma(-\frac12) = -2\sqrt\pi$,
$$-a\binom{n-3/2}{n} = \frac{a}{2\sqrt\pi}\,n^{-3/2}\bigl(1 + O(n^{-1})\bigr).$$
Since $y_n = \rho^{-n}f_n$ and $a/(2\sqrt\pi) = \sqrt{2\varphi(\tau)/\varphi''(\tau)}/(2\sqrt\pi) = \sqrt{\varphi(\tau)/(2\pi\varphi''(\tau))}$, part 3 follows. $\square$

*Proof of the path length theorem.* Let $B(z) = \sum_nC_nz^n$ be the generating function of the binary trees counted by internal nodes, including the empty tree ($B = 1 + zB^2$), and let $P(z) = \sum_nP_nz^n$. A nonempty binary tree has a root, a left tree $T_1$ and a right tree $T_2$, and its size is $|T_1| + |T_2| + 1$. Every node of $T_1$ and $T_2$ is one level deeper than in the subtree, so
$$\mathrm{ipl}(T) = \mathrm{ipl}(T_1) + \mathrm{ipl}(T_2) + |T_1| + |T_2|.$$
Summing over all pairs $(T_1, T_2)$ with the weight $z^{|T|}$, and using that the weights $\sum_{T}|T|z^{|T|}$ give $zB'$,
$$P = z\bigl(2PB + 2(zB')B\bigr),\qquad\text{so}\qquad P = \frac{2z^2BB'}{1 - 2zB}.$$
Now $B = (1 - s)/(2z)$ with $s = \sqrt{1-4z}$, so $1 - 2zB = s$, and $B = 2/(1+s)$ because $z = (1 - s^2)/4$. With $ds/dz = -2/s$ one finds $B' = 4/(s(1+s)^2)$, and
$$P = \frac{2\bigl((1-s^2)/4\bigr)^2\cdot\frac2{1+s}\cdot\frac4{s(1+s)^2}}{s} = \frac{(1-s^2)^2}{s^2(1+s)^3} = \frac{(1-s)^2}{s^2(1+s)}.$$
This is a rational function of $s$, with $s^{-2} = (1-4z)^{-1}$ and $s^{-1} = (1-4z)^{-1/2}$. It equals $s^{-2} - 3s^{-1} + 2B$ with $2B = 4/(1+s)$: over the common denominator $s^2(1+s)$ the difference
$$(1 + s) - 3s(1+s) + 4s^2 - (1-s)^2 = 1 + s - 3s - 3s^2 + 4s^2 - 1 + 2s - s^2 = 0$$
vanishes. The coefficient of $z^n$ in $(1-4z)^{-1}$ is $4^n$, and in $(1-4z)^{-1/2}$ it is $4^n\binom{n-1/2}{n} = \binom{2n}{n}$ by Theorem P5.9.7 and the example $\alpha = \frac12$ there. Hence $P_n = 4^n - 3\binom{2n}{n} + 2C_n$. Since $\binom{2n}{n} = (n+1)C_n$, the last two terms combine to $-(3n+3)C_n + 2C_n = -(3n+1)C_n$. For the mean divide by $C_n$: $P_n/C_n = 4^n/C_n - 3n - 1$. By Corollary P5.4.57, $C_n = \frac{4^n}{\sqrt\pi\,n^{3/2}}\bigl(1 - \frac9{8n} + O(n^{-2})\bigr)$, so $4^n/C_n = \sqrt\pi\,n^{3/2}\bigl(1 + \frac9{8n} + O(n^{-2})\bigr) = \sqrt\pi\,n^{3/2} + \frac{9\sqrt\pi}8\,n^{1/2} + O(n^{-1/2})$. This gives the second formula, which is Corollary P4.8.75. $\square$

*Proof of the theorem on search trees and quicksort.* The first key inserted is the root, and it is the $(k+1)$st smallest of the $n$ keys with probability $1/n$ for each $k$; the two subtrees are random search trees on $k$ and on $n - 1 - k$ keys, and each of the other $n - 1$ keys lies one level deeper than in its subtree. This gives the recurrence of $I_n$, and in the same way the first pivot of quicksort is the $(k+1)$st smallest with probability $1/n$, the partitioning costs $n + 1$ comparisons and the two parts are random. Now multiply the recurrence of $I_n$ by $n$: $nI_n = n(n-1) + 2\sum_{k<n}I_k$ for $n \ge 1$, and this also holds for $n = 0$. Multiply by $z^n$ and sum, with $I(z) = \sum I_nz^n$. Since $\sum_nn(n-1)z^n = 2z^2/(1-z)^3$ and $\sum_n\bigl(\sum_{k<n}I_k\bigr)z^n = zI(z)/(1-z)$,
$$zI'(z) = \frac{2z^2}{(1-z)^3} + \frac{2zI(z)}{1-z},\qquad\text{so}\qquad I' - \frac{2I}{1-z} = \frac{2z}{(1-z)^3}.$$
The left side times $(1-z)^2$ is the derivative of $(1-z)^2I$, hence $\bigl((1-z)^2I\bigr)' = 2z/(1-z) = 2/(1-z) - 2$. Integrating from $z = 0$, where $(1-z)^2I$ vanishes, $(1-z)^2I = 2L(z) - 2z$. For $A$ the same steps with $\sum_nn(n+1)z^n = 2z/(1-z)^3$ give $A' - 2A/(1-z) = 2/(1-z)^3$, so $((1-z)^2A)' = 2/(1-z)$ and $(1-z)^2A = 2L(z)$. These are the stated generating functions. By the lemma on the logarithmic derivative of Section 9.2 with $\alpha = 2$, $[z^n]L(z)/(1-z)^2 = (n+1)(H_{n+1} - 1)$, and $[z^n]z/(1-z)^2 = n$. So
$$A_n = 2(n+1)(H_{n+1} - 1) = 2(n+1)H_n + 2 - 2(n+1) = 2(n+1)H_n - 2n,$$
$$I_n = A_n - 2n = 2(n+1)H_n - 4n.$$
With $H_n = \ln n + \gamma + \frac1{2n} + O(n^{-2})$ one gets $2(n+1)H_n = 2n\ln n + 2\gamma n + 1 + 2\ln n + 2\gamma + O(n^{-1})$, which gives the expansion of $I_n$. $\square$

*Proof sketch of the height theorem.* Let $G_h(z)$ count the plane trees all of whose nodes have depth less than $h$. Then $G_0 = 0$ and $G_{h+1} = z/(1 - G_h)$, because such a tree is a root with a sequence of subtrees of depth less than $h$. The substitution $z = u/(1+u)^2$, with $u = z + 2z^2 + \cdots$ the power series root, turns the plane-tree series $y = z/(1 - y)$ into $y = u/(1+u)$ and gives $(1-u)/(1+u) = \sqrt{1-4z}$; an induction on $h$ (Exercise 8) gives $G_h = u(1 - u^h)/\bigl((1+u)(1 - u^{h+1})\bigr)$. A tree has height at least $h$ exactly when it is not counted by $G_h$, so $\sum_nC_{n-1}\mathrm{E}H_nz^n = \sum_{h \ge 1}(y - G_h)$, and $y - G_h = \frac{1-u}{1+u}\cdot\frac{u^{h+1}}{1 - u^{h+1}}$. Expanding $u^m/(1 - u^m) = \sum_{j \ge 1}u^{mj}$ and collecting the powers of $u$ gives the identity of the theorem, since $u^k$ occurs once for each divisor $m \ge 2$ of $k$.

For the asymptotics note that $\operatorname{Re}\sqrt{1-4z} > 0$ off the ray $[\frac14, \infty)$, so $|u| < 1$ there and the right side is analytic in the plane cut along $[\frac14, \infty)$. Put $u = e^{-t}$. As $z \to \frac14$ in a Delta-domain, $s = \sqrt{1-4z} \to 0$ with $|\arg s|$ bounded by a number less than $\pi/2$, and $t = \ln\frac{1+s}{1-s} = 2s + O(s^3)$ stays in a sector $|\arg t| \le \frac\pi2 - \varepsilon$. In such a sector the Mellin transform method of Chapter 11, applied to $\Gamma(w)\zeta(w)^2$ with its poles at $w = 1$ and $w = 0$, gives $\sum_kd(k)e^{-kt} = (\ln\frac1t + \gamma)/t + \frac14 + O(t)$. Subtracting $\sum_{k \ge 1}e^{-kt} = 1/t - \frac12 + O(t)$ and multiplying by $\frac{1-u}{1+u} = \tanh\frac t2 = \frac t2 + O(t^3)$ gives $\frac12\ln\frac1t + \frac{\gamma - 1}2 + \frac38t + O\bigl(t^2\ln\frac1t\bigr)$, that is,
$$\sum_nC_{n-1}\mathrm{E}H_nz^n = \frac14L(4z) + \frac{\gamma - 1 - \ln 2}{2} + \frac34(1-4z)^{1/2} + O\bigl(|1-4z|\,|L(4z)|\bigr).$$
The transfer theorem, applied to the function of $z/4$, gives the coefficients $4^n/(4n)$, then $0$, then $\frac34\cdot4^n\binom{n-3/2}{n} = -\frac3{8\sqrt\pi}4^nn^{-3/2}\bigl(1 + O(n^{-1})\bigr)$, and $O(4^nn^{-2}\ln n)$ for the rest. Dividing by $C_{n-1} = \pi^{-1/2}4^{n-1}n^{-3/2}\bigl(1 + O(n^{-1})\bigr)$, from Corollary P5.4.57, gives $\sqrt{\pi n} - \frac32 + O(n^{-1/2}\ln n)$. The exact means computed from the identity are $4.0802$, $16.2171$, $54.5476$ and $222.6991$ at $n = 10$, $100$, $1000$ and $16000$, and the difference from $\sqrt{\pi n} - \frac32$ is $-0.0248$ at $n = 10$ and $-0.00058$ at $n = 16000$. $\square$

*Proof sketch of Otter's theorem.* The two functional equations are Theorems P3.10.47 and P3.10.53. The counts satisfy $T_n \le C_{n-1} < 4^n$, since each rooted tree has at least one plane ordering, and $T_n \ge 2^{n-2}$ for $n \ge 2$, since the rooted trees whose non-leaf nodes form a path from the root correspond to the compositions of $n$ with last part at least $2$ (a node of the path with $a$ leaf children gives the part $a + 1$). So $\frac14 \le \rho \le \frac12$. Then $A(z) = \exp\bigl(\sum_{k \ge 2}T(z^k)/k\bigr)$ has nonnegative coefficients and is analytic for $|z| < \sqrt\rho$, a disc that contains $|z| \le \rho$, and the equation reads $Te^{-T} = zA(z)$. The function $v \mapsto ve^{-v}$ has derivative $(1 - v)e^{-v}$, which vanishes only at $v = 1$. On $[0, \rho)$ the series $T$ is increasing, and it stays below $1$, since at a point $x_0 < \rho$ with $T(x_0) = 1$ the derivative $T' = (zA)'e^{T}/(1 - T)$ would be infinite. Its limit at $\rho$ is $1$, for otherwise the implicit function theorem would continue $T$ analytically at $\rho$, against Pringsheim's Theorem P5.9.4. So $T(\rho) = 1$ and $\rho A(\rho) = 1/e$. For $|z| = \rho$, $z \ne \rho$, one has $|T(z)| < T(\rho) = 1$ as in Step 2 of the square-root law, so the implicit function theorem continues $T$ past $z$, and the rest of the proof of the square-root law goes through with $\psi(v) = ve^{-v}$ in place of $v/\varphi(v)$ and the analytic factor $zA(z)$ in place of $z$. Put $w = 1 - z/\rho$ and $\varepsilon = 1 - T$. Then $Te^{-T} = e^{-1}\bigl(1 - \frac12\varepsilon^2 - \frac13\varepsilon^3 + O(\varepsilon^4)\bigr)$ and $zA(z) = e^{-1}\bigl(1 - \kappa w + O(w^2)\bigr)$, so $\frac12\varepsilon^2 + \frac13\varepsilon^3 + O(\varepsilon^4) = \kappa w + O(w^2)$ and $T = 1 - a\sqrt w + bw + O(|w|^{3/2})$ in a Delta-domain at $\rho$, with $a = \sqrt{2\kappa}$ and $b = a^2/3$ (Exercise 10). The transfer theorem gives $T_n \sim a\rho^{-n}n^{-3/2}/(2\sqrt\pi)$. For the free trees, $T - \frac12T^2 = \frac12 - \frac12\varepsilon^2$ and $\varepsilon^2 = a^2w - 2abw^{3/2} + O(w^2)$, while $\frac12T(z^2)$ is analytic for $|z| < \sqrt\rho$. So the series of $F_n$ is $\frac12 + \frac12T(z^2) - \frac12a^2w + ab\,w^{3/2} + O(|w|^2)$: the square root has cancelled, and the first singular term is $ab\,w^{3/2}$. Since $\Gamma(-\frac32) = \frac43\sqrt\pi$, the transfer theorem gives $F_n \sim \frac{3ab}{4\sqrt\pi}\rho^{-n}n^{-5/2} = \frac{a^3}{4\sqrt\pi}\rho^{-n}n^{-5/2}$, and $a^3/(4\sqrt\pi) = 2\pi C^3$. $\square$

### Examples

**Example P5.9.45.** For binary trees $\varphi(u) = (1+u)^2$ one has $\varphi' = 2(1+u)$, and the equation $\tau\varphi'(\tau) = \varphi(\tau)$ reads $2\tau(1+\tau) = (1+\tau)^2$, so $\tau = 1$. Then $\varphi(\tau) = 4$, $\varphi'' = 2$, $\rho = \frac14$ and $a = \sqrt{2\cdot4/2} = 2$. The theorem gives $y_n = C_n \sim \sqrt{4/(2\pi\cdot2)}\,4^nn^{-3/2} = 4^n/(\sqrt\pi\,n^{3/2})$, which is the leading term of Corollary P5.4.57. The ratios of the exact coefficient to the prediction are $0.9464$, $0.9726$ and $0.9861$ at $n = 20$, $40$, $80$. The deficit $1 - 0.9861$ times $80$ is $1.11$, close to the $\frac98$ of the factor $1 - \frac9{8n}$ in that corollary.

**Example P5.9.46.** For plane trees $\varphi(u) = 1/(1-u)$, $\varphi' = (1-u)^{-2}$, and $\tau\varphi'(\tau) = \varphi(\tau)$ gives $\tau = 1-\tau$, $\tau = \frac12$. Then $\varphi(\tau) = 2$, $\varphi''(\tau) = 2(1-\tau)^{-3} = 16$, $\rho = \frac14$, $a = \sqrt{4/16} = \frac12$, and the number of plane trees with $n$ nodes is $y_n \sim \frac{4^n}{4\sqrt\pi\,n^{3/2}}$. This is $C_{n-1}$, as it should be. The ratios to the prediction at $n = 20, 40, 80$ are $1.0193$, $1.0095$ and $1.0047$.

**Example P5.9.47.** For rooted labelled trees $\varphi(u) = e^u$ and $\tau = 1$, $\varphi(\tau) = \varphi''(\tau) = e$, so $\rho = 1/e$, $a = \sqrt2$, and the theorem gives $y_n \sim e^n/(\sqrt{2\pi}\,n^{3/2})$. The exact value is $y_n = n^{n-1}/n!$, and Stirling's formula $n! \sim \sqrt{2\pi n}\,(n/e)^n$ confirms the claim; the ratio of the two is $0.9958$ at $n = 20$, $0.9979$ at $n = 40$ and $0.9990$ at $n = 80$.

**Example P5.9.48.** The Motzkin numbers count the plane trees with nodes of out-degree $0$, $1$ or $2$, so $\varphi(u) = 1 + u + u^2$, and $y_n = M_{n-1}$ with $M = 1, 1, 2, 4, 9, 21, 51, 127, 323, \dots$. The equation $\tau + 2\tau^2 = 1 + \tau + \tau^2$ gives $\tau = 1$, so $\varphi(\tau) = 3$, $\varphi'' = 2$, $\rho = \frac13$, $a = \sqrt3$. Hence $y_n \sim \sqrt{3/(4\pi)}\,3^nn^{-3/2}$, that is, $M_n \sim 3^{n+3/2}/(2\sqrt\pi\,n^{3/2})$. The ratios at $n = 20$ and $n = 40$ are $0.8899$ and $0.9422$ for $M_n$ against this form, and $0.9555$, $0.9772$, $0.9884$ at $n = 20, 40, 80$ for $y_n$ against its form.

**Example P5.9.49.** The condition $\varphi_1 > 0$ cannot be dropped. For $\varphi(u) = 1 + u^2$ the equation $y = z(1 + y^2)$ has $y_{2k+1} = C_k$ and $y_n = 0$ for even $n$, because $y(-z) = -y(z)$. Here $\tau = 1$, $\rho = \frac12$, $\varphi(\tau) = 2$, $\varphi'' = 2$ and the formula of the theorem would give $2^nn^{-3/2}/\sqrt{2\pi}$ for every $n$, but $y_n = 0$ for even $n$, and for odd $n$ the exact value is $C_{(n-1)/2}$, which is about twice the prediction: the ratio is $1.9319$ at $n = 21$ and $1.9643$ at $n = 41$. The function $y$ has two singularities on the circle $|z| = \frac12$, at $\pm\frac12$. Since $y(-z) = -y(z)$, the one at $-\frac12$ contributes $(-1)^{n+1}$ times what the one at $\frac12$ contributes, so the two add to twice the prediction at odd $n$ and cancel at even $n$, which is the situation of Theorem P5.9.13.

**Example P5.9.50.** The values of the path length theorem for small $n$ are $P_n = 0, 0, 2, 14, 74, 352, 1588, 6946, 29786$ for $n = 0, \dots, 8$, and they agree with a count over all binary trees for $n \le 8$ and with the recurrence for $n \le 14$. For $n = 3$, $4^3 - 10\cdot5 = 14$. The mean $P_n/C_n$ is $31.43$ at $n = 10$, $1491.42$ at $n = 100$ and $53111.98$ at $n = 1000$. The expansion of the theorem with the terms down to $-1$ leaves a remainder that times $\sqrt n$ is $0.2358$, $0.2355$, $0.2354$ at these three values of $n$. A node of a random binary tree with $n$ nodes has mean depth $P_n/(nC_n) \approx \sqrt{\pi n} - 3$, which for $n = 1000$ is $56.05 - 3 = 53.05$ against the exact $53.11$.

**Example P5.9.51.** The first values of the search-tree recurrence are $I_1, \dots, I_5 = 0, 1, \frac83, \frac{29}6, \frac{37}5$ and those of the quicksort recurrence are $A_1, \dots, A_5 = 2, 5, \frac{26}3, \frac{77}6, \frac{87}5$, and the closed forms reproduce both. The leading term converges slowly: $I_n/(2n\ln n)$ is $0.5306$, $0.7034$, $0.7952$, $0.8764$ at $n = 10$, $10^2$, $10^3$, $10^5$, and $0.897$, $0.912$ at $10^6$, $10^7$, in agreement with the relative error $(\gamma - 2)/\ln n$ of the second term. With the second and third terms, $I_{1000} = 10985.91$ differs from the expansion by $8.3\cdot10^{-4}$, so that a random node of a random search tree on $1000$ keys has mean depth $10.99$ and the leading term alone would predict $13.8$.

### Exercises

1. [M15] For $\varphi(u) = 1 + u + u^2 + u^3$ find $\tau$, $\rho$ and $a$, give the asymptotic formula for $y_n$, and compare it with the exact $y_{20}$ and $y_{40}$.
2. [M20] A labelled rooted tree in which every node has at most two children, the children unordered, has the exponential generating function $y = z\bigl(1 + y + \frac12y^2\bigr)$. Find $\tau$, $\rho$ and the asymptotic form of $y_n = t_n/n!$, where $t_n$ is the number of such trees on $n$ nodes, check $t_1, \dots, t_5 = 1, 2, 9, 60, 540$, and compare the formula with the exact values at $n = 20$ and $n = 40$.
3. [M20] Prove that $\tau$ of (H2) exists for every polynomial $\varphi$ of degree at least $2$ with nonnegative coefficients and $\varphi_0 > 0$. Show that it does not exist for $\varphi(u) = 1 + u + \sum_{k \ge 2}u^k/k^3$, where $R = 1$.
4. [M25] The solution of $y = z(1 + y^3)$ has $y_n = 0$ unless $n \equiv 1 \pmod 3$. Prove that $y_{3k+1} = \frac1{2k+1}\binom{3k}{k}$, find the asymptotic form of $y_{3k+1}$ by applying the square-root law to $v = x(1+v)^3$, and show that it is three times the formula that the theorem would give for $y$ at $n = 3k+1$.
5. [M28] Let $Q_n$ be the sum of the depths of all nodes (the root has depth $0$) over all plane trees with $n$ nodes. Prove that $Q_n = \bigl(4^n - \binom{2n}{n} - 2C_{n-1}\bigr)/8$ and that the mean depth of a node of a random plane tree with $n$ nodes is asymptotic to $\frac12\sqrt{\pi n}$.
6. [M15] Prove directly from the recurrences that $A_n - I_n = 2n$.
7. [M20] Show that the mean depth of a node in a random binary search tree on $n$ keys, $I_n/n$, equals $2(1 + 1/n)H_n - 4$. Find its limit behaviour and compare the expansion with the exact value at $n = 1000$.
8. [M22] Prove by induction on $h$ that the series $G_h$ of the plane trees of depth less than $h$, defined by $G_0 = 0$ and $G_{h+1} = z/(1 - G_h)$, equals $u(1 - u^h)/\bigl((1+u)(1 - u^{h+1})\bigr)$ with $z = u/(1+u)^2$. Deduce the generating function of the total height in Theorem P5.9.43 and check the totals $1, 3, 10, 34, 118$ of the heights of all plane trees with $n = 2, \dots, 6$ nodes.
9. [M15] Prove that under the hypotheses of the square-root law, $y_{n+1}/y_n = \rho^{-1}\bigl(1 - \frac3{2n} + O(n^{-2})\bigr)$, and check the claim for binary trees against the exact ratio $C_{n+1}/C_n$.
10. [M25] In the setting of Theorem P5.9.44, show that the expansion $T = 1 - a\sqrt w + bw + O(|w|^{3/2})$ at $w = 1 - z/\rho = 0$ has $b = a^2/3$, and deduce that $D = 2\pi C^3$. Check the theorem numerically with $T_{100}$ and $F_{100}$.

### Lean

Mathlib has the Catalan numbers (`catalan`, with `catalan_succ` and `catalan_eq_centralBinom_div` for the formula $C_n = \binom{2n}{n}/(n+1)$) and their generating function, which satisfies $C^2z + 1 = C$ (`PowerSeries.catalanSeries_sq_mul_X_add_one`). Stirling's formula in the form of a limit is `Stirling.tendsto_stirlingSeq_sqrt_pi`, and Euler's constant appears through `Real.tendsto_harmonic_sub_log`. The project proves the closed forms of the search tree and of quicksort, as recorded under Theorems P4.8.19 and P4.8.40, but has no statement about their generating functions, about the asymptotics of the Catalan numbers, about the tree equation $y = z\varphi(y)$, about the height of trees or about the numbers of unlabelled trees. The square-root law, the theorems on height and on Otter's numbers, and the transfer theorem on which they rest are not formalised.

### Notes and history

The asymptotics of $y_n$ for tree equations $y = z\varphi(y)$ is a classical result of the study of random trees, due to Meir and Moon (1978). The generating function of the path length of binary trees, and the recurrences for the average cost of binary search trees and of quicksort, are in TAOCP Sections 5.2.2 and 6.2.2. The mean height of plane trees, with the divisor function in its generating function, is due to de Bruijn, Knuth and Rice (1972); Rényi and Szekeres (1967) had found the height of labelled trees, and Flajolet and Odlyzko (1982) treated all simply generated families, including the binary trees, by singularity analysis of the iteration $y \mapsto z\varphi(y)$. The functional equation of the rooted unlabelled trees is Pólya's (1937), and Otter (1948, Annals of Mathematics 49) found the formula for the free trees and the asymptotic forms of both counts, by the method used here in substance: an implicit equation whose terms $T(z^k)$, $k \ge 2$, are analytic beyond the radius. The cancellation of the square root in the series of free trees, which changes $n^{-3/2}$ into $n^{-5/2}$, is the analytic form of the dissimilarity identity of Theorem P3.10.53.

