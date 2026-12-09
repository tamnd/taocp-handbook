---
title: Derivatives, power series and the elementary functions
follows: "1.2.9"
sources: [Knu97, FlSe09, dBr81, GrKn90]
reads_with: [FlSe09:B.1, FlSe09:B.2, dBr81:5, GrKn90:2.5]
requires: [P2, P3, P5.1, P5.7]
nodes: [TAXX69HR0S]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Derivatives, power series and the elementary functions

### Statement

A generating function $\sum a_n z^n$ is two things at once: a formal series, which P3 manipulates without regard to convergence, and a function of $z$, which can be evaluated, differentiated and integrated. The two views agree only inside a disc, and this section says exactly where the disc ends and what the sum is like inside it. The derivative comes first, because the disc turns out to be a region where the sum has a derivative at every point, and the complex derivative is a much stronger condition than the real one.

**Definition P5.7.30 (complex derivative).** Let $f$ be defined on a disc around $z_0$. The function $f$ is *differentiable at $z_0$* when the limit
$$f'(z_0) = \lim_{h \to 0,\ h \in \mathbb C \setminus \{0\}}\frac{f(z_0 + h) - f(z_0)}{h}$$
exists. Here $h$ tends to $0$ through all complex values, from every direction.

Node: none · Lean: `HasDerivAt`, `DifferentiableAt ℂ`, from Mathlib

The limit must be the same whichever way $h$ approaches $0$, and that is what makes the condition strong: a real function of two variables has a different derivative in each direction, and complex differentiability says that all of them are one number times the direction. Two examples show how much this demands, one function that passes and two that fail.

**Example P5.7.31 (a function that is differentiable).** For $f(z) = z^2$, $\frac{(z_0 + h)^2 - z_0^2}{h} = 2z_0 + h \to 2z_0$. The same computation as for real variables gives $(z^n)' = nz^{n-1}$ for every integer $n \ge 0$, with $\frac{(z_0+h)^n - z_0^n}{h} = \sum_{j<n}(z_0 + h)^jz_0^{n-1-j} \to nz_0^{n-1}$.

**Example P5.7.32 (two functions that are not).** Conjugation is the simplest function that looks harmless. For $f(z) = \bar z$ the quotient is $\bar h/h$, which is $1$ for real $h$ and $-1$ for $h = it$ with real $t$, so there is no limit at any point. For $f(z) = |z|^2 = z\bar z$ the quotient at $z_0$ is $\bar z_0 + z_0\bar h/h + \bar h$. At $z_0 = 0$ it is $\bar h \to 0$, so $f'(0) = 0$, but at $z_0 \ne 0$ the term $z_0\bar h/h$ takes every value of modulus $|z_0|$, so there is no limit. So $|z|^2$ has a complex derivative at one point only, and a function can be smooth in the real sense and still be nowhere differentiable in the complex one.

**Theorem P5.7.33 (rules of differentiation).** Let $f$ and $g$ be differentiable at $z_0$. Then $f$ is continuous at $z_0$, and $f + g$, $fg$ and, when $g(z_0) \ne 0$, $f/g$ are differentiable at $z_0$ with
$$(f + g)' = f' + g',\qquad (fg)' = f'g + fg',\qquad (f/g)' = \frac{f'g - fg'}{g^2}.$$
If $g$ is differentiable at $z_0$ and $f$ is differentiable at $g(z_0)$, then $(f \circ g)'(z_0) = f'(g(z_0))\,g'(z_0)$.

Node: none · Lean: `HasDerivAt.mul`, `HasDerivAt.div`, `HasDerivAt.comp`, from Mathlib

So polynomials and rational functions are differentiable wherever they are defined, with the rules of the first course. What is new in the complex plane is the connection between the derivative and the two real variables, and it gives a test that needs no limits.

**Theorem P5.7.34 (the Cauchy-Riemann equations).** Write $f = u + iv$ with real $u$, $v$ and $z = x + iy$. (a) If $f$ is differentiable at $z_0 = x_0 + iy_0$, then $u$ and $v$ have partial derivatives there with
$$u_x = v_y,\qquad u_y = -v_x,$$
and $f'(z_0) = u_x + iv_x$. (b) If $u$ and $v$ have continuous partial derivatives on an open set $U$ that satisfy these equations at every point, then $f$ is differentiable at every point of $U$.

Node: none · Lean: not yet stated

The equations say that the real derivative of $f$, a real $2 \times 2$ matrix, is multiplication by a complex number: it must be a rotation combined with a scaling, with no shear. The two examples apply the test to a function that passes and to two that fail.

**Example P5.7.35 (the exponential).** For $f = e^z$, $u = e^x\cos y$ and $v = e^x\sin y$. Then $u_x = e^x\cos y = v_y$ and $u_y = -e^x\sin y = -v_x$, so the equations hold, and $f' = u_x + iv_x = e^x(\cos y + i\sin y) = e^z$.

**Example P5.7.36 (a function that fails the equations).** For $f = \bar z$, $u = x$ and $v = -y$, so $u_x = 1$ and $v_y = -1$, and the first equation fails everywhere. For $f = |z|^2$, $u = x^2 + y^2$ and $v = 0$: $u_x = 2x$ and $v_y = 0$, $u_y = 2y$ and $v_x = 0$, so both equations hold only at $x = y = 0$, which matches the computation above.

**Definition P5.7.37 (holomorphic function).** A function $f$ on an open set $U$ is *holomorphic* on $U$ if it is differentiable at every point of $U$. A function holomorphic on all of $\mathbb C$ is *entire*.

Node: none · Lean: `DifferentiableOn ℂ`, from Mathlib

**Example P5.7.38 (holomorphic functions).** Every polynomial is entire, and a rational function $p/q$ is holomorphic on the open set where $q \ne 0$. The function $1/(1 + z^2)$ is holomorphic off the two points $\pm i$.

**Example P5.7.39 (not holomorphic anywhere).** $\bar z$, $\operatorname{Re} z$ and $|z|$ are not holomorphic on any open set. For $\bar z$ this is the computation above. The function $\operatorname{Re} z = (z + \bar z)/2$ has $u = x$, $v = 0$, and $u_x = 1 \ne 0 = v_y$, so it fails the first equation everywhere. The function $|z|$ has $u = \sqrt{x^2 + y^2}$ and $v = 0$; off the origin $u_x = x/|z|$ and $u_y = y/|z|$ are not both $0$, while $v_x = v_y = 0$, so the equations fail at every point $z \ne 0$, and every open set has such points.

The first consequence of differentiability on an open set is the analogue of "zero derivative means constant". On a set that falls into pieces it fails, as $f = 0$ on one disc and $1$ on a disjoint one shows, which is why the domains of Section 7.1 matter.

**Theorem P5.7.40 (zero derivative).** If $f$ is holomorphic on a domain $U$ and $f' = 0$ on $U$, then $f$ is constant. In particular two holomorphic functions on a domain with the same derivative differ by a constant, and a holomorphic function with real values on a domain is constant.

Node: none · Lean: `IsOpen.is_const_of_deriv_eq_zero`, from Mathlib

**Example P5.7.41 (two primitives).** On the disc $|z| < 1$ the functions $\frac{1}{1 - z}$ and $\frac{1}{1-z} + 7i$ have the same derivative $\frac{1}{(1-z)^2}$ and differ by $7i$.

**Example P5.7.42 (what fails without a domain).** Let $U$ be the union of $D(0, 1)$ and $D(5, 1)$ and $f = 0$ on the first, $1$ on the second. Then $f$ is holomorphic on $U$ with $f' = 0$, and it is not constant.

Now the power series, which are the link to P3. A series $\sum a_n (z - c)^n$ that converges at one point converges at every nearer point, and this single fact produces a disc; the definition below names its radius.

**Definition P5.7.43 (power series, radius of convergence).** A *power series* about $c$ is $\sum_{n \ge 0}a_n(z - c)^n$ with $a_n \in \mathbb C$. Its *radius of convergence* is $R = \sup\{r \ge 0 : (|a_n|r^n)_n \text{ is bounded}\} \in [0, \infty]$.

Node: none · Lean: `FormalMultilinearSeries.radius`, from Mathlib

**Example P5.7.44 (three series).** $\sum z^n$ is bounded by $1$ when $r \le 1$ and unbounded for $r > 1$, so $R = 1$. $\sum z^n/n!$ has $R = \infty$, since $r^n/n! \to 0$ for every $r$. $\sum n!\,z^n$ has $R = 0$: $n!\,r^n \to \infty$ for every $r > 0$, so the series converges only at $z = 0$.

**Example P5.7.45 (a lacunary series).** The series $\sum_{k \ge 0} z^{k^2} = 1 + z + z^4 + z^9 + \cdots$ has $a_n = 1$ when $n$ is a square and $a_n = 0$ otherwise. The quotients $a_{n+1}/a_n$ are not defined, but the terms $|a_n|r^n$ are bounded exactly for $r \le 1$, so $R = 1$.

**Theorem P5.7.46 (convergence of a power series).** Let $R$ be the radius of $\sum a_n (z - c)^n$.

1. For $|z - c| < R$ the series converges absolutely, and for $0 \le r < R$ it converges uniformly on $|z - c| \le r$: the tail $\sum_{n > N}|a_n|r^n$ tends to $0$ and bounds the error uniformly in $z$. For $|z - c| > R$ the terms are unbounded and the series diverges.
2. (Cauchy and Hadamard.) $R = 1/\limsup_{n\to\infty}|a_n|^{1/n}$, read as $\infty$ when the limsup is $0$ and as $0$ when it is $\infty$.
3. If $|a_{n+1}/a_n| \to L$ in $[0, \infty]$, then $R = 1/L$.

Node: none · Lean: `FormalMultilinearSeries.radius_eq_liminf`, `FormalMultilinearSeries.le_radius_of_bound`, from Mathlib

Nothing is said about $|z - c| = R$, and nothing can be said in general: the next example shows a series that diverges at one point of the circle and converges at another, and the one after it shows the radius of a function that is smooth on the whole real line.

**Example P5.7.47 (the boundary).** $\sum z^n/n$ has $R = 1$ by item 3. At $z = 1$ it is the harmonic series and diverges; at $z = -1$ it is $-\ln 2 = -0.693147$ and converges, though not absolutely. The sum $\sum z^n/n^2$ has $R = 1$ and converges absolutely at every point of the circle.

**Example P5.7.48 (the radius of $1/(1+z^2)$).** The series $1 - z^2 + z^4 - \cdots$ has $|a_n| = 1$ for even $n$ and $0$ for odd $n$, so $\limsup|a_n|^{1/n} = 1$ and $R = 1$. At $z = 1$ the real function $1/(1 + z^2)$ is smooth, yet the series diverges there: its terms alternate between $1$ and $-1$. The function has the poles $\pm i$ at distance $1$ from $0$, and Chapter 8 shows that this is no accident.

The coefficient test of item 2 runs from the growth of $a_n$ to the size of the disc, and the asymptotic analysis of the volume uses it in reverse: the later chapters find the growth of $a_n$ from the size of the disc. The Fibonacci series, whose growth is known from Binet's formula, shows the test at work.

**Example P5.7.49 (the Fibonacci series).** Binet's formula $F_n = (\varphi^n - \psi^n)/\sqrt5$ with $\varphi = \frac{1 + \sqrt5}2$ and $\psi = \frac{1 - \sqrt5}{2}$ gives $F_n^{1/n} \to \varphi$, since $|\psi| < \varphi$ and $\varphi^n/\sqrt 5$ has the $n$th root tending to $\varphi$. So $\sum F_nz^n$ has $R = 1/\varphi = 0.618034$. This agrees with the denominator of $z/(1 - z - z^2)$, whose roots are $1/\varphi$ and $-\varphi$; the nearest root, $1/\varphi$, is at the distance $R$. At $z = \frac12$ the sum is $\frac{1/2}{1 - 1/2 - 1/4} = 2$.

An asymptotic calculation rarely needs the whole sum of a series near $0$; it needs the first few terms and a bound on the rest that is of the size of the first term left out. Such a bound holds under the weakest assumption there is, convergence at a single point, and it is the content of eq. 1.2.11.1(11). Convergence gives only that the terms $a_nz_0^n$ are bounded, and the proof uses nothing else.

**Theorem P5.7.50 (a series that converges at one point).** Let $\sum a_nz^n$ converge at $z_0 \ne 0$, so that $M = \sup_n|a_nz_0^n| < \infty$, and let $f(z)$ be its sum. Then for every $m \ge 0$ and every $z$ with $|z| \le |z_0|/2$,
$$\Bigl|f(z) - \sum_{k < m}a_kz^k\Bigr| \le 2M\Bigl|\frac{z}{z_0}\Bigr|^m.$$
In particular $f(z) = a_0 + a_1z + \cdots + a_{m-1}z^{m-1} + O(z^m)$ as $z \to 0$, with the constant $2M/|z_0|^m$ in the sense of Chapter 1.

Node: TAXX69HR0S · Lean: `TAOCP.S1_2_11.eq11`

**Example P5.7.51 (the exponential).** The series of $e^z$ converges at $z_0 = 1$ with $M = 1$. For $m = 3$ and $z = \frac12$ the theorem bounds the remainder $e^{1/2} - (1 + \frac12 + \frac18) = 1.648721 - 1.625 = 0.023721$ by $2\cdot\frac18 = 0.25$. The bound is loose by a factor of about $10$, as it must be for a single estimate that covers every series that converges at $z_0$.

**Example P5.7.52 (a series that converges at the boundary).** $\sum_{n \ge 1}z^n/n$ converges at $z_0 = -1$ with $M = 1$. For $m = 4$ and $z = \frac12$, the sum $-\operatorname{Log}(1 - z) = \ln 2$ differs from $\frac12 + \frac18 + \frac1{24}$ by $0.693147 - 0.666667 = 0.026481$, and the bound is $2/16 = 0.125$.

The remaining question is whether the operations of P3 on formal series, which are addition, multiplication, differentiation and the reading of coefficients, still mean the same thing on the functions. They do, inside the disc, and this theorem makes the correspondence between the two exact.

**Theorem P5.7.53 (algebra and calculus of power series).** Let $f(z) = \sum a_nz^n$ and $g(z) = \sum b_nz^n$ have radii at least $\rho > 0$.

1. For $|z| < \rho$, $f(z) + g(z) = \sum(a_n + b_n)z^n$ and $f(z)g(z) = \sum c_nz^n$ with $c_n = \sum_{k=0}^na_kb_{n-k}$, both series converging absolutely.
2. The radius of $\sum na_nz^{n-1}$ equals the radius $R$ of $f$, and $f$ is holomorphic on $|z| < R$ with $f'(z) = \sum_{n \ge 1}na_nz^{n-1}$.
3. Hence $f$ has complex derivatives of every order on $|z| < R$, and $a_k = f^{(k)}(0)/k!$.
4. If $\sum a_nz^n = \sum b_nz^n$ for all $z$ with $|z| < r$, for some $r > 0$, then $a_n = b_n$ for all $n$.

Node: none · Lean: `HasFPowerSeriesAt.hasDerivAt`, from Mathlib

Items 1 and 2 say that the sum, the product, the derivative of formal series in P3 agree with the sum, the product and the derivative of the functions on the disc, and item 4 says that no information is lost when a series is replaced by the function that it defines.

**Example P5.7.54 (the product of two geometric series).** $\frac1{1 - z}\cdot\frac{1}{1-z} = \sum_n(n+1)z^n$ for $|z| < 1$, the coefficient $c_n = \sum_{k=0}^n1\cdot1 = n + 1$. By item 2 the derivative of $\sum z^n = \frac1{1-z}$ is $\sum nz^{n-1} = \frac1{(1-z)^2}$, the same series.

**Example P5.7.55 (a coefficient from the derivative).** For $f = e^z$, $f^{(k)}(0) = 1$ for all $k$, so $a_k = 1/k!$, the series itself. For $f(z) = \frac{z}{1 - z - z^2}$ the quotient rule gives $f' = \frac{1 + z^2}{(1 - z - z^2)^2}$, so $f(0) = 0$, $f'(0) = 1$ and $f''(0) = 2$. Hence $a_1 = 1$ and $a_2 = f''(0)/2 = 1$, which are $F_1$ and $F_2$.

**Definition P5.7.56 (analytic function).** A function $f$ on an open set $U$ is *analytic* on $U$ if every $c \in U$ has a disc $D(c, r) \subset U$ on which $f(z) = \sum a_n(z - c)^n$ for some coefficients $a_n$.

Node: none · Lean: `AnalyticOnNhd ℂ`, from Mathlib

By item 2 of the last theorem an analytic function is holomorphic. The converse is Chapter 8, and it is the reason that the two words are used for the same functions from then on; it is not obvious, because a derivative at every point is a condition about limits of quotients, and a power series is a condition about all derivatives at once.

**Example P5.7.57 (a polynomial).** A polynomial $p$ is analytic on $\mathbb C$, and its series about $c$ is the finite expansion $p(z) = \sum_k\frac{p^{(k)}(c)}{k!}(z - c)^k$, by item 3 with the series of finite length. For $p(z) = z^3$ and $c = 1$: $z^3 = 1 + 3(z - 1) + 3(z - 1)^2 + (z - 1)^3$.

**Example P5.7.58 (a series is analytic inside its disc).** The function $\sum z^n$ is analytic on $|z| < 1$, and equals $1/(1 - z)$ there. Its series about $c = \frac12$ is $\frac{1}{1 - z} = \frac{2}{1 - 2(z - \frac12)} = 2\sum 2^n(z - \frac12)^n$, valid for $|z - \frac12| < \frac12$: the new disc reaches to the pole at $1$ and stays inside the first disc.

The functions that the rest of the book uses all come from series, and the last theorem of the section collects their derivatives and expansions.

**Theorem P5.7.59 (the elementary functions).**

1. $\exp$ is entire with $\exp' = \exp$. The functions $\cos z = \sum(-1)^nz^{2n}/(2n)!$ and $\sin z = \sum(-1)^nz^{2n+1}/(2n+1)!$ are entire with $\cos' = -\sin$ and $\sin' = \cos$, $\cos z = (e^{iz} + e^{-iz})/2$, $\sin z = (e^{iz} - e^{-iz})/(2i)$ and $\cos^2z + \sin^2z = 1$. They are not bounded: $\cos(iy) = \cosh y$.
2. $\operatorname{Log}$ is holomorphic on the slit plane $\mathbb C^-$ with $\operatorname{Log}'z = 1/z$, and $z^\alpha$ is holomorphic there with $(z^\alpha)' = \alpha z^{\alpha-1}$.
3. For $|z| < 1$, $\operatorname{Log}(1 + z) = \sum_{n \ge 1}(-1)^{n-1}z^n/n$.
4. For $|z| < 1$ and any $\alpha \in \mathbb C$, $(1 + z)^\alpha = \sum_{n \ge 0}\binom{\alpha}{n}z^n$, where $\binom\alpha n = \alpha(\alpha-1)\cdots(\alpha - n+1)/n!$.

Node: none · Lean: `Complex.hasDerivAt_exp`, `Complex.hasStrictDerivAt_log`, `Complex.hasSum_taylorSeries_neg_log`, from Mathlib

Item 4 with $\alpha$ a natural number is the binomial theorem; for other $\alpha$ it is the series that P3 uses for generating functions of the type $(1 - 4z)^{-1/2}$, and the two examples below are the ones that matter most.

**Example P5.7.60 (the central binomial series).** $\binom{-1/2}{n}(-4)^n = \binom{2n}n$: $\binom{-1/2}1(-4) = 2$ and $\binom{-1/2}{2}\cdot16 = \frac{(-\frac12)(-\frac32)}{2}\cdot16 = 6$. So $(1 - 4z)^{-1/2} = \sum_n\binom{2n}nz^n = 1 + 2z + 6z^2 + 20z^3 + \cdots$ for $|z| < \frac14$. At $z = 0.1$ both sides equal $1.290994$.

**Example P5.7.61 (the Catalan series).** Item 4 with $\alpha = \frac12$ gives $(1-4z)^{1/2} = 1 - 2z - 2z^2 - 4z^3 - 10z^4 - \cdots$, so $\frac{1 - \sqrt{1 - 4z}}{2z}$ has the coefficients $C_n = \binom{2n}{n}/(n+1) = 1, 1, 2, 5, 14, 42, \dots$. At $z = 0.2$ the function is $\frac{1 - \sqrt{0.2}}{0.4} = 1.381966$ and the partial sums converge to the same number, slowly, since the radius is $\frac14$ and $0.2$ is near it.

### Proof

*Proof of Theorem P5.7.33.* The device is to rewrite differentiability as an expansion with a small error: $f$ is differentiable at $z_0$ with derivative $f'(z_0)$ exactly when $f(z_0 + h) = f(z_0) + h\bigl(f'(z_0) + \varepsilon(h)\bigr)$ with $\varepsilon(h) \to 0$. Continuity follows, as $f(z_0 + h) - f(z_0) = h(\cdots) \to 0$. For the product, $f(z_0 + h)g(z_0 + h) - f(z_0)g(z_0) = h\bigl[f'g + fg' + o(1)\bigr] + h^2(\cdots)$, and dividing by $h$ gives $f'g + fg'$. For the quotient write $\frac{1}{g(z_0 + h)} - \frac1{g(z_0)} = -\frac{g(z_0 + h) - g(z_0)}{g(z_0 + h)g(z_0)}$; since $g$ is continuous at $z_0$ the right side divided by $h$ tends to $-g'(z_0)/g(z_0)^2$, and the product rule gives the formula for $f/g$. For the composition put $w_0 = g(z_0)$ and $k = g(z_0 + h) - w_0$; then $f(g(z_0 + h)) - f(w_0) = k\bigl(f'(w_0) + \varepsilon(k)\bigr)$, where $\varepsilon(0) = 0$, and $k/h \to g'(z_0)$, $k \to 0$ by continuity. $\square$

*Proof of the Cauchy-Riemann equations.* The idea is to approach $z_0$ along the two axes. (a) Let $h = t$ be real. The quotient $\frac{f(z_0 + t) - f(z_0)}{t}$ tends to $f'(z_0)$ and equals $\frac{u(x_0 + t, y_0) - u(x_0, y_0)}{t} + i\frac{v(x_0 + t, y_0) - v(x_0, y_0)}{t}$; a complex limit exists exactly when the real and the imaginary part have limits, so $u_x$, $v_x$ exist and $f' = u_x + iv_x$. Let $h = it$. The quotient is $\frac{f(z_0 + it) - f(z_0)}{it} = \frac{1}{i}\bigl(u_y + iv_y\bigr) + o(1)$, so $f' = -iu_y + v_y$. Comparing the two expressions for $f'$ gives $u_x = v_y$ and $v_x = -u_y$.

(b) Continuous partial derivatives make $u$ and $v$ differentiable in the real sense (a standard fact of real analysis), so for $h = h_1 + ih_2$, $f(z_0 + h) - f(z_0) = (u_xh_1 + u_yh_2) + i(v_xh_1 + v_yh_2) + o(|h|)$. Substitute $u_y = -v_x$ and $v_y = u_x$: the main part is $u_xh_1 - v_xh_2 + i(v_xh_1 + u_xh_2) = (u_x + iv_x)(h_1 + ih_2)$. Dividing by $h$ gives $f(z_0 + h) - f(z_0) = h(u_x + iv_x) + o(|h|)$, so $f'(z_0) = u_x + iv_x$. $\square$

*Proof of Theorem P5.7.40.* The idea is to reduce to a real variable along segments. Let $p, q \in U$ with the segment $[p, q] \subset U$, and put $g(t) = f(p + t(q - p))$ for $t \in [0, 1]$. By the chain rule $g'(t) = f'(p + t(q-p))(q - p) = 0$, so $\operatorname{Re} g$ and $\operatorname{Im} g$ are real functions with derivative $0$ on $[0, 1]$, hence constant by the mean value theorem, and $f(q) = f(p)$. Along a polygonal path in $U$ this gives the same value of $f$ at every vertex, and two points of the domain $U$ are joined by such a path. For the last statement, if $f$ is real valued then $v = 0$ and $f' = u_x + iv_x = u_x$ is real; by the second Cauchy-Riemann equation $u_x = v_y = 0$, so $f' = 0$. $\square$

*Proof of Theorem P5.7.46.* The idea is to compare with a geometric series for item 1, and to read the definition of $R$ against the $n$th roots for item 2. Item 1: pick $r < R$. By the definition of $R$ there is $r' \in (r, R]$ with $M = \sup_n|a_n|r'^n < \infty$ (otherwise $r$ would be an upper bound of the set whose supremum is $R$). Then $|a_n|r^n \le M(r/r')^n$, which is summable, and $|a_n(z - c)^n| \le |a_n|r^n$ for $|z - c| \le r$; the Weierstrass test gives absolute and uniform convergence, and the tail is bounded by $\sum_{n > N}M(r/r')^n \to 0$ independently of $z$. If $|z - c| > R$ then $|a_n||z-c|^n$ is unbounded, by the definition of $R$, so the terms do not tend to $0$.

Item 2: let $\lambda = \limsup|a_n|^{1/n}$ and $\rho = 1/\lambda$. If $r < \rho$, choose $r < s < \rho$; then $|a_n|^{1/n} < 1/s$ for all large $n$, so $|a_n|s^n < 1$ for large $n$, and the sequence $|a_n|s^n$ is bounded, whence $R \ge s > r$. So $R \ge \rho$. If $r > \rho$, choose $\rho < s < r$; then $|a_n|^{1/n} > 1/s$ for infinitely many $n$, and for those $n$, $|a_n|r^n > (r/s)^n \to \infty$, so the sequence is unbounded and $R \le r$. So $R \le \rho$.

Item 3: the ratio of consecutive terms is $|a_{n+1}z^{n+1}|/|a_nz^n| \to L|z|$. If $L|z| < 1$ the terms eventually decrease geometrically, so they are bounded and $R \ge |z|$; if $L|z| > 1$ the terms eventually increase, so they are unbounded and $R \le |z|$. Hence $R = 1/L$. $\square$

*Proof of Theorem P5.7.50.* The idea is to dominate the remainder by a geometric series. Convergence at $z_0$ forces $a_nz_0^n \to 0$, so $M$ is finite. With $q = |z/z_0| \le \frac12$, $|a_kz^k| = |a_kz_0^k|q^k \le Mq^k$. The remainder is at most $M\sum_{k \ge m}q^k = Mq^m/(1 - q) \le 2Mq^m$. The $O$-form follows: $|f(z) - \sum_{k<m}a_kz^k| \le (2M/|z_0|^m)|z|^m$ for $|z| \le |z_0|/2$. $\square$

*Proof of Theorem P5.7.53.* Item 1 is a rearrangement of an absolutely convergent double series, and item 2 is a bound on the error in the difference quotient of each term. Item 1: for $|z| < \rho$ both $\sum|a_nz^n|$ and $\sum|b_nz^n|$ converge, so the double series $\sum_{j,k}a_jb_kz^{j+k}$ converges absolutely and may be summed by the diagonals $j + k = n$, which gives $\sum c_nz^n$, or as a product of two sums.

Item 2: the radius. Since $n^{1/n} \to 1$, $\limsup|na_n|^{1/n} = \limsup|a_n|^{1/n}$, so by Cauchy-Hadamard $\sum na_nz^{n-1}$ and $\sum n(n-1)a_nz^{n-2}$ have the radius $R$ of $f$. The derivative: fix $z_0$ with $|z_0| < R$, choose $r$ with $|z_0| < r < R$, and take $0 < |h|$ so small that $|z_0 + h| \le r$. For $n \ge 1$, $\frac{(z_0 + h)^n - z_0^n}{h} = \sum_{j<n}(z_0 + h)^jz_0^{n-1-j}$, so
$$\frac{(z_0 + h)^n - z_0^n}{h} - nz_0^{n-1} = \sum_{j<n}\bigl[(z_0 + h)^j - z_0^j\bigr]z_0^{n-1-j}.$$
Each bracket is $h\sum_{i<j}(z_0 + h)^iz_0^{j-1-i}$ and has modulus at most $|h|jr^{j-1}$. So the modulus of the sum is at most $|h|\,r^{n-2}\sum_{j<n}j = |h|\frac{n(n-1)}{2}r^{n-2}$. Multiply by $|a_n|$ and add: the difference between $\frac{f(z_0 + h) - f(z_0)}{h}$ and $\sum na_nz_0^{n-1}$ is at most $|h|\sum_{n \ge 2}|a_n|\frac{n(n-1)}2r^{n-2}$, which is $|h|$ times a finite number because $r$ is inside the radius of $\sum n(n-1)a_nz^{n-2}$. So it tends to $0$.

Item 3: apply item 2 repeatedly; the $k$th derivative of $\sum a_nz^n$ is $\sum_{n \ge k}n(n-1)\cdots(n-k+1)a_nz^{n-k}$, which equals $k!\,a_k$ at $z = 0$. Item 4: both sides are power series with radius at least $r$, so the $k$th derivatives at $0$ agree, and by item 3 $a_k = b_k$. $\square$

*Proof of Theorem P5.7.59.* Each item is derived from the termwise calculus of the last theorem, except the binomial series, which is identified by a differential equation. Item 1: the series of $\exp$ has $R = \infty$ by the ratio test, and termwise differentiation gives $\sum nz^{n-1}/n! = \sum z^{n-1}/(n-1)! = \exp z$. The series for $\cos$ and $\sin$ are the even and the odd parts of the series of $e^{iz}$, divided by the factors $i^n$, so $e^{iz} = \cos z + i\sin z$ for all complex $z$, as in item 2 of Theorem P5.7.10; with $-z$ in place of $z$ this gives $e^{-iz} = \cos z - i\sin z$, which proves the formulas for $\cos$ and $\sin$ in terms of $\exp$, and multiplying the two gives $\cos^2z + \sin^2z = e^{iz}e^{-iz} = 1$. Termwise differentiation gives the derivatives, and $\cos(iy) = \sum y^{2n}/(2n)! = \cosh y$.

Item 2: let $z \in \mathbb C^-$, put $w = \operatorname{Log}z$, and let $h \to 0$ with $z + h \in \mathbb C^-$ and $w' = \operatorname{Log}(z + h)$. By continuity of $\operatorname{Log}$, $w' \to w$, and $w' \ne w$ because $e^{w'} = z + h \ne z$. So $\frac{\operatorname{Log}(z + h) - \operatorname{Log}z}{h} = \frac{w' - w}{e^{w'} - e^w} \to \frac1{e^w} = \frac1z$. For the power, the chain rule gives $(e^{\alpha\operatorname{Log}z})' = e^{\alpha\operatorname{Log}z}\cdot\alpha/z = \alpha z^{\alpha - 1}$, because $z^{\alpha-1} = e^{(\alpha - 1)\operatorname{Log}z} = z^\alpha/z$.

Item 3: for $|z| < 1$ the number $1 + z$ has positive real part, so it lies in $\mathbb C^-$ and $\operatorname{Log}(1 + z)$ is holomorphic on the disc with derivative $1/(1 + z)$. The series $s(z) = \sum_{n\ge1}(-1)^{n-1}z^n/n$ has $R = 1$ and, by item 2 of Theorem P5.7.53, $s'(z) = \sum_{n \ge 1}(-z)^{n-1} = 1/(1 + z)$. So $\operatorname{Log}(1 + z) - s(z)$ has derivative $0$ on the disc, which is a domain, and by Theorem P5.7.40 it is constant; it is $0$ at $z = 0$.

Item 4: let $f(z) = \sum\binom\alpha nz^n$. If $\alpha$ is a natural number the series is finite and the claim is the binomial theorem, so let $\alpha \notin \mathbb N$; then $\bigl|\binom\alpha{n+1}/\binom\alpha n\bigr| = |\alpha - n|/(n+1) \to 1$ and $R = 1$ by item 3 of Theorem P5.7.46. Since $(n+1)\binom\alpha{n+1} = (\alpha - n)\binom\alpha n$, the coefficient of $z^n$ in $(1 + z)f'(z)$ is $(n+1)\binom\alpha{n+1} + n\binom\alpha n = \alpha\binom\alpha n$, so $(1 + z)f' = \alpha f$. Put $g(z) = f(z)(1 + z)^{-\alpha}$, with $(1 + z)^{-\alpha} = e^{-\alpha\operatorname{Log}(1+z)}$. By item 2, $g' = f'(1 + z)^{-\alpha} - \alpha f(1 + z)^{-\alpha-1} = (1 + z)^{-\alpha-1}\bigl[(1 + z)f' - \alpha f\bigr] = 0$. So $g$ is constant on the disc and $g(0) = f(0) = 1$, that is $f(z) = (1 + z)^\alpha$. $\square$

### Examples

**Example P5.7.62 (the generating function and its function agree).** The formal series of $F(z) = \frac{z}{1 - z - z^2}$ in P3 has the coefficients $F_n$. As a function, $F$ is holomorphic on the disc $|z| < 1/\varphi = 0.618$, where the series converges by the Fibonacci example above, and by item 1 of Theorem P5.7.53, $(1 - z - z^2)\sum F_nz^n = \sum(F_n - F_{n-1} - F_{n-2})z^n = z$ there. So the identity of formal series holds at each point of the disc. At $z = 0.5$ the sum of the terms $n < 80$ is $1.99999990$, and the series sums to $2$: the missing amount, about $10^{-7}$, is the tail $\sum_{n \ge 80}F_n2^{-n}$, of the order $(\varphi/2)^{80} = 4\cdot10^{-8}$, as the radius predicts.

**Example P5.7.63 (the logarithm series and the radius).** The series $\sum(-1)^{n-1}z^n/n$ of $\operatorname{Log}(1 + z)$ has $R = 1$, and the function $\operatorname{Log}(1 + z)$ is holomorphic on $\mathbb C^- - 1$, the plane cut along $(-\infty, -1]$. That region contains the whole disc $|z| < 1$, and the cut touches the edge of the disc at the single point $-1$. At $z = \frac12$ the sum is $\ln\frac32 = 0.405465$ and $200$ terms give the same number to $30$ digits. The radius is the distance from $0$ to the nearest point where the function stops being holomorphic, here $-1$. This is the pattern that Chapter 8 proves in general.

### Exercises

Exercises 1 to 4 apply the Cauchy-Riemann equations and the zero-derivative theorem. Exercises 5 to 8 are about radii of convergence, and 8 shows what happens at the boundary when the coefficients are positive. Exercises 9 and 10 test the algebra of series, 10 by building the reciprocal; 11 to 13 use the elementary series, and 12 gives a radius from a differential equation.

1. [10] Using the Cauchy-Riemann equations, show that $f(z) = z^3$ has $f' = 3z^2$, and decide at which points $f(z) = x^2 + iy^2$ is differentiable.
2. [M20] Show that $f(z) = z\operatorname{Re}z$ is differentiable at $0$ only, and find its derivative there.
3. [M22] Let $f = u + iv$ be holomorphic on a domain and $|f|$ constant. Prove that $f$ is constant. Hint: differentiate $u^2 + v^2$ and use the Cauchy-Riemann equations.
4. [M25] Show that if $f$ is holomorphic on a domain, then $\overline{f(\bar z)}$ is holomorphic on the mirror image of the domain, and that its series about a real centre has the conjugate coefficients.
5. [M15] Find the radius of convergence of $\sum n^kz^n$ ($k$ fixed), of $\sum z^n/2^n$, of $\sum 2^nz^{2n}$ and of $\sum \binom{2n}n z^n$.
6. [M20] Find the radius of $\sum_{n \ge 1}\frac{z^n}{\sqrt n\,3^n}$, and decide the convergence at the points $z = 3$ and $z = -3$.
7. [M24] Let $\sum a_nz^n$ have radius $R$. Prove that $\sum a_nz^{2n}$ has radius $\sqrt R$ and that $\sum a_n^2z^n$ has radius $R^2$.
8. [M25] Let $a_n \ge 0$ and let $\sum a_nz^n$ have radius $R$ with $0 < R < \infty$. Prove that $f(r) = \sum a_nr^n$ increases as $r$ increases through $[0, R)$, and that $f(r) \to \sum a_nR^n$ as $r \to R^-$, the limit being $\infty$ when the series diverges at $R$.
9. [M20] Use the Cauchy product to show $e^ze^w = e^{z+w}$ again from the series, then show that the series of $\sin z\cos z$ is that of $\frac12\sin 2z$, up to $z^5$.
10. [M23] Prove that the sum $f$ of a power series with a nonzero constant term has a reciprocal that is a power series on some disc: if $f(0) = 1$ and $|a_n| \le \rho^{-n}$ for $n \ge 1$, then the formal inverse $\sum b_nz^n$ of $f$ has $|b_n| \le (2/\rho)^n$, so it has a positive radius, and its sum is $1/f(z)$ for $|z| < \rho/2$. Hint: prove the bound on $|b_n|$ by induction.
11. [M16] Find the power series of $\operatorname{Log}\frac{1}{1 - z}$ about $0$ and its radius, and use it to evaluate $\sum_{n \ge 1}\frac{1}{n2^n}$.
12. [M28] A function $y(z)$ with $y(0) = 1$ and a power series of positive radius satisfies $y' = y^2 + 1$ in a neighbourhood of $0$. Find its coefficients up to $z^5$ by the uniqueness theorem, and show that $y(x) = \tan(x + \pi/4)$ for every real $x$ inside the disc of convergence. Conclude that the radius of the series is at most $\pi/4$. Hint: differentiate $\arctan y(x)$.
13. [M30] Prove that the binomial series of $(1 + z)^{\alpha}$ with real $\alpha > 0$ converges absolutely at $z = 1$ and $z = -1$, and that for $\alpha = \frac12$ the sum is $\sqrt2$ at $z = 1$. Hint: for $n > \alpha$ the quantity $n|a_n| - (n+1)|a_{n+1}|$ is a multiple of $|a_n|$.

### Lean

Mathlib has the complex derivative, the radius of convergence with the formula by the $n$th roots, termwise differentiation of power series, the derivatives of the exponential and of the principal logarithm on the slit plane, and the series of $-\operatorname{Log}(1 - z)$. The project proves eq. 1.2.11.1(11) as a big-$O$ statement as $z \to 0$, not with the explicit constant $2M/|z_0|^m$ of the proof above, which is the version the asymptotic chapters need. The Cauchy-Riemann equations and the general binomial series have no Lean statement.

### Notes and history

Cauchy and Riemann are named for the equations, which d'Alembert had met in 1752 in work on fluid flow and Euler used in 1777 to compute integrals; Riemann put them at the base of a theory in his thesis of 1851. The radius of convergence formula by $n$th roots was found by Cauchy in 1821 and published again by Hadamard in 1888. The binomial series for non-integer exponents is due to Newton, who found it about 1665.
