---
title: Operations on asymptotic expansions
follows: "1.2.11.1"
sources: [Knu97, GKP94, dBr81, GrKn90]
reads_with: [GKP94:9.3, GKP94:9.4, dBr81:2, dBr81:3, GrKn90:2.1]
requires: [P2, P3, P5.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Operations on asymptotic expansions

### Statement

Expansions are useful only if they can be combined: the expansion of $1/E(x)$ should follow from that of $E(x)$ without going back to an integral.

The scale is $x^{-k}$ as $x \to \infty$. A *power expansion* is a statement $f(x) \sim \sum_{k \ge 0} a_k x^{-k}$, and the formal series $A(z) = \sum a_k z^k$, with $z = 1/x$, stands for it. Sums, products and compositions of expansions are then those of the series $A(z)$ in P3, and integration term by term is allowed. Differentiation needs a hypothesis, and the last two theorems show why.

Do the rules of power series carry over to expansions that need not converge? For sums and products they do, because the error of each factor is a known power of $1/x$.

**Theorem P5.2.25 (sum and product).** Let $f \sim \sum a_k x^{-k}$ and $g \sim \sum b_k x^{-k}$, and let $\lambda$ be a real number. Then $f + g \sim \sum (a_k + b_k) x^{-k}$, $\lambda f \sim \sum \lambda a_k x^{-k}$ and $f g \sim \sum c_k x^{-k}$ with $c_k = \sum_{j=0}^{k} a_j b_{k-j}$.

Lean: no statement. Mathlib has `Asymptotics.IsBigO.add` and `Asymptotics.IsBigO.mul` for the one-term rules that the proof uses.

**Example P5.2.26.** Let $f(x) = 1/(x - 1) \sim \sum_{k \ge 1} x^{-k}$ and $g(x) = \sqrt{x^2+1} - x \sim \frac{1}{2x} - \frac{1}{8x^3} + \cdots$. The product has the coefficients of $x^{-2}$, $x^{-3}$, $x^{-4}$: $\frac12$, $\frac12$ and $\frac12 - \frac18 = \frac38$. At $x = 20$ the exact value of $f g$ is $0.00131497$, and the three-term sum is $\frac{1}{2 \cdot 400} + \frac{1}{2 \cdot 8000} + \frac{3}{8 \cdot 160000} = 0.00125 + 0.0000625 + 0.00000234 = 0.00131484$, a relative error of about $10^{-4}$.

**Example P5.2.27.** For $f(x) = 1 + 1/x$ and $g(x) = 1 - 1/x$ the product is $1 - 1/x^2$ exactly. The expansion theorem gives $c_0 = 1$, $c_1 = 1 - 1 = 0$, $c_2 = -1$ and $c_k = 0$ for $k \ge 3$.

Quotients, exponentials and logarithms are compositions with a convergent power series, so one theorem covers them all. It asks that $h$ be analytic at $a_0$, since $f(x) \to a_0$ and $h$ is evaluated only near that point.

**Theorem P5.2.28 (composition with an analytic function).** Let $f \sim \sum a_k x^{-k}$ and let $h(y) = \sum_{j \ge 0} h_j (y - a_0)^j$ converge for $|y - a_0| < \rho$ with $\rho > 0$. Then $h(f(x)) \sim \sum c_k x^{-k}$, where $\sum c_k z^k$ is the formal series $h_0 + h_1 (a_1 z + a_2 z^2 + \cdots) + h_2 (a_1 z + a_2 z^2 + \cdots)^2 + \cdots$.

Lean: no statement.

**Corollary P5.2.29 (quotient, exponential, logarithm).** Let $f \sim \sum a_k x^{-k}$. If $a_0 \ne 0$ then $1/f$ has a power expansion, with $h(y) = 1/y$. The function $e^{f}$ has one for every $a_0$, and $\ln f$ has one if $a_0 > 0$.

The hypothesis $a_0 \ne 0$ is needed: $f(x) = 1/x$ has $a_0 = 0$, and $1/f = x$ begins with a positive power, so it has no expansion in the scale $x^{-k}$.

**Example P5.2.30.** Let $E(x) = e^x \int_x^\infty e^{-t}\,dt/t \sim \frac1x - \frac1{x^2} + \frac{2}{x^3} - \frac{6}{x^4} + \cdots$ of Section 2.1. Then $x E(x) \sim 1 - z + 2z^2 - 6z^3 + \cdots$ with $z = 1/x$, and the quotient is $\frac{1}{x E(x)} \sim 1 + z - z^2 + 3z^3 - 13 z^4 + 71 z^5 - 461 z^6 + \cdots$. So $1/E(x) \sim x + 1 - \frac1x + \frac{3}{x^2} - \frac{13}{x^3} + \frac{71}{x^4} - \cdots$. At $x = 10$ the exact value is $1/E(10) = 10.9214022$, and the partial sums through the terms in $x^0$, $x^{-1}$, $x^{-2}$, $x^{-3}$ and $x^{-4}$ are $11$, $10.9$, $10.93$, $10.917$ and $10.9241$. The errors, function minus sum, are $-0.079$, $+0.021$, $-0.0086$, $+0.0044$ and $-0.0027$; they alternate and shrink.

**Example P5.2.31.** The exponential of $E$ has the expansion $e^{E(x)} \sim 1 + \frac1x - \frac{1}{2x^2} + \frac{7}{6x^3} - \frac{95}{24 x^4} + \frac{2081}{120 x^5} + \cdots$. At $x = 100$ the exact value is $e^{E(100)} = 1.0099511287$, and the sums up to $x^{-2}$, $x^{-3}$, $x^{-4}$ and $x^{-5}$ have the errors $1.1 \cdot 10^{-6}$, $-3.8 \cdot 10^{-8}$, $1.6 \cdot 10^{-9}$ and $-8.7 \cdot 10^{-11}$. The errors alternate and fall by a factor of $19$ to $30$ at each step.

**Theorem P5.2.32 (composition with a shift).** Let $f \sim \sum a_k x^{-k}$ and let $g(x) \sim x + b_0 + b_1/x + b_2/x^2 + \cdots$. Then $f(g(x)) \sim \sum c_k x^{-k}$, where $\sum c_k z^k$ is the series $\sum_k a_k \bigl(z/(1 + b_0 z + b_1 z^2 + \cdots)\bigr)^k$.

Lean: no statement.

**Example P5.2.33.** For $E(x + 1)$ the series of $g(x) = x + 1$ is $1/g = z/(1 + z)$. The expansion is $E(x+1) \sim \frac{z}{1+z} - \frac{z^2}{(1+z)^2} + \frac{2 z^3}{(1+z)^3} - \cdots = z - 2z^2 + 5z^3 - 16 z^4 + 65 z^5 - \cdots$. At $x = 100$ the exact value is $E(101) = 0.00980484619$ and the partial sums through $z$, $z^2$, $z^3$ and $z^4$ have the errors $-1.95 \cdot 10^{-4}$, $4.8 \cdot 10^{-6}$, $-1.5 \cdot 10^{-7}$ and $6.2 \cdot 10^{-9}$.

**Example P5.2.34 (a shift that is not $x + O(1)$).** For $g(x) = x + \ln x$ the function $1/g(x) = 1/x - \ln x/x^2 + (\ln x)^2/x^3 - \cdots$ has no expansion in the scale $x^{-k}$, since the term $\ln x/x^2$ is not a multiple of a power of $x$. The theorem needs the form $x + O(1)$ and the series of $g$ in powers of $1/x$.

Integration is the safe operation: it improves the error by one power of $x$, since the integral of $x^{-m-1}$ over $[x, \infty)$ is $x^{-m}/m$.

**Theorem P5.2.35 (termwise integration).** Let $f$ be continuous for $x \ge x_0$ with $f(x) \sim \sum_{k \ge 2} a_k x^{-k}$. Then $F(x) = \int_x^\infty f(t)\,dt$ exists and $F(x) \sim \sum_{k \ge 2} \frac{a_k}{k - 1} x^{1-k}$. If $f(x) \sim \sum_{k \ge 1} a_k x^{-k}$ has the term $a_1/x$, then $\int_{x_0}^x f(t)\,dt = a_1 \ln x + C + G(x)$ for large $x_0$, where $C = \int_{x_0}^\infty (f(t) - a_1/t)\,dt - a_1 \ln x_0$ and $G(x) \sim -\sum_{k \ge 2} \frac{a_k}{k-1} x^{1-k}$.

Lean: no statement. Mathlib has the fundamental theorem of calculus for improper integrals in `MeasureTheory.integral_Ioi_of_hasDerivAt_of_tendsto`, but the project has no statement for the expansions.

**Example P5.2.36.** The function $1/(1 + t^2) \sim t^{-2} - t^{-4} + t^{-6} - \cdots$, so $\int_x^\infty dt/(1 + t^2) = \frac\pi2 - \arctan x \sim \frac1x - \frac{1}{3x^3} + \frac{1}{5x^5} - \cdots$. At $x = 10$ the exact value is $0.0996686525$ and the three-term sum is $0.0996686667$, and the next term is $-1/(7 \cdot 10^7) = -1.4 \cdot 10^{-8}$.

**Example P5.2.37.** The function $\frac{1}{t^2 + t} \sim t^{-2} - t^{-3} + t^{-4} - \cdots$ has the integral $\int_x^\infty \frac{dt}{t^2 + t} = \ln(1 + 1/x)$, with the expansion $\frac1x - \frac{1}{2x^2} + \frac{1}{3x^3} - \cdots$ of the theorem. For $f(t) = 1/(t+1)$ with $x_0 = 1$ the second part of the theorem gives $\int_1^x dt/(t+1) = \ln x - \ln 2 + \ln(1 + 1/x)$, and the constant is $C = \int_1^\infty (\frac1{t+1} - \frac1t)\,dt = -\ln 2$.

Differentiation fails for the reason seen in Example P5.2.9: an expansion cannot see a function smaller than every power of $1/x$, and such a function can oscillate so fast that its derivative is large.

**Example P5.2.38 (differentiation fails).** Let $f(x) = e^{-x} \sin(e^x)$. Then $|f(x)| \le e^{-x}$, so $f \sim 0$. The derivative is $f'(x) = \cos(e^x) - e^{-x}\sin(e^x)$. At $x_k = \ln(k\pi)$, $e^{x_k} = k\pi$ and $f'(x_k) = (-1)^k$. So $f'$ does not tend to a limit and has no power expansion, although $f$ has one.

**Theorem P5.2.39 (differentiation with a hypothesis).** Let $f \sim \sum a_k x^{-k}$, let $f'$ be continuous, and let $f'$ have a power expansion $f' \sim \sum b_k x^{-k}$. Then $b_0 = b_1 = 0$ and $b_{k+1} = -k\,a_k$ for $k \ge 1$. That is, the expansion of $f'$ is the derivative of the expansion of $f$, term by term.

Lean: no statement.

**Example P5.2.40.** For $f(x) = \ln(1 + 1/x) \sim \sum (-1)^{k+1} x^{-k}/k$, $f'(x) = -1/(x(x+1)) \sim -x^{-2} + x^{-3} - x^{-4} + \cdots$. The theorem says $b_2 = -a_1 = -1$, $b_3 = -2 a_2 = 1$ and $b_4 = -3 a_3 = -1$. All three agree.

**Example P5.2.41.** For $E$ the relation $E'(x) = E(x) - 1/x$ gives an expansion of $E'$ at once. The series of $E - 1/x$ is $\sum_{k \ge 1} (-1)^k k!\,x^{-k-1}$. The coefficient of $x^{-k}$ in $E$ is $a_k = (-1)^{k-1}(k-1)!$, and the theorem gives the coefficient of $x^{-k-1}$ in $E'$ as $b_{k+1} = -k a_k = (-1)^k k!$. This is the coefficient of $E - 1/x$ for $k \ge 1$, and $b_1 = 0$ agrees with the absence of the term $1/x$ in $E - 1/x$.

### Proof

For the product, cut each factor at order $m$, multiply the polynomials, and bound everything else by $O(x^{-m-1})$.

*Proof of the sum and the product.* Let $P_m(x) = \sum_{k \le m} a_k x^{-k}$ and $Q_m(x) = \sum_{k \le m} b_k x^{-k}$. By definition $f = P_m + O(x^{-m-1})$ and $g = Q_m + O(x^{-m-1})$. The functions $P_m$ and $Q_m$ are bounded for $x \ge 1$. So $fg = P_m Q_m + P_m\,O(x^{-m-1}) + Q_m\,O(x^{-m-1}) + O(x^{-2m-2}) = P_m Q_m + O(x^{-m-1})$. The product $P_m Q_m$ is a polynomial in $1/x$ of degree $2m$. Its terms of degree $k \le m$ have the coefficients $c_k$, and its terms of degree above $m$ are $O(x^{-m-1})$ for $x \ge 1$. So $fg - \sum_{k \le m} c_k x^{-k} = O(x^{-m-1})$ for each $m$. The sum and the scalar multiple are the same argument and simpler. $\square$

For $h(f)$, the idea is that the tail of the series of $h$ after $m$ terms is already of the order of the error, since $u = f - a_0$ is $O(1/x)$.

*Proof of the composition with an analytic function.* Put $u = f - a_0$. Then $u = O(1/x)$ and $u \sim \sum_{k \ge 1} a_k x^{-k}$. Choose $x_1$ so that $|u(x)| \le \rho/2$ for $x \ge x_1$. The series of $h$ converges absolutely for $|u| \le \rho/2$, so its tail satisfies $\bigl|\sum_{j > m} h_j u^j\bigr| \le |u|^{m+1} \sum_{j > m} |h_j| (\rho/2)^{j-m-1} = O(|u|^{m+1}) = O(x^{-m-1})$. So $h(f) = \sum_{j \le m} h_j u^j + O(x^{-m-1})$. By the product theorem each power $u^j$ has a power expansion, which starts at $x^{-j}$, namely the $j$-th power of the series $a_1 z + a_2 z^2 + \cdots$. Hence only $j \le m$ contribute to the coefficients of degree at most $m$, and the coefficients are those of the formal composition. $\square$

The shift reduces to the quotient and the product, because $f(g) = \sum a_k g^{-k}$ up to the error and $1/g$ is a quotient.

*Proof of the composition with a shift.* Let $g \sim x + b_0 + b_1/x + \cdots$. For large $x$, $g(x) \ge x/2$. Then $f(g) = \sum_{k \le m} a_k g^{-k} + O(g^{-m-1}) = \sum_{k \le m} a_k g^{-k} + O(x^{-m-1})$. The function $1/g = z/(1 + b_0 z + b_1 z^2 + \cdots)$ has a power expansion by the quotient corollary, and $g^{-k}$ has the $k$-th power of it by the product theorem. The coefficients follow. $\square$

*Proof of the termwise integration.* For $m \ge 2$ there is $C$ with $\bigl|f(t) - \sum_{k=2}^{m} a_k t^{-k}\bigr| \le C t^{-m-1}$ for $t \ge x_1$. The integrals $\int_x^\infty t^{-k}\,dt = x^{1-k}/(k-1)$ and $\int_x^\infty C t^{-m-1}\,dt = C x^{-m}/m$ converge. So $F$ exists and $F(x) = \sum_{k=2}^m \frac{a_k}{k-1} x^{1-k} + O(x^{-m})$. This is the definition with the highest power $x^{-(m-1)}$ and the error $O(x^{-m})$. For the second part, $f(t) - a_1/t$ has an expansion that starts at $t^{-2}$, so $\int_{x_0}^x (f - a_1/t)\,dt = \int_{x_0}^\infty (f - a_1/t)\,dt - \int_x^\infty (f - a_1/t)\,dt$. The first term is a constant, and the second has the expansion of the first part. Add $a_1 \ln(x/x_0)$. $\square$

For the derivative, the boundedness of $f$ forces $b_0 = b_1 = 0$; then $f'$ can be integrated from $x$ to infinity by the theorem on integration, and the result compared with $f$ by uniqueness.

*Proof of the differentiation with a hypothesis.* Suppose $b_0 \ne 0$. Then $f'(t)$ has the sign of $b_0$ and absolute value at least $|b_0|/2$ for large $t$, and $|f(x)| \to \infty$. This contradicts $f \sim a_0 + \cdots$, since $f$ is bounded. So $b_0 = 0$. Suppose $b_1 \ne 0$. Then $f'(t) = b_1/t + O(t^{-2})$ and $f(x) = b_1 \ln x + O(1)$ is unbounded, again a contradiction. So $b_1 = 0$ and $f' \sim \sum_{k \ge 2} b_k x^{-k}$. Since $f(x) \to a_0$, $f(x) = a_0 - \int_x^\infty f'(t)\,dt$. The theorem on integration gives $f(x) - a_0 \sim -\sum_{k \ge 2} \frac{b_k}{k-1} x^{1-k}$. The uniqueness theorem compares this with $\sum_{k \ge 1} a_k x^{-k}$: $a_{k-1} = -b_k/(k-1)$, that is $b_k = -(k-1) a_{k-1}$. $\square$

### Examples

**Example (the expansion of $\ln(x E(x))$).** The series of $x E(x)$ is $1 - z + 2z^2 - 6 z^3 + 24 z^4 - \cdots$, and the logarithm is $-z + \frac32 z^2 - \frac{13}{3} z^3 + \frac{71}{4} z^4 - \frac{461}{5} z^5 + \cdots$. The coefficients $1, 3, 13, 71, 461$ are those of $1/(xE)$, up to the sign and the factor $1/k$. At $x = 100$ the exact value is $\ln(100\,E(100)) = -0.00985416452$ and the partial sums leave the errors $1.46 \cdot 10^{-4}$, $-4.2 \cdot 10^{-6}$, $1.7 \cdot 10^{-7}$, $-8.7 \cdot 10^{-9}$ and $5.4 \cdot 10^{-10}$ after the terms $z$, $z^2$, $z^3$, $z^4$ and $z^5$. The coefficients come from a derivative: since $E' = E - 1/x$, $(\ln(xE))' = \frac1x + \frac{E'}{E} = 1 + \frac1x - \frac{1}{xE}$, so the series of $1/(xE)$ gives that of the derivative, and the theorem on integration turns it into the series of the logarithm.

**Example P5.2.42 (a root by expansion).** Let $y(x)$ solve $y^2 = x^2 + x$ for $y > 0$. Then $y = x\sqrt{1 + z}$ with $z = 1/x$, and $\sqrt{1+z} = 1 + \frac z2 - \frac{z^2}{8} + \frac{z^3}{16} - \cdots$ is an analytic function of $z$ at $z = 0$. So $y \sim x + \frac12 - \frac{1}{8x} + \frac{1}{16x^2} - \cdots$, the series of Chapter 1, Section 1.3. At $x = 10$ the value is $10.48808848$.

### Exercises

Exercises 1 to 4 apply the rules for quotients, composition and shifts to numbers, each with a numerical test. Exercises 5 and 6 concern differentiation: a counterexample, then the theorem for $f''$. Exercises 7 and 8 treat integration and the logarithm.

1. [M15] Find the first four terms of the expansion of $1/(1 + x^{-1} + 2x^{-2})$ and of $\sqrt{x^2 + 3x} - x$.
2. [M20] Find the expansion of $e^{E(x)}$ to the term $x^{-4}$ by the rule of the composition, and test it at $x = 50$.
3. [M22] Find the expansion of $E(x+2)$ to the term $x^{-4}$ by the rule of the shift, and test it at $x = 50$.
4. [M25] Find the expansion of $\ln(x E(x))$ to the term $x^{-5}$ and test it at $x = 100$.
5. [M20] Show that $f(x) = e^{-x}\sin(e^x)$ has the expansion $0$ and that $f'$ has no power expansion. Find a function $f$ with the expansion $0$ whose first derivative is unbounded.
6. [M22] Let $f \sim \sum a_k x^{-k}$, let $f'$ and $f''$ be continuous, and let $f'$ and $f''$ have power expansions. Show that the coefficient of $x^{-k-2}$ in the expansion of $f''$ is $k(k+1)a_k$. Check with $f = \ln(1 + 1/x)$.
7. [M25] Show that $\int_1^x \frac{dt}{t + 2} = \ln x + C + G(x)$ with a constant $C$ and a function $G$ that has a power expansion. Find $C$ and the terms of $G$ up to $x^{-3}$.
8. [M26] Let $f(x) \sim \sum a_k x^{-k}$ and let $f$ be positive with $a_0 > 0$. Show that $\ln f(x) \sim \ln a_0 + \sum_{k \ge 1} d_k x^{-k}$ and that $d_k$ is given by the recurrence $k a_0 d_k = k a_k - \sum_{j=1}^{k-1} j d_j a_{k-j}$.

### Lean

The proofs rest on the one-term rules for $O$ of TAOCP Section 1.2.11.1, which Lean has; no theorem about whole expansions is stated.

### Notes and history

Poincaré collected the operations on asymptotic series in 1886, proved the product and the quotient, and noted that a series cannot be differentiated in general. The condition on the derivative is that of dBr81 Section 2.2. Stieltjes studied the function $E$ and its continued fraction, and the expansion of $1/E(x)$ has the coefficients $1, 1, -1, 3, -13, 71, -461$.
