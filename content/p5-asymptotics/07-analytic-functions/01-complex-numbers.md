---
title: Complex numbers, the exponential and the logarithm
follows: "1.2.9"
sources: [Knu97, FlSe09, dBr81, GrKn90]
reads_with: [FlSe09:B.1, FlSe09:B.2, dBr81:5, GrKn90:2.5]
requires: [P2, P3, P5.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Complex numbers, the exponential and the logarithm

### Statement

Take the series $1/(1+z^2) = 1 - z^2 + z^4 - \cdots$ of P3. The function is smooth at every real $z$, yet the series diverges for every real $z$ with $|z| \ge 1$, and nothing on the real line explains it. The cause sits at the two points $\pm i$ where the denominator vanishes. So the size of the coefficients of a generating function is a fact about the function in the complex plane, and the rest of the chapter, and the next five, need the plane in working order: its arithmetic and its modulus, the exponential, the argument and the logarithm with the care that its many values demand, roots, and the few notions of topology that the proofs use.

From real analysis the section takes the functions $\cos$, $\sin$, $\ln$ and $\arctan$ with the number $\pi$, the completeness of $\mathbb R$, the intermediate value theorem and the rearrangement of an absolutely convergent double series. They are applied to complex terms through real and imaginary parts.

**Definition P5.7.1 (complex numbers).** The set $\mathbb C$ is $\mathbb R^2$ with the sum $(a,b) + (c,d) = (a+c, b+d)$ and the product $(a,b)(c,d) = (ac - bd,\ ad + bc)$. Write $(a, b) = a + bi$, so that $i = (0,1)$ and $i^2 = -1$. For $z = x + iy$ put $\operatorname{Re} z = x$, $\operatorname{Im} z = y$, $\bar z = x - iy$ and $|z| = \sqrt{x^2 + y^2}$, the *modulus*. Then $\mathbb C$ is a field, because $z \bar z = |z|^2$ gives $z \ne 0$ the inverse $\bar z / |z|^2$.

Node: none · Lean: `Complex`, from Mathlib

The definition buys one thing, a solution of $z^2 = -1$, and loses nothing: the associative, commutative and distributive laws are checked on pairs by expanding both sides. Two small computations show the working rules, which are to multiply out and replace $i^2$ by $-1$, and to divide by multiplying numerator and denominator by the conjugate.

**Example P5.7.2 (a product and a quotient).** $(2 + 3i)(1 - 2i) = 2 - 4i + 3i - 6i^2 = 8 - i$, and $\dfrac{1}{3 + 4i} = \dfrac{3 - 4i}{25} = 0.12 - 0.16\,i$.

**Example P5.7.3 (the powers of $1 + i$).** $(1+i)^2 = 2i$, so $(1+i)^4 = -4$ and $(1+i)^8 = 16$. The modulus of $1 + i$ is $\sqrt 2$ and $(\sqrt 2)^8 = 16$ as well, so repeated squaring seems to square the modulus too; the theorem below says why.

Every later estimate is about the size of a complex number, so the modulus comes first.

**Theorem P5.7.4 (rules for the modulus).** For all $z, w \in \mathbb C$: $|zw| = |z|\,|w|$, $|\bar z| = |z|$, $|\operatorname{Re} z| \le |z|$, $|\operatorname{Im} z| \le |z|$, $|z + w| \le |z| + |w|$ and $\bigl||z| - |w|\bigr| \le |z - w|$.

Node: none · Lean: `Complex.norm_mul`, `norm_add_le`, from Mathlib

The multiplicativity of the modulus is what makes the plane convenient, and the triangle inequality is the tool of every estimate in the volume.

**Example P5.7.5 (products of sums of two squares).** Multiplicativity of the modulus becomes an identity between integers: $(3 + 4i)(5 - 12i) = 63 - 16i$, so $63^2 + 16^2 = (3^2 + 4^2)(5^2 + 12^2) = 25 \cdot 169 = 4225$. The same rule turns $5 \cdot 13 = 65$ into two different sums of two squares: $(2 + i)(3 + 2i) = 4 + 7i$ and $(2 + i)(3 - 2i) = 8 - i$ give $65 = 4^2 + 7^2 = 1^2 + 8^2$.

**Example P5.7.6 (equality in the triangle inequality).** For $z = 1 + i$ and $w = 2 + 2i$, $|z + w| = 3\sqrt2 = \sqrt 2 + 2\sqrt2$. The proof shows that equality holds exactly when $z \bar w$ is a nonnegative real number, that is when $z$ and $w$ point in the same direction. For $z = 1$ and $w = i$ the directions differ and the inequality is strict: $\sqrt2 < 2$.

The next object has to turn sums into products, and it has to contain $\cos$ and $\sin$ so that angles enter the arithmetic of the plane. The series of the real exponential does both once $z$ is allowed to be complex, and it converges for every $z$: $\sum |z|^n/n!$ converges by the ratio test, and an absolutely convergent series of complex numbers converges.

**Definition P5.7.7 (the exponential).** For $z \in \mathbb C$ put $\exp z = e^z = \sum_{n \ge 0} z^n/n!$.

Node: none · Lean: `Complex.exp`, from Mathlib

**Example P5.7.8 (a partial sum at $z = i$).** The ten terms $n < 10$ of the series for $e^{i}$ add up to $0.540302579 + 0.841471010\,i$, while $\cos 1 = 0.540302306$ and $\sin 1 = 0.841470985$. The two agree to six places, the size $1/10!\approx2.8\cdot10^{-7}$ of the first term left out, because the real parts, $1, 0, -\frac12, 0, \frac1{24}, \dots$, are the Taylor terms of $\cos 1$, and the imaginary parts are those of $\sin 1$; item 2 below makes this a theorem.

**Example P5.7.9 (a value on the line $\operatorname{Im} z = \pi/3$).** $e^{1 + i\pi/3} = e\,(\cos\frac\pi3 + i\sin\frac\pi3) = e\,(\frac12 + \frac{\sqrt3}{2}i) = 1.35914 + 2.35410\,i$, a point at distance $e$ from the origin in the direction $60^\circ$: the real part of the exponent sets the distance and the imaginary part sets the direction.

**Theorem P5.7.10 (the exponential).** For all $z, w \in \mathbb C$ and real $x, y$:

1. $e^{z + w} = e^z e^w$, and so $e^z \ne 0$ and $e^{-z} = 1/e^z$.
2. $e^{iy} = \cos y + i \sin y$, and $e^{x + iy} = e^x(\cos y + i\sin y)$.
3. $|e^{x + iy}| = e^x$.
4. $e^z = 1$ if and only if $z \in 2\pi i \mathbb Z$, and $e^z = e^w$ if and only if $z - w \in 2\pi i\mathbb Z$.
5. Every $w \ne 0$ is $e^z$ for some $z$.

Node: none · Lean: `Complex.exp_add`, `Complex.exp_mul_I`, `Complex.norm_exp`, `Complex.exp_eq_one_iff`, from Mathlib

In words: $e^z$ takes each horizontal line $\operatorname{Im} z = y$ to the open ray from the origin in the direction $y$, each vertical line $\operatorname{Re} z = x$ to the circle of radius $e^x$ about the origin, covers every nonzero number, and repeats with period $2\pi i$ and no smaller one. Item 5 gives every nonzero number a polar form $w = |w|e^{i\theta}$, and item 4 says the angle $\theta$ is not unique. A logarithm should undo the exponential, so it has to pick one angle among many, and that choice is what makes the logarithm delicate.

**Definition P5.7.11 (argument and logarithm).** An *argument* of $z \ne 0$ is a real number $\theta$ with $z = |z|e^{i\theta}$. By item 4 the arguments of $z$ form a class $\theta_0 + 2\pi\mathbb Z$, and exactly one of them lies in $(-\pi, \pi]$; it is the *principal argument* $\operatorname{Arg} z$. The *principal logarithm* is $\operatorname{Log} z = \ln|z| + i\operatorname{Arg} z$ for $z \ne 0$. A *logarithm* of $z$ is any $\lambda$ with $e^\lambda = z$; by items 4 and 5 these are the numbers $\operatorname{Log} z + 2\pi i k$ with $k \in \mathbb Z$.

Node: none · Lean: `Complex.arg`, `Complex.log`, from Mathlib

**Example P5.7.12 (some principal values).** $\operatorname{Arg} 1 = 0$, $\operatorname{Arg} i = \pi/2$, $\operatorname{Arg}(-1) = \pi$ and $\operatorname{Arg}(-1 - i) = -3\pi/4$. Hence $\operatorname{Log}(-1) = i\pi$, $\operatorname{Log}(1 + i) = \frac12\ln 2 + \frac{i\pi}4$ and $\operatorname{Log}(-1 - i) = \frac12\ln 2 - \frac{3i\pi}4$.

**Example P5.7.13 (the logarithm is not additive).** Take $z = w = -1 + i$, with $\operatorname{Arg} z = 3\pi/4$. Then $zw = -2i$ and $\operatorname{Log}(zw) = \ln 2 - i\pi/2$, while $\operatorname{Log} z + \operatorname{Log} w = \ln 2 + 3\pi i/2$; the two differ by $2\pi i$. In general $\operatorname{Log}(zw) - \operatorname{Log} z - \operatorname{Log} w$ is $2\pi i k$ with $k \in \{-1, 0, 1\}$, since both are logarithms of $zw$ and the imaginary part of the second lies in $(-2\pi, 2\pi]$.

The examples show what the freedom costs: the logarithm of a product is not the sum of the logarithms. A logarithm used inside a calculation must at least be continuous, and the principal one is continuous except along a ray.

**Theorem P5.7.14 (continuity of the principal logarithm).** Let $\mathbb C^- = \mathbb C \setminus (-\infty, 0]$ be the *slit plane*. For $z = x + iy \in \mathbb C^-$, $\operatorname{Arg} z = 2\arctan\dfrac{y}{|z| + x}$. Hence $\operatorname{Arg}$ and $\operatorname{Log}$ are continuous on $\mathbb C^-$. Also $e^{\operatorname{Log} z} = z$ for all $z \ne 0$, and $\operatorname{Log}(e^z) = z$ when $-\pi < \operatorname{Im} z \le \pi$. At a point $-r < 0$, $\operatorname{Arg}$ tends to $\pi$ from above and to $-\pi$ from below, so $\operatorname{Log}$ is not continuous there.

Node: none · Lean: `Complex.exp_log`, `Complex.log_exp`, `Complex.continuousAt_clog`, from Mathlib

The jump along the negative axis cannot be removed by a cleverer definition; to state it exactly, call a continuous logarithm a branch.

**Definition P5.7.15 (branch of the logarithm).** A *branch of the logarithm* on a set $U \subset \mathbb C\setminus\{0\}$ is a continuous function $L: U \to \mathbb C$ with $e^{L(z)} = z$ for all $z \in U$.

Node: none · Lean: not yet stated

**Example P5.7.16 (branches on cut planes).** A branch depends on where the cut is made and on an added multiple of $2\pi i$. $\operatorname{Log}$, $\operatorname{Log} + 2\pi i$ and $\operatorname{Log} - 4\pi i$ are three branches on $\mathbb C^-$. A different cut gives a different family: $\ln|z| + i\theta(z)$, with $\theta(z) \in (0, 2\pi)$ the argument of $z$ in that interval, is a branch on the plane without the nonnegative real axis. It takes the value $i\pi$ at $-1$ and $3\pi i/2$ at $-i$, whereas $\operatorname{Log}(-i) = -i\pi/2$.

**Example P5.7.17 (a branch cut along the negative imaginary axis).** $L(z) = \operatorname{Log}(z/i) + i\pi/2$ is a branch on the plane without the ray $\{-it : t \ge 0\}$: $z/i \in \mathbb C^-$ exactly off that ray, and $e^{L(z)} = (z/i)\cdot i = z$. It equals $\operatorname{Log} z$ everywhere except in the open third quadrant, where it is $\operatorname{Log} z + 2\pi i$; at $z = -1 - i$ its value is $\frac12\ln2 + \frac{5\pi i}{4}$.

**Theorem P5.7.18 (branches).** (a) There is no branch of the logarithm on the unit circle $S = \{|z| = 1\}$. Hence there is none on any set containing $S$, in particular none on $\mathbb C \setminus \{0\}$ or on an annulus $\{r_1 < |z| < r_2\}$ with $r_1 < 1 < r_2$. (b) Two branches $L_1$, $L_2$ on a domain $U$ (defined below) differ by a constant $2\pi i k$ with $k\in\mathbb Z$.

Node: none · Lean: not yet stated

Part (a) is the reason that the integral of $1/z$ around the origin is not zero (Section 7.3), and that a winding number enters the formulas of Chapter 8. Part (b) says that a branch is fixed by one value.

Powers and roots come from the logarithm, and the book needs them: the square root in the generating function of the Catalan numbers, and the $n$ roots of unity that filter the coefficients of a series.

**Definition P5.7.19 (powers).** For $z \ne 0$ and $\alpha \in \mathbb C$ put $z^\alpha = \exp(\alpha\operatorname{Log} z)$, the *principal power*. For an integer $\alpha = m$ this is the usual power, since $\exp(m \operatorname{Log} z) = (e^{\operatorname{Log} z})^m = z^m$.

Node: none · Lean: `Complex.cpow_def`, from Mathlib

**Example P5.7.20 (a root and an imaginary power).** $i^{1/2} = \exp(\frac12\cdot\frac{i\pi}2) = e^{i\pi/4} = \frac{1 + i}{\sqrt2}$, and $i^i = \exp(i\cdot\frac{i\pi}{2}) = e^{-\pi/2} = 0.20788$, a real number.

**Example P5.7.21 (the laws of exponents need care).** For $z = e^{3\pi i/4}$ the number $z^2 = e^{3\pi i/2}$ has $\operatorname{Arg} z^2 = -\pi/2$, so $(z^2)^{1/2} = e^{-i\pi/4} = -z$ and not $z$. The law $(z^\alpha)^\beta = z^{\alpha\beta}$ fails here, and so can $(zw)^\alpha = z^\alpha w^\alpha$. Both hold for positive real $z$ and $w$, and $(z^\alpha)^m = z^{m\alpha}$ holds for every integer $m$.

**Theorem P5.7.22 (roots and roots of unity).** Let $n \ge 1$ and $w \ne 0$. The equation $z^n = w$ has exactly $n$ solutions, $z_k = |w|^{1/n}\exp\bigl(i(\operatorname{Arg} w + 2\pi k)/n\bigr)$ for $k = 0, \dots, n-1$. For $w = 1$ they are the powers $\omega^k$ of $\omega = e^{2\pi i/n}$, and for every integer $j$
$$\sum_{k=0}^{n-1}\omega^{jk} = \begin{cases} n & \text{if } n \mid j,\\ 0 & \text{otherwise.}\end{cases}$$

Node: none · Lean: `IsPrimitiveRoot.geom_sum_eq_zero`, `Complex.isPrimitiveRoot_exp`, from Mathlib

The second statement is the *roots of unity filter* of eq. 1.2.9(13): averaging a power over the $n$ roots keeps the exponents that are multiples of $n$ and removes the others. The first example below adds up every third binomial coefficient with it; the second finds $\cos72^\circ$ from the fact that the fifth roots of unity add up to zero.

**Example P5.7.23 (every third binomial coefficient).** Let $\omega = e^{2\pi i/3}$, so $1 + \omega + \omega^2 = 0$ and $1 + \omega = -\omega^2$. The filter gives $\sum_{j}\binom{12}{3j} = \frac13\bigl(2^{12} + (1 + \omega)^{12} + (1 + \omega^2)^{12}\bigr)$, and $(1 + \omega)^{12} = \omega^{24} = 1$, likewise for $\omega^2$. So the sum is $\frac{4096 + 2}{3} = 1366$, which agrees with $1 + 220 + 924 + 220 + 1$. For $n = 10$ the same filter gives $\frac{1024 - 1}{3} = 341$, since $(1+\omega)^{10} = \omega^{20} = \omega^2$.

**Example P5.7.24 (the fifth roots of unity and $\cos 72^\circ$).** For $\omega = e^{2\pi i/5}$ put $c = \omega + \omega^4 = 2\cos 72^\circ$ and $d = \omega^2 + \omega^3$. The sum of the roots gives $c + d = -1$, and $cd = \omega^3 + \omega^4 + \omega^6 + \omega^7 = \omega^3 + \omega^4 + \omega + \omega^2 = -1$. So $c$ solves $t^2 + t - 1 = 0$, and $c > 0$ forces $c = \frac{\sqrt5 - 1}{2} = 0.618034$, that is $\cos 72^\circ = \frac{\sqrt 5 - 1}4$.

The proofs of later sections use a little of the topology of the plane. A *disc* is $D(c, r) = \{z : |z - c| < r\}$, and $U$ is *open* if each of its points is the centre of a disc inside $U$. A derivative is defined only on a neighbourhood of a point, so open sets are the natural domains of definition. But a statement such as "the derivative is $0$, so the function is constant" is false on a set that falls into separate pieces, and a second notion is needed: that the set hold together.

**Definition P5.7.25 (domain).** A set $U \subset \mathbb C$ is a *domain* if it is open, nonempty, and any two of its points are joined by a *polygonal path* in $U$, a finite chain of line segments.

Node: none · Lean: `IsOpen`, `IsPreconnected`, from Mathlib

**Example P5.7.26 (domains).** A disc is a domain, since the segment between two of its points stays in it. So is the slit plane $\mathbb C^-$: a point $z$ with $\operatorname{Im} z \ne 0$ is joined to $1$ by a segment on which the imaginary part keeps the sign of $\operatorname{Im} z$ up to the end point $1$, and a point $x > 0$ is joined to $1$ along the positive axis.

**Example P5.7.27 (sets that are not domains).** The union of $D(0, 1)$ and $D(5, 1)$ is open but its two pieces cannot be joined, and the circle $\{|z| = 1\}$ is connected but not open. The punctured plane $\mathbb C \setminus \{0\}$ is a domain, and by Theorem P5.7.18 it carries no branch of the logarithm.

### Proof

*Proof of Theorem P5.7.4.* The idea is that $|z|^2 = z\bar z$ turns every statement about moduli into one about products. Since $\overline{zw} = \bar z\,\bar w$, $|zw|^2 = (zw)(\bar z \bar w) = (z\bar z)(w \bar w) = |z|^2|w|^2$, and moduli are nonnegative. The statements about $\bar z$, $\operatorname{Re} z$ and $\operatorname{Im} z$ are read off from $|z|^2 = x^2 + y^2$. For the triangle inequality expand $|z + w|^2 = (z + w)(\bar z + \bar w) = |z|^2 + 2\operatorname{Re}(z\bar w) + |w|^2$. Now $\operatorname{Re}(z \bar w) \le |z\bar w| = |z||w|$, so $|z+w|^2 \le (|z| + |w|)^2$, with equality only if $\operatorname{Re}(z\bar w) = |z\bar w|$, that is if $z\bar w \ge 0$. For the last inequality, $|z| = |(z - w) + w| \le |z - w| + |w|$ gives $|z| - |w| \le |z - w|$, and exchanging $z$ and $w$ gives the same bound for $|w| - |z|$. $\square$

*Proof of Theorem P5.7.10.* Item 1 is the binomial theorem in disguise: $\frac{(z+w)^n}{n!} = \sum_{j + k = n}\frac{z^j}{j!}\frac{w^k}{k!}$. The double series $\sum_{j,k} \frac{|z|^j}{j!}\frac{|w|^k}{k!}$ equals $e^{|z|}e^{|w|}$ and so converges; hence the terms may be added in the order of $j + k = n$ or as the product of two sums, and $e^{z+w} = e^z e^w$. Then $e^z e^{-z} = e^0 = 1$, so $e^z \ne 0$ and $e^{-z} = 1/e^z$.

Item 2: since $i^{2m} = (-1)^m$ and $i^{2m+1} = (-1)^m i$, splitting $\sum (iy)^n/n!$ into even and odd $n$ gives $\sum (-1)^m y^{2m}/(2m)! + i\sum(-1)^m y^{2m+1}/(2m+1)! = \cos y + i \sin y$. The second formula follows with item 1. Item 3: $|e^{x+iy}| = e^x\sqrt{\cos^2 y + \sin^2 y} = e^x$.

Item 4: if $e^{x+iy} = 1$ then $e^x = 1$ by item 3, so $x = 0$, and $\cos y = 1$, $\sin y = 0$ give $y \in 2\pi\mathbb Z$. Conversely $e^{2\pi i k} = \cos 2\pi k + i \sin 2\pi k = 1$. For the second statement apply this to $z - w$ and use item 1. Item 5: the point $(\operatorname{Re} w, \operatorname{Im} w)/|w|$ lies on the unit circle, so it equals $(\cos\theta, \sin\theta)$ for some real $\theta$. Then $w = |w|(\cos\theta + i\sin\theta) = e^{\ln|w| + i\theta}$. $\square$

*Proof of Theorem P5.7.14.* The idea is the half angle formula: $\tan(\theta/2)$ is a rational function of $\cos\theta$ and $\sin\theta$ with a denominator that vanishes only at $\theta = \pi$. Let $\theta = \operatorname{Arg} z \in (-\pi, \pi)$, so $x = |z|\cos\theta$ and $y = |z|\sin\theta$. Then $|z| + x = |z|(1 + \cos\theta) > 0$ and $\frac{y}{|z| + x} = \frac{\sin\theta}{1 + \cos\theta} = \tan\frac\theta2$. Since $\theta/2 \in (-\pi/2, \pi/2)$, taking $\arctan$ gives $\theta/2$. The function $(x, y) \mapsto y/(|z| + x)$ is continuous where $|z| + x > 0$, which is exactly the slit plane, so $\operatorname{Arg}$ is continuous there, and so is $\operatorname{Log} = \ln|z| + i\operatorname{Arg} z$.

The identity $e^{\operatorname{Log} z} = |z|e^{i\operatorname{Arg} z} = z$ is the definition. If $-\pi < \operatorname{Im} z \le \pi$ then $\operatorname{Im} z$ is the principal argument of $e^z = e^xe^{iy}$, so $\operatorname{Log}(e^z) = x + iy$. For $z = -r + i\varepsilon$ with $\varepsilon \to 0^+$, $|z| + x = \sqrt{r^2 + \varepsilon^2} - r \sim \varepsilon^2/(2r)$, so $y/(|z| + x) \sim 2r/\varepsilon \to +\infty$ and $\operatorname{Arg} z \to 2\cdot\frac\pi2 = \pi$. For $\varepsilon \to 0^-$ the quotient tends to $-\infty$ and $\operatorname{Arg} z \to -\pi$. $\square$

*Proof of Theorem P5.7.18.* For (a) the idea is that a branch on the circle would have to compensate the angle $t$ in $e^{it}$ by a continuous function, which is impossible once $t$ has gone around. Suppose $L$ is a branch on $S$ and put $\varphi(t) = L(e^{it}) - it$ for $0 \le t \le 2\pi$. It is continuous, and $e^{\varphi(t)} = e^{L(e^{it})}e^{-it} = 1$, so $\varphi(t) \in 2\pi i\mathbb Z$ by item 4. The real function $\operatorname{Im}\varphi/(2\pi)$ is continuous with integer values on an interval, so it is constant by the intermediate value theorem, and $\operatorname{Re}\varphi = 0$. Hence $\varphi(2\pi) = \varphi(0)$, that is $L(e^{2\pi i}) - 2\pi i = L(1)$. But $e^{2\pi i} = 1$, so this says $L(1) - 2\pi i = L(1)$, a contradiction.

For (b), $(L_1 - L_2)/(2\pi i)$ is continuous on $U$, and $e^{L_1 - L_2} = z/z = 1$ makes it integer valued. Along each segment of a polygonal path it is constant by the intermediate value theorem, and consecutive segments share an end point, so it takes one value along the whole path. Two points of $U$ are joined by such a path, so the function is constant on $U$. $\square$

*Proof of Theorem P5.7.22.* The idea is that $z\mapsto z^n$ multiplies the argument by $n$, so the solutions are found by dividing an angle, and the sum is a finite geometric series. Write a solution as $z = re^{i\theta}$ with $r > 0$. Then $z^n = r^ne^{in\theta}$ equals $w$ exactly when $r^n = |w|$ and $e^{in\theta} = e^{i\operatorname{Arg} w}$, that is, by item 4, when $r = |w|^{1/n}$ and $n\theta - \operatorname{Arg} w\in 2\pi\mathbb Z$. So $\theta = (\operatorname{Arg} w + 2\pi k)/n$ for an integer $k$, and $k$ and $k + n$ give the same $z$ because $e^{2\pi i} = 1$. The $n$ numbers $k = 0, \dots, n-1$ are different, since their arguments differ by less than $2\pi$ and by a nonzero multiple of $2\pi/n$. For the sum, $\omega^j = 1$ exactly when $n \mid j$, and then every term is $1$. Otherwise $q = \omega^j \ne 1$ and $\sum_{k<n}q^k = (q^n - 1)/(q - 1) = 0$, since $q^n = (\omega^n)^j = 1$. $\square$

### Examples

**Example P5.7.28 (the logarithm of a product along a path).** Let $z = w = e^{it}$ with $t$ running from $0$ to $\pi$. A continuous logarithm of $z$ along the path is $it$, and the law of addition says that $2it$ is a continuous logarithm of $zw = e^{2it}$. The principal values do not follow it: $\operatorname{Arg}(zw) = 2t$ for $t \le \pi/2$, but $2t - 2\pi$ for $\pi/2 < t \le \pi$, so $\operatorname{Log}(zw)$ jumps by $-2\pi i$ as $zw$ crosses the negative axis at $t = \pi/2$. A law of addition holds for logarithms that are continued continuously along the path, and fails for principal values; Exercise 11 asks for the continued logarithm in general.

**Example P5.7.29 (the sums of roots of unity for $n = 6$).** For $n = 6$ the cancellation in the filter can be seen in a picture. The roots $\omega^k$ are the vertices of a regular hexagon, symmetric about the real axis, and $\omega^k + \omega^{-k} = 2\cos(k\pi/3)$ takes the values $2, 1, -1, -2, -1, 1$ for $k = 0, \dots, 5$, which add up to $0$. Theorem P5.7.22 gives the sums $\sum_k \omega^{jk}$ for $j = 1, 2, 3, 6$ as $0, 0, 0, 6$: the last is the only multiple of $6$. For $j = 3$ the terms are $(-1)^k$, which cancel in pairs.

### Exercises

Exercises 1 to 6 are computations with the modulus, the exponential and the principal logarithm. Exercises 7 to 9 use the roots of unity filter. Exercises 10 and 11 repeat the argument of Theorem P5.7.18 for a square root and for an arbitrary path, and test that proof best.

1. [10] Compute $(3 - 2i)/(1 + i)$ and $(1 - i\sqrt 3)^6$.
2. [M15] Show that $|z - 1| = |z + 1|$ holds exactly when $\operatorname{Re} z = 0$, and describe the set $\{z : |z - 1| = 2|z + 1|\}$.
3. [M20] Show that $\cos 3y = 4\cos^3 y - 3\cos y$ and $\sin 3y = 3\sin y - 4\sin^3 y$ by expanding $(\cos y + i\sin y)^3$ with item 2 of Theorem P5.7.10.
4. [M20] Find all $z$ with $e^z = -2$ and all $z$ with $e^z = 1 + i$.
5. [M20] Find $\operatorname{Arg}$ and $\operatorname{Log}$ of $-3i$, $-2 + 2i$ and $(-1+i)^3$, and decide whether $\operatorname{Log}(z^3) = 3\operatorname{Log} z$ for $z = -1 + i$.
6. [M23] Prove that $\operatorname{Arg}\bar z = -\operatorname{Arg} z$ and $\operatorname{Log}(1/z) = -\operatorname{Log} z$ for $z$ off the closed negative axis, and say what the two sides of the second equation are for $z = -1$.
7. [M22] Use the roots of unity filter for $n = 4$ to find $\sum_j \binom{n}{4j}$ for $n = 8$ and $n = 10$, and check by direct addition.
8. [M28] For $\omega = e^{2\pi i/n}$ prove $\sum_{k=1}^{n-1}|1 - \omega^k|^{-2} = (n^2 - 1)/12$, and check $n = 4$ and $n = 6$. Hint: put $s_k = 1/(1 - \omega^k)$; show $|1 - \omega^k|^{-2} = s_k - s_k^2$ and find $\sum s_k$ and $\sum s_k^2$ from the polynomial that has the $s_k$ as roots.
9. [M20] Prove $\sum_{k=0}^{n-1}\cos(\theta + 2\pi k/n) = 0$ for $n \ge 2$ and every real $\theta$, and conclude that the vertices of a regular $n$-gon have their centre as centroid.
10. [M30] Show that the principal square root $z^{1/2}$ is continuous on $\mathbb C^-$ and not at any point of the negative real axis, and that no continuous $g$ with $g(z)^2 = z$ exists on the unit circle.
11. [M30] Let $\gamma : [0, 1] \to \mathbb C\setminus\{0\}$ be continuous. Show that there is a continuous $\lambda : [0, 1] \to \mathbb C$ with $e^{\lambda(t)} = \gamma(t)$, and that $\lambda$ is unique once $\lambda(0)$ is fixed. Hint: $\gamma$ is uniformly continuous and $|\gamma|$ has a positive minimum.

### Lean

Mathlib has the complex numbers, the exponential with $e^{z+w} = e^ze^w$, the principal argument and logarithm, the continuity of the logarithm on the slit plane, and the principal power. The roots of unity filter is proved in the project for formal power series with $\omega = e^{2\pi i/m}$ (`TAOCP.S1_2_9.eq13`), the form that P3 needs. The nonexistence of a branch on the circle has no Lean statement, and neither has the formula for $\operatorname{Arg}$ by $\arctan$; Mathlib proves the continuity of the logarithm on the slit plane by another route.

### Notes and history

Cardano met square roots of negative numbers in 1545 in the solution of the cubic equation, and Bombelli gave rules for computing with them. Euler's formula $e^{i\theta} = \cos\theta + i\sin\theta$ is in his *Introductio* of 1748. The geometric picture of the plane was found by Wessel (1797) and Argand (1806) and made familiar by Gauss. The many valued logarithm was the subject of a dispute between Leibniz and Johann Bernoulli about $\ln(-1)$, which Euler settled by listing all the logarithms of a number. The identity for products of sums of two squares was known to Brahmagupta in the seventh century.
