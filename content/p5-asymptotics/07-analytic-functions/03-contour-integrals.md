---
title: Contour integrals and the coefficient formula
follows: "1.2.9"
sources: [Knu97, FlSe09, dBr81, GrKn90]
reads_with: [FlSe09:B.1, FlSe09:B.2, dBr81:5, GrKn90:2.5]
requires: [P2, P3, P5.1, P5.7]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Contour integrals and the coefficient formula

### Statement

The coefficient $a_n$ of a power series is a number, and the series is a function. To go from the function back to the number without differentiating $n$ times, integrate along a circle: the integral $\frac1{2\pi i}\oint f(z)z^{-n-1}\,dz$ picks out $a_n$, and a bound on the integrand bounds $a_n$. This formula is where the asymptotic analysis of the later chapters starts, and its proof needs only the integral along a path, one estimate for it, and the fact that the integral of $z^k$ around a circle vanishes except for $k = -1$.

The integral needs a curve to run along, and the curves that suffice are those with a derivative on pieces. Such a path has a length, and its integral is a sum of ordinary integrals of a function of $t$.

**Definition P5.7.64 (path, length).** A *path* is a continuous map $\gamma : [a, b] \to \mathbb C$ that has a continuous derivative $\gamma'$ on each of finitely many closed subintervals that cover $[a, b]$. It is *closed* if $\gamma(b) = \gamma(a)$. Its *length* is $L(\gamma) = \int_a^b|\gamma'(t)|\,dt$. The *reverse* path is $\gamma^-(t) = \gamma(a + b - t)$.

Node: none · Lean: `intervalIntegral`, `circleMap`, from Mathlib

**Example P5.7.65 (segments).** For $p, q \in \mathbb C$ the segment $[p, q]$ is $\gamma(t) = p + t(q - p)$ for $t \in [0, 1]$. Then $\gamma' = q - p$ and $L = |q - p|$. A triangle with vertices $p, q, s$ is the closed path $[p, q]$, $[q, s]$, $[s, p]$ in turn, and its length is the perimeter. These are the paths of Goursat's theorem below, and the circles are the paths of the coefficient formula.

**Example P5.7.66 (circles).** For a centre $c$ and a radius $r > 0$ the circle is $\gamma(t) = c + re^{it}$ for $t \in [0, 2\pi]$, a closed path with $\gamma' = ire^{it}$ and $L = 2\pi r$. Taken with $t \in [0, \pi]$ it is a half circle of length $\pi r$.

**Definition P5.7.67 (contour integral).** Let $f$ be continuous on the image of the path $\gamma : [a, b] \to \mathbb C$. Then
$$\int_\gamma f(z)\,dz = \int_a^bf(\gamma(t))\,\gamma'(t)\,dt,$$
where the integral of a complex function of $t$ is $\int(\operatorname{Re}) + i\int(\operatorname{Im})$ and the integral over $[a, b]$ is the sum over the pieces on which $\gamma$ is smooth. For a closed path the integral is written $\oint_\gamma f\,dz$.

Node: none · Lean: `circleIntegral`, from Mathlib

**Example P5.7.68 (a segment).** For $f(z) = z^2$ and $\gamma = [0, 1 + i]$, $\gamma(t) = (1 + i)t$ and $\gamma' = 1 + i$, so $\int_\gamma z^2\,dz = (1 + i)^3\int_0^1t^2\,dt = \frac{(1 + i)^3}3 = \frac{-2 + 2i}{3}$. The path $[0, 1]$ followed by $[1, 1 + i]$ gives $\frac13 + \int_0^1(1 + it)^2\,i\,dt = \frac13 + \frac{(1 + i)^3 - 1}{3} = \frac{-2 + 2i}3$ again, the same value for a different path with the same ends.

**Example P5.7.69 (powers on a circle).** For $\gamma(t) = re^{it}$ on $[0, 2\pi]$ and an integer $k$, $\oint z^k\,dz = \int_0^{2\pi}r^ke^{ikt}\,ire^{it}\,dt = ir^{k+1}\int_0^{2\pi}e^{i(k+1)t}\,dt$. The last integral is $2\pi$ for $k = -1$ and $\frac{e^{2\pi i(k+1)} - 1}{i(k+1)} = 0$ for $k \ne -1$. So
$$\oint_{|z| = r}z^k\,dz = \begin{cases}2\pi i,&k = -1,\\0,&k \ne -1.\end{cases}$$
Every integral along a circle in this chapter reduces to this one, which says that $1/z$ is the one power that the circle can detect.

Before the integral is used, it needs the rules of the ordinary integral, including that the value does not change when the path is traversed at another speed.

**Theorem P5.7.70 (rules for contour integrals).** Let $f, g$ be continuous on the image of $\gamma$.

1. $\int_\gamma(\alpha f + \beta g)\,dz = \alpha\int_\gamma f\,dz + \beta\int_\gamma g\,dz$ for $\alpha, \beta \in \mathbb C$.
2. $\int_{\gamma^-}f\,dz = -\int_\gamma f\,dz$.
3. If $\gamma$ is followed by a path $\delta$ that starts where $\gamma$ ends, the integral along the combined path is the sum of the two integrals.
4. If $\varphi : [c, d] \to [a, b]$ is continuous and increasing with a continuous derivative, $\varphi(c) = a$ and $\varphi(d) = b$, then $\int_{\gamma\circ\varphi}f\,dz = \int_\gamma f\,dz$.

Node: none · Lean: `intervalIntegral.integral_comp_mul_deriv`, from Mathlib

**Example P5.7.71 (reversal).** The segment $[1 + i, 0]$ is the reverse of $[0, 1 + i]$, so by item 2 $\int z^2\,dz = \frac{2 - 2i}3$ along it.

**Example P5.7.72 (two speeds).** The circle with $t \in [0, 2\pi]$ and the circle $\gamma(\varphi(s)) = e^{i s^2}$, $s \in [0, \sqrt{2\pi}]$, with $\varphi(s) = s^2$, give the same value $2\pi i$ for $\oint dz/z$: the second is $\int_0^{\sqrt{2\pi}}i\cdot2s\,ds = 2\pi i$.

The next estimate is the only way in which the size of an integral is controlled in the chapter, and the later chapters use it again and again.

**Theorem P5.7.73 (the ML estimate).** If $f$ is continuous on the image of $\gamma$ and $|f| \le M$ there, then $\bigl|\int_\gamma f\,dz\bigr| \le M\,L(\gamma)$. More generally $\bigl|\int_a^bg\,dt\bigr| \le \int_a^b|g|\,dt$ for every continuous complex $g$.

Node: none · Lean: `intervalIntegral.norm_integral_le_integral_norm`, `circleIntegral.norm_integral_le_of_norm_le_const`, from Mathlib

**Example P5.7.74 (a circle that grows).** On $|z| = R > 1$, $|z^2 + 1| \ge R^2 - 1$, so $\bigl|\oint\frac{dz}{z^2+1}\bigr| \le \frac{2\pi R}{R^2 - 1}$, which tends to $0$ as $R \to \infty$. For $R = 3$ the bound is $\frac{3\pi}4 = 2.356$.

**Example P5.7.75 (a segment).** On $[0, i]$, $|e^z| = e^{\operatorname{Re}z} = 1$, so $|\int e^z\,dz| \le 1$. The integral is $e^i - 1$, whose modulus is $0.9589$.

When the integrand is the derivative of another function, the integral needs no parametrisation at all, and that gives the tool for deciding when an integral vanishes.

**Definition P5.7.76 (primitive).** Let $f$ be defined on an open set $U$. A function $F$ holomorphic on $U$ with $F' = f$ is a *primitive* of $f$ on $U$.

Node: none · Lean: `HasDerivAt`, from Mathlib

**Example P5.7.77 (powers and the exponential).** $z^{k+1}/(k + 1)$ is a primitive of $z^k$ on $\mathbb C$ for $k \ge 0$ and on $\mathbb C\setminus\{0\}$ for $k \le -2$, and $e^z$ is a primitive of itself. A primitive of $ze^z$ is $(z - 1)e^z$, because $((z - 1)e^z)' = e^z + (z - 1)e^z$.

**Example P5.7.78 (the logarithm).** $\operatorname{Log}z$ is a primitive of $1/z$ on the slit plane $\mathbb C^-$, by Section 7.2. It is not defined on the whole of $\mathbb C\setminus\{0\}$, and the theorem below shows that no primitive of $1/z$ is.

**Theorem P5.7.79 (integral of a derivative).** Let $F$ be a primitive of a continuous $f$ on an open set $U$ and let $\gamma$ be a path in $U$. Then $\int_\gamma f\,dz = F(\gamma(b)) - F(\gamma(a))$. In particular $\oint_\gamma f\,dz = 0$ when $\gamma$ is closed.

Node: none · Lean: `intervalIntegral.integral_eq_sub_of_hasDerivAt`, from Mathlib

**Example P5.7.80 (a closed path).** For $F = (z - 1)e^z$ and $f = ze^z$, $\int_{[0, i]}ze^z\,dz = (i - 1)e^i + 1 = -0.3818 - 0.3012i$, and $\oint ze^z\,dz = 0$ around every circle.

**Example P5.7.81 (no primitive of $1/z$).** By the example on powers of a circle, $\oint_{|z|=1}dz/z = 2\pi i \ne 0$. If $1/z$ had a primitive on $\mathbb C\setminus\{0\}$, the theorem would give $0$. A primitive of $1/z$ would be a logarithm, and the obstruction is the one of Section 7.1: a closed path that goes around the missing point.

The central theorem says that this obstruction does not arise in a disc. It rests on a statement about triangles, which is true for every holomorphic function with no assumption on $f'$; the examples after it show the hypothesis at work, one with a function that is not holomorphic and one with a triangle that surrounds a pole.

**Theorem P5.7.82 (Goursat).** Let $f$ be holomorphic on an open set $U$ and let $T \subset U$ be a closed triangle, that is, the set of convex combinations of three points $p, q, s$. Then $\oint_{\partial T}f\,dz = 0$, where $\partial T$ is the path $[p, q], [q, s], [s, p]$.

Node: none · Lean: not yet stated

**Example P5.7.83 (a polynomial).** For $f = z^2$ and any triangle the integral is $0$ already by Theorem P5.7.79, with $F = z^3/3$. The hypothesis cannot be dropped: $\bar z$ is not holomorphic, and for the triangle with vertices $0, 1, i$ the three sides contribute $\frac12$, $i$ and $-\frac12$, so $\oint\bar z\,dz = i$.

**Example P5.7.84 (a function with a pole).** $f = 1/z$ is holomorphic on $U = \mathbb C\setminus\{0\}$, and $\oint_{\partial T}dz/z = 0$ for the triangle with vertices $1, 2, 1 + i$, which lies in $U$. For a triangle that contains $0$ the hypothesis $T \subset U$ fails, and so can the conclusion. Take the vertices $1, \omega, \omega^2$ with $\omega = e^{2\pi i/3}$. The side $[1, \omega]$ lies in the slit plane, where $\operatorname{Log}$ is a primitive of $1/z$, so by Theorem P5.7.79 it contributes $\operatorname{Log}\omega - \operatorname{Log}1 = \frac{2\pi i}3$. The substitution $z = \omega w$ carries $[1, \omega]$ to $[\omega, \omega^2]$ and then to $[\omega^2, 1]$ and leaves $dz/z = dw/w$ unchanged, so each side contributes the same, and $\oint_{\partial T}dz/z = 2\pi i$.

**Theorem P5.7.85 (Cauchy, for a disc).** Let $f$ be holomorphic on an open disc $D$. Then $f$ has a primitive on $D$, and $\oint_\gamma f\,dz = 0$ for every closed path $\gamma$ in $D$.

Node: none · Lean: `DifferentiableOn.isExactOn_ball`, `Complex.circleIntegral_eq_zero_of_differentiable_on_off_countable`, from Mathlib

**Example P5.7.86 (an entire function).** A closed path in $\mathbb C$ is a continuous image of an interval, so it is bounded and lies in some disc $|z| < R$. Hence $\oint e^{z^2}\,dz = 0$ along every closed path. A primitive of $e^{z^2}$ cannot be written in terms of the elementary functions (a theorem of Liouville, not proved here), yet the theorem provides one on each disc, and the formula $F(z) = \int_{[0, z]}e^{w^2}\,dw$ of its proof gives the same function on all of them.

**Example P5.7.87 (the limit of the disc).** The function $1/(1 - z)$ is holomorphic on $|z| < 1$, so by the theorem $\oint_{|z| = r}\frac{dz}{1 - z} = 0$ for $r < 1$. It has the primitive $-\operatorname{Log}(1 - z)$ there. For $r > 1$ the circle goes around the pole at $1$: there $\frac{1}{1 - z} = -\sum_{k \ge 0}z^{-k-1}$ uniformly on the circle, and the integral is $-2\pi i$ by the example on powers of a circle.

The coefficient formula is what the whole section was for, and it follows from the integral of $z^k$ alone. It needs no Cauchy theorem, only a series that converges on the circle.

**Theorem P5.7.88 (coefficient formula).** Let $f(z) = \sum_{n \ge 0}a_nz^n$ for $|z| < R$. For $0 < r < R$ and every integer $n \ge 0$,
$$a_n = \frac1{2\pi i}\oint_{|z| = r}\frac{f(z)}{z^{n+1}}\,dz = \frac{1}{2\pi r^n}\int_0^{2\pi}f(re^{it})e^{-int}\,dt.$$

Node: none · Lean: `Complex.hasFPowerSeriesOnBall_of_differentiable_off_countable`, from Mathlib

**Corollary P5.7.89 (Cauchy estimate).** With $M(r) = \max_{|z| = r}|f(z)|$, $|a_n| \le M(r)\,r^{-n}$ for $0 < r < R$ and every $n \ge 0$.

Node: none · Lean: `Complex.norm_iteratedDeriv_le_of_forall_mem_sphere_norm_le`, from Mathlib

**Corollary P5.7.90 (sampling the circle).** Let $f$ be as above, $0 < r < R$ and $N \ge 1$, and let $\omega = e^{2\pi i/N}$. For $0 \le n < N$,
$$\frac{1}{N}\sum_{k=0}^{N-1}f(r\omega^k)\,\omega^{-kn}\,r^{-n} = a_n + a_{n+N}r^N + a_{n+2N}r^{2N} + \cdots.$$

Node: none · Lean: not yet stated

The corollary is the roots of unity filter of Section 7.1 applied at the radius $r$, and it turns the integral into a finite sum that a program can evaluate. It says that $N$ values of $f$ give $a_n$ with an error that is geometrically small in $N$, because the first neglected coefficient is $a_{n+N}$ and it is multiplied by $r^N$.

**Example P5.7.91 (the exponential).** For $f = e^z$ the Cauchy estimate says $\frac1{n!} \le e^rr^{-n}$ for every $r > 0$. The right side is least at $r = n$, where it is $e^n/n^n$, so $n! \ge (n/e)^n$ for $n \ge 1$. For $n = 10$ this gives $10! = 3628800 \ge 453999$.

**Example P5.7.92 (Fibonacci numbers from samples).** Take $f(z) = \frac{z}{1 - z - z^2}$, which is analytic on $|z| < 1/\varphi = 0.618$, and $r = \frac12$, $n = 10$. With $N = 64$ points the left side of the corollary is $55.00007$, and $a_{10} = F_{10} = 55$, with the first neglected term $a_{74}r^{64} = F_{74}2^{-64} = 7\cdot10^{-5}$. With $N = 16$ the sample sum is $56.92$, since then $a_{26}r^{16} = F_{26}2^{-16} = 1.9$ is the first neglected term.

### Proof

*Proof of the rules for contour integrals.* All four come from substitution in the ordinary integral. Items 1 and 3 hold for the ordinary integral on each piece, and the sum over the pieces gives them for the whole path. For item 2 let $\delta(t) = \gamma(a + b - t)$, so that $\delta'(t) = -\gamma'(a + b - t)$, and substitute $s = a + b - t$: $\int_a^bf(\delta(t))\delta'(t)\,dt = -\int_a^bf(\gamma(a + b - t))\gamma'(a + b - t)\,dt = -\int_a^bf(\gamma(s))\gamma'(s)\,ds$. For item 4 put $\delta = \gamma\circ\varphi$. By the chain rule $\delta'(s) = \gamma'(\varphi(s))\varphi'(s)$, and the substitution $t = \varphi(s)$ gives $\int_c^df(\gamma(\varphi(s)))\gamma'(\varphi(s))\varphi'(s)\,ds = \int_a^bf(\gamma(t))\gamma'(t)\,dt$. $\square$

*Proof of the ML estimate.* The idea is to rotate the integral onto the positive real axis. Let $\int g\,dt = \rho e^{i\theta}$ with $\rho \ge 0$. Then $\rho = e^{-i\theta}\int g\,dt = \int e^{-i\theta}g\,dt$ is real, so it equals the real part $\int\operatorname{Re}(e^{-i\theta}g)\,dt \le \int|g|\,dt$. For the path, $|f(\gamma(t))\gamma'(t)| \le M|\gamma'(t)|$, and integrating gives $ML(\gamma)$. $\square$

*Proof of Theorem P5.7.79.* The idea is the fundamental theorem of calculus, one piece at a time. On a piece where $\gamma$ is smooth, the function $F\circ\gamma$ has the derivative $F'(\gamma(t))\gamma'(t) = f(\gamma(t))\gamma'(t)$ by the chain rule of Section 7.2 applied with a real increment $h$. This derivative is continuous, so by the fundamental theorem of calculus the integral over the piece is the difference of $F\circ\gamma$ at its ends. Adding over the pieces telescopes to $F(\gamma(b)) - F(\gamma(a))$. $\square$

*Proof of Goursat's theorem.* The idea is to halve the triangle until it is so small that $f$ is nearly linear, and a linear function has a primitive. For a closed triangle $\Delta$ write $I(\Delta) = \oint_{\partial\Delta}f\,dz$, and let $T$ have perimeter $p$ and diameter $d$.

Join the midpoints of the three sides. This divides $T$ into four triangles $\Delta_1, \dots, \Delta_4$ similar to $T$ with half the sides, all with the same orientation as $T$. In $\sum I(\Delta_j)$ each interior segment is traversed once in each direction, and these integrals cancel by the rule for reversal, so $I(T) = \sum_{j=1}^4I(\Delta_j)$. Hence some $\Delta_j$ has $|I(\Delta_j)| \ge |I(T)|/4$. Call it $T_1$. Repeating gives closed triangles $T \supset T_1 \supset T_2 \supset \cdots$ with $|I(T_k)| \ge 4^{-k}|I(T)|$, perimeter $p_k = 2^{-k}p$ and diameter $d_k = 2^{-k}d$.

The $T_k$ are nested compact sets, so they have a common point $z_0 \in T \subset U$. Let $\varepsilon > 0$. Since $f$ is differentiable at $z_0$, there is $\delta > 0$ with $|f(z) - f(z_0) - f'(z_0)(z - z_0)| \le \varepsilon|z - z_0|$ for $|z - z_0| < \delta$. For $k$ so large that $d_k < \delta$, $T_k$ lies in this disc, since it contains $z_0$. The linear function $f(z_0) + f'(z_0)(z - z_0)$ has a primitive, so its integral around $\partial T_k$ is $0$ by Theorem P5.7.79. So $I(T_k)$ equals the integral of the difference, and by the ML estimate $|I(T_k)| \le \varepsilon d_kp_k = \varepsilon4^{-k}dp$. Therefore $4^{-k}|I(T)| \le |I(T_k)| \le \varepsilon4^{-k}dp$, so $|I(T)| \le \varepsilon dp$ for every $\varepsilon > 0$, and $I(T) = 0$. $\square$

*Proof of Cauchy's theorem for a disc.* The idea is to build the primitive by integrating along segments from the centre, and to use Goursat's theorem to show that its derivative is $f$. Let $D$ have centre $c$. The function $f$ is continuous, since it is differentiable. Put $F(z) = \int_{[c, z]}f(w)\,dw$ for $z \in D$. Let $z, z + h \in D$. The triangle with vertices $c$, $z$, $z + h$ lies in $D$, because a disc is convex, so Goursat's theorem gives $\int_{[c,z]}f + \int_{[z, z+h]}f + \int_{[z + h, c]}f = 0$. By the rule for reversal this reads $F(z + h) - F(z) = \int_{[z, z+h]}f\,dw$. Since $\int_{[z, z+h]}dw = h$,
$$\frac{F(z + h) - F(z)}h - f(z) = \frac1h\int_{[z, z+h]}\bigl(f(w) - f(z)\bigr)\,dw,$$
and by the ML estimate the modulus of the right side is at most $\max_{w \in [z, z+h]}|f(w) - f(z)|$, which tends to $0$ with $h$ by continuity of $f$. So $F' = f$. The statement on closed paths is Theorem P5.7.79. $\square$

*Proof of the coefficient formula.* The idea is to integrate the series term by term, which the uniform convergence of Section 7.2 allows, and to apply the integral of $z^k$. Fix $0 < r < R$ and $n \ge 0$. On $|z| = r$ the partial sums $s_N(z) = \sum_{k \le N}a_kz^k$ converge to $f$ uniformly, so $g_N = s_N/z^{n+1}$ converges uniformly to $g = f/z^{n+1}$, and by the ML estimate $\bigl|\oint g\,dz - \oint g_N\,dz\bigr| \le 2\pi r\max_{|z| = r}|g - g_N| \to 0$. Now $\oint g_N\,dz = \sum_{k \le N}a_k\oint z^{k-n-1}\,dz$, and by the example on powers of a circle each integral is $0$ except $k = n$, where it is $2\pi i$. So $\oint g_N\,dz = 2\pi ia_n$ for $N \ge n$, and $\oint g\,dz = 2\pi ia_n$. The second form comes from $z = re^{it}$, $dz = ire^{it}\,dt$: $\frac1{2\pi i}\int_0^{2\pi}\frac{f(re^{it})}{r^{n+1}e^{i(n+1)t}}ire^{it}\,dt = \frac1{2\pi r^n}\int_0^{2\pi}f(re^{it})e^{-int}\,dt$. $\square$

*Proof of the Cauchy estimate.* Apply the ML estimate to the second form of the coefficient. The modulus of the second form is at most $\frac1{2\pi r^n}\cdot2\pi M(r)$ by the ML estimate. $\square$

*Proof of sampling the circle.* The idea is to insert the series and let the filter act on each term. The sum equals $\frac1N\sum_{k}\sum_{m \ge 0}a_mr^{m-n}\omega^{k(m-n)}$, and the double series converges absolutely, so the order may be changed. For each $m$, $\frac1N\sum_{k=0}^{N-1}\omega^{k(m-n)}$ is $1$ when $N$ divides $m - n$ and $0$ otherwise, by the roots of unity filter. The $m$ with $N \mid m - n$ and $m \ge 0$ are $m = n + jN$ for $j \ge 0$ (as $0 \le n < N$), and they give $\sum_ja_{n+jN}r^{jN}$. $\square$

### Examples

**Example P5.7.93 (the central binomial coefficient from a bound).** The function $(1 - 4z)^{-1/2} = \sum\binom{2n}nz^n$ is analytic on $|z| < \frac14$, and on $|z| = r < \frac14$ its modulus is at most $(1 - 4r)^{-1/2}$. The Cauchy estimate gives $\binom{2n}n \le r^{-n}(1 - 4r)^{-1/2}$, and with $r = \frac14(1 - \frac1n)$, $r^{-n} = 4^n(1 - \frac1n)^{-n}$ and $(1 - 4r)^{-1/2} = \sqrt n$, so $\binom{2n}n \le 4^n\sqrt n\,(1 - \frac1n)^{-n}$. Since $(1 - \frac1n)^{-n} \to e$, this shows $\binom{2n}n = O(4^n\sqrt n)$. The truth is $\binom{2n}{n} \sim 4^n/\sqrt{\pi n}$: the Cauchy estimate gives the exponential rate $4^n$ at once and loses a factor of order $n$ in the polynomial part. Recovering the exact order from the behaviour of the function near $z = \frac14$ is the subject of Chapter 9.

**Example P5.7.94 (the coefficients of a rational function by sampling).** Let $f = 1/(1 - z)$, $r = \frac12$, $N = 8$ and $n = 3$. The corollary says that the sample sum is $a_3 + a_{11}r^8 + a_{19}r^{16} + \cdots = \sum_{j \ge 0}2^{-8j} = \frac{256}{255} = 1.003922$, because all $a_m = 1$. The error $\frac1{255}$ is about $2^{-8} = r^N$, the size of the first neglected term.

### Exercises

Exercises 1 to 5 compute integrals, by parametrising, by a primitive or by the ML estimate, and Exercise 4 is the quickest route to the fact that $1/z$ has no primitive on the punctured plane. Exercise 6 extends Goursat's theorem, Exercise 7 uses the Cauchy estimate, and Exercise 8 uses the coefficient formula with the series inserted; Exercises 9 and 10 measure how much the Cauchy estimate and the sampling corollary lose, and Exercise 11 leads to the winding number of Chapter 8.

1. [10] Compute $\int_\gamma\bar z\,dz$ for $\gamma = [0, 1 + i]$ and for the unit circle.
2. [M15] Compute $\oint z^2\,dz$ and $\oint\bar z\,dz$ around the boundary of the square with vertices $0, 1, 1 + i, i$, taken in this order.
3. [M20] Show that $\bigl|\oint_{|z|=3}\frac{dz}{z^2 - 1}\bigr| \le \frac{3\pi}4$, and find the integral exactly by observing that $\frac{1}{z^2-1} = \frac12\bigl(\frac1{z-1} - \frac1{z+1}\bigr)$ and using that $\oint_{|z| = 3}\frac{dz}{z - a} = 2\pi i$ for $|a| < 3$.
4. [M20] Let $\gamma_1(t) = e^{it}$ and $\gamma_2(t) = e^{-it}$ for $t \in [0, \pi]$, two paths from $1$ to $-1$. Compute $\int dz/z$ along each, and use the difference to show again that no function holomorphic on $\mathbb C\setminus\{0\}$ has the derivative $1/z$.
5. [M23] Find a primitive of $z^2e^z$ and compute $\int_{[0, i]}z^2e^z\,dz$.
6. [M25] Prove Goursat's theorem for $f$ continuous on $U$ and holomorphic on $U\setminus\{p\}$. Hint: subdivide $T$ so that $p$ is a vertex of every triangle that contains it, and use the ML estimate on a tiny triangle at $p$.
7. [M25] Let $f(z) = \sum a_nz^n$ have radius $\infty$ and suppose $|f(z)| \le A(1 + |z|^k)$ for all $z$, with an integer $k \ge 0$. Prove that $a_n = 0$ for $n > k$.
8. [M22] Prove Parseval's identity: if $f(z) = \sum a_nz^n$ for $|z| < R$ and $0 < r < R$, then $\frac1{2\pi}\int_0^{2\pi}|f(re^{it})|^2dt = \sum_n|a_n|^2r^{2n}$. Show also that $f(0) = \frac1{2\pi}\int_0^{2\pi}f(re^{it})\,dt$, so that the value at the centre is the mean over the circle.
9. [M26] For $f = 1/(1 - z)$ the Cauchy estimate gives $1 = |a_n| \le r^{-n}/(1 - r)$ for $0 < r < 1$. Find the $r$ that makes the right side smallest, and show that the best bound exceeds $1$ by a factor that is about $e\,n$ for large $n$. Then do the same for $f = e^z$ and show that the best bound exceeds $1/n!$ by a factor that is about $\sqrt{2\pi n}$, by Stirling's formula of Chapter 4.
10. [M18] Apply the corollary on sampling to $f(z) = e^z$ with $r = 1$, $N = 8$ and $n = 0$, and show that the average of $e^{\omega^k}$ over $k = 0, \dots, 7$ differs from $1$ by less than $2.5\cdot10^{-5}$.
11. [M30] Let $\gamma : [a, b] \to \mathbb C\setminus\{0\}$ be a closed path. Prove that $\frac1{2\pi i}\oint_\gamma\frac{dz}z$ is an integer. Hint: put $g(t) = \int_a^t\gamma'(s)/\gamma(s)\,ds$ and differentiate $\gamma(t)e^{-g(t)}$.

### Lean

Mathlib has the circle integral with its norm bound, the vanishing of the integral around a circle for a function that is continuous on the closed disc and differentiable off a countable set, the existence of a primitive on a disc, the power series expansion of a function that is differentiable on a disc with the coefficients given by circle integrals, and the Cauchy estimate for the $n$th derivative, which is the estimate here multiplied by $n!$. Its proofs go through rectangles rather than triangles, so the triangle form of Goursat's theorem has no statement of its own, and neither has the sampling corollary.

### Notes and history

Cauchy defined the integral along a path in 1825 and proved the theorem on closed paths for functions with continuous derivative; Goursat removed this assumption in 1900. The coefficient formula in the form of a circle integral is also Cauchy's. Its use to estimate the coefficients of generating functions is the starting point of the saddle point method of Chapter 10.
