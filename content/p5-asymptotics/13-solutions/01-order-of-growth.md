---
title: Solutions to Chapter 1
sources: [Knu97, GKP94, dBr81, GrKn90]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 1: Orders of growth and the $O$-notation

### Section 1.1: The notation and its rules

**Exercise 1.1-1.** Both witnesses come from comparing $10n$ with $n^2$. For $n \ge 10$, $10 n \le n^2$ gives $n^2 + 10 n \le 2 n^2$: the witness is $(2, 10)$. For $n \ge 1$ the sum is at least $n^2$, so $n^2 + 10n = \Omega(n^2)$ with $(L, n_0) = (1, 1)$. With $M = 2$ no smaller $n_0$ works: at $n = 9$ the value $171$ is above $2 \cdot 81 = 162$.

**Exercise 1.1-2.** The logarithm is smaller than any power. Since $\ln y \le y - 1 < y$ for $y > 0$, $\ln n < n$, so $n \ln n \le n^2$ and the witness is $(1, 1)$. The second claim is proved by contradiction, with $\ln n = 2 \ln \sqrt{n} < 2\sqrt{n}$. Suppose that $n^2 \le M\,n \ln n$ for all $n \ge n_0$. Then $n \le M \ln n < 2M \sqrt{n}$, so $\sqrt{n} < 2M$. This fails for $n \ge 4M^2$.

**Exercise 1.1-3.** Multiply the bounds. Let $|f| \le M_1 |g|$ for $n \ge n_1$ and $|g| \le M_2 |h|$ for $n \ge n_2$. For $n \ge \max(n_1, n_2)$, $|f| \le M_1 M_2 |h|$. If $f = o(g)$ and $\varepsilon > 0$, then $|f| \le (\varepsilon / M_2)|g|$ from some point on, and so $|f| \le \varepsilon |h|$ from the larger of the two points on, which is $f = o(h)$.

**Exercise 1.1-4.** Split the tolerance $\varepsilon$ among the terms or factors, so that the pieces add up to $\varepsilon$ again. Let $x, y = o(f)$ and $\varepsilon > 0$. From some point on, $|x| \le \frac{\varepsilon}{2} |f|$ and $|y| \le \frac{\varepsilon}{2}|f|$, so $|x + y| \le \varepsilon |f|$. For the product let $x = o(f)$ and $y = O(g)$ with the constant $M$. Given $\varepsilon$, use $\varepsilon / M$ for $x$: $|x y| \le (\varepsilon / M)|f| \cdot M |g| = \varepsilon |f g|$.

**Exercise 1.1-5.** An equation with $O$ is read from left to right only, so each step must be checked in that direction. The first step is correct: a function with $|x| \le M n$ for large $n$ satisfies $|x| \le M n^2$ for $n \ge 1$, so $O(n) = O(n^2)$ and $n^2 + O(n) = n^2 + O(n^2)$. The second step, $O(n^2) = O(n)$, is false, since it would say that $n^2 = O(n)$.

**Exercise 1.1-6.** The triangle inequality gives all three claims, once $\varepsilon \le \frac12$ keeps $|g| \le 2|f|$. For symmetry, let $f \sim g$ and $0 < \varepsilon \le \frac12$. For large $n$, $|f - g| \le \varepsilon |g|$. Then $|g| \le |f| + |f - g| \le |f| + \varepsilon |g|$, so $|g| \le |f|/(1 - \varepsilon) \le 2|f|$. So $|g - f| \le \varepsilon |g| \le 2 \varepsilon |f|$, which is $g - f = o(f)$. For transitivity, let $f \sim g$ and $g \sim h$ with $\varepsilon \le \frac12$. Then $|g| \le |h| + \varepsilon |h| \le 2|h|$ and $|f - h| \le |f - g| + |g - h| \le \varepsilon |g| + \varepsilon |h| \le 3 \varepsilon |h|$. For the last claim, let $f \sim g$ and $|f| \le M |h|$. The symmetry step gave $|g| \le 2|f|$ for large $n$, so $|g| \le 2M|h|$.

**Exercise 1.1-7.** The $O$-term is just the two lower terms of the exact sum, $\sum_{k=1}^n k^3 = \frac14 n^4 + \frac12 n^3 + \frac14 n^2$. For $n \ge 1$ the last two terms are at most $\frac12 n^3 + \frac14 n^3 = \frac34 n^3$. The witness is $(\frac34, 1)$. At $n = 10$ the sum is $3025$, the main term is $2500$, and the difference $525$ is at most $\frac34 \cdot 1000 = 750$.

**Exercise 1.1-8.** Only the constant $C$ of the theorem has to be found. Here $\sum_{k \ge 0} a_k z^k = \ln(1 + z)/z$ and $|a_k z_0^k| = 1/(k + 1) \le 1$ at $z_0 = 1$, so $C = 1$. The theorem gives, for $|z| \le \frac12$ and $m = 3$, $|g(z) - (1 - z/2 + z^2/3 - z^3/4)| \le 2|z|^4$. The witness of the $O$ is $(2, \frac12)$. At $z = 0.3$ the function is $g(z) = \ln(1.3)/0.3 = 0.8745475$, the partial sum is $1 - 0.15 + 0.03 - 0.00675 = 0.87325$, and the difference is $0.0012975$, well inside the bound $2 \cdot 0.3^4 = 0.0162$.

**Exercise 1.1-9.** The exponential magnifies a difference that the exponent hides. The ratio $e^{n^2 + n} / e^{n^2} = e^n$ is not bounded, so $e^{n^2 + n} \ne O(e^{n^2})$. But $(n^2 + n) - n^2 = n = o(n^2)$, so $n^2 + n \sim n^2$.

### Section 1.2: Comparing functions

**Exercise 1.2-1.** Small cases locate the start, and induction does the rest. The inequality $n^3 \le 2^n$ holds for $n = 1$, fails for $2 \le n \le 9$ (at $n = 9$ the sides are $729$ and $512$), and holds for $n = 10$ ($1000 \le 1024$). If $n \ge 10$ and $n^3 \le 2^n$, then $(n + 1)^3 = n^3 (1 + 1/n)^3 \le 1.331\, n^3 \le 2 \cdot 2^n$. So the least $n_0$ is $10$; the value $1$ does not qualify, because the inequality fails at $n = 2$.

**Exercise 1.2-2.** Spend half the gap between the exponents on the logarithm. Let $\delta = (c - a)/2 > 0$. By the lemma on the logarithm, $(\ln n)^b = o(n^{\delta})$. Then $n^a (\ln n)^b = o(n^{a + \delta})$, and $n^{a + \delta} / n^c = n^{-\delta} \to 0$. So $n^a (\ln n)^b = o(n^c)$ by the transitivity of $o$.

**Exercise 1.2-3.** The relation $\sim$ survives taking logarithms but not removing them. The bounds $n \ln n - n + 1 \le \ln n! \le n \ln n$ give $1 - 1/\ln n + 1/(n \ln n) \le \ln n!/(n \ln n) \le 1$, and the left side tends to $1$. So $\ln n! \sim n \ln n$. But $n!/n^n \le 1/n \to 0$, so $n! \not\sim n^n$: the difference $\ln n^n - \ln n! \ge \ln n$ is small next to $n \ln n$ but unbounded, as in Exercise 1.1-9.

**Exercise 1.2-4.** The four bounds do the work, and it remains to compare $(n+1)^{3/2}$ with $n^{3/2}$. With $a = \frac12$ they give $\frac23 n^{3/2} \le \sum_{k=1}^{n} \sqrt{k} \le \frac23 ((n+1)^{3/2} - 1)$. For $n \ge 1$, $(n + 1)^{3/2} \le (2n)^{3/2} = 2^{3/2} n^{3/2}$. So $L = \frac23$, $M = \frac23 \cdot 2^{3/2} = 1.8856$ and $n_0 = 1$ work. At $n = 1$ the sum is $1$, between $0.667$ and $1.886$; at $n = 10$ it is $22.468$, between $21.082$ and $59.63$; at $n = 100$ it is $671.463$, between $666.667$ and $1885.6$ (the sharper bound of the theorem is $676.025$).

**Exercise 1.2-5.** Squeeze the coefficient. From $\frac{4^n}{2n+1} \le \binom{2n}{n} \le 4^n$ this gives $n \ln 4 - \ln(2n + 1) \le \ln\binom{2n}{n} \le n \ln 4$. So $|\ln \binom{2n}{n} - n \ln 4| \le \ln(2n+1)$. For $n \ge 3$, $2n + 1 \le n^2$ (at $n = 3$: $7 \le 9$, and the right side grows faster), so $\ln(2n+1) \le 2 \ln n$. The witness is $(2, 3)$ for the function $\ln n$. At $n = 3$: $\ln \binom63 = 2.9957$, $3 \ln 4 = 4.1589$, the difference $1.1632 \le 2 \ln 3 = 2.1972$.

**Exercise 1.2-6.** Bound the sum above by its largest term and below by an integral. Each term satisfies $k \ln k \le n \ln n$ for $k \le n$, so $\sum \le n^2 \ln n$, the witness $M = 1$. The function $x \ln x$ increases for $x \ge 1$, so $k \ln k \ge \int_{k-1}^{k} x \ln x\,dx$ for $k \ge 2$ and $\sum_{k=1}^{n} k \ln k \ge \int_1^n x \ln x\,dx = \frac{n^2}{2} \ln n - \frac{n^2}{4} + \frac14$. For $n \ge 3$, $\ln n \ge 1$, and so $\frac{n^2}{2}\ln n - \frac{n^2}{4} \ge \frac{n^2}{4} \ln n$. The witness is $L = \frac14$, $M = 1$, $n_0 = 3$. At $n = 10$: the sum is $102.08$, the bounds are $\frac14 \cdot 100 \ln 10 = 57.6$ and $230.3$.

**Exercise 1.2-7.** The sign of $a - b$ decides. If $a \le b$ then $n^a \le n^b$ for $n \ge 1$, so $n^a = O(n^b)$ with $(1, 1)$. If $a > b$, then $n^a/n^b = n^{a - b} \to \infty$, so no $M$ bounds it. For $\Theta$: $n^a = \Theta(n^b)$ means $n^a = O(n^b)$ and $n^b = O(n^a)$, that is $a \le b$ and $b \le a$.

**Exercise 1.2-8.** The sum is at least its first term, $1$. For the upper bound, each new term $1/(n+1)^2$ is below the telescoping difference $1/n - 1/(n+1)$, so induction works: the claim $\sum_{k \le n} 1/k^2 \le 2 - 1/n$ is an equality at $n = 1$, and if it holds for $n$, then $\sum_{k \le n+1} 1/k^2 \le 2 - 1/n + 1/(n+1)^2 \le 2 - 1/n + 1/(n(n+1)) = 2 - 1/(n + 1)$. So $\Theta(1)$ holds with $(L, M, n_0) = (1, 2, 1)$. At $n = 10$ the sum is $1.54977$ and the bound is $1.9$.

**Exercise 1.2-9.** Claim 5 of the proposition on $\sim$, the one about logarithms, applies twice. It gives $\ln f \sim \ln g$ with both sides tending to infinity, and then, applied to $\ln f$ and $\ln g$, it gives $\ln \ln f \sim \ln \ln g$. For $f = n^2 + n$ and $g = n^2$ at $n = 100$: $\ln\ln 10100 = 2.221407$ and $\ln \ln 10000 = 2.220327$, with ratio $1.00049$; the ratio is near $1$ though $f - g = 100$.

**Exercise 1.2-10.** Everything reduces to the quotient $e^f / e^g = e^{f - g}$, which tends to $1$ if and only if $f - g \to 0$, by the continuity of $\exp$ at $0$ and of $\ln$ at $1$. The hypothesis $f \sim g$ is not needed. The pair $f = n^2 + n$, $g = n^2$ of Exercise 1.1-9 has $f - g = n \not\to 0$, which is why $e^f \not\sim e^g$ there.

### Section 1.3: Working with the $O$-notation

**Exercise 1.3-1.** Factor out $x$ and bound the rest of the series by its value at $x = 1$. For $0 < |x| \le 1$ write $e^x - 1 = x \sum_{k \ge 1} x^{k-1}/k!$, and $|\sum_{k \ge 1} x^{k-1}/k!| \le \sum_{k \ge 1} 1/k! = e - 1$. So $|e^x - 1| \le (e - 1)|x|$. For $x = 1/n$ this gives $|e^{1/n} - 1| \le 1.7183/n$ for $n \ge 1$, and the witness is $(1.7183, 1)$. At $n = 1$ the bound is an equality.

**Exercise 1.3-2.** The division stops after three terms with an exact remainder. The identity $\frac{1}{n+3} = \frac1n - \frac{3}{n^2} + \frac{9}{n^3} - \frac{27}{n^3 (n + 3)}$ holds, since $\frac{1}{n+3} - \frac{1}{n} + \frac{3}{n^2} - \frac{9}{n^3}$ has the common denominator $n^3(n+3)$ and the numerator $n^3 - n^2(n + 3) + 3n(n+3) - 9(n + 3) = -27$. So the error is $27/(n^3(n+3)) \le 27/n^4$, and the witness is $(27, 1)$. In exact fractions the error is $27/(n^3(n+3))$ for each $n = 1, \dots, 5000$, as the identity says.

**Exercise 1.3-3.** Factor out $n$ and expand the square root in powers of $x = 1/n$. The series $\sqrt{1 + x} = 1 + \frac12 x - \frac18 x^2 + \frac1{16} x^3 - \frac{5}{128} x^4 + \cdots$ has the coefficients $\binom{1/2}{k}$. For $x \le \frac12$ the terms with $k \ge 4$ are at most $\frac{5}{128} x^4 / (1 - x) \le \frac{5}{64} x^4$ in size. Multiply by $n = 1/x$: $\sqrt{n^2 + n} = n + \frac12 - \frac{1}{8n} + \frac{1}{16 n^2} + O(n^{-3})$, with the witness $(\frac5{64}, 2)$. At $n = 10$: $\sqrt{110} = 10.48808848$ and the sum of four terms is $10 + 0.5 - 0.0125 + 0.000625 = 10.488125$, with error $3.6 \cdot 10^{-5}$, below $\frac{5}{64} \cdot 10^{-3} = 7.8 \cdot 10^{-5}$. At $n = 100$ the error is about $4 \cdot 10^{-8}$, close to the first omitted term $\frac{5}{128} n^{-3} = 3.9 \cdot 10^{-8}$.

**Exercise 1.3-4.** Each use of the rule $O(n-1) + n = O(n)$ enlarges the constant. Let $M$ be the constant for $n - 1$, so $|\sum_{k<n} k| \le M (n - 1)$. Then $|\sum_{k \le n} k| \le M(n-1) + n = (M + 1) n - M$, and the constant has grown from $M$ to $M + 1$. After $n$ steps the constant is of order $n$. In fact $\sum_{k=1}^n k = n(n+1)/2 \ne O(n)$.

**Exercise 1.3-5.** Expand the logarithm, then exponentiate the small quantity. Write $n \ln(1 - 1/n) = -1 - \frac{1}{2n} - \frac{1}{3n^2} + O(n^{-3})$. Then $(1 - 1/n)^n = e^{-1} \exp(u)$ with $u = -\frac1{2n} - \frac{1}{3n^2} + O(n^{-3})$, and $e^u = 1 + u + u^2/2 + O(u^3) = 1 - \frac{1}{2n} - \frac{1}{3n^2} + \frac{1}{8 n^2} + O(n^{-3})$. The coefficient of $n^{-2}$ is $-\frac13 + \frac18 = -\frac{5}{24}$. So $(1 - 1/n)^n = e^{-1}\bigl(1 - \frac{1}{2n} - \frac{5}{24 n^2} + O(n^{-3})\bigr)$. The quantity $\bigl((1 - 1/n)^n e - 1 + \frac{1}{2n}\bigr) n^2$ is $-0.2194$, $-0.2094$ and $-0.2084$ for $n = 10, 100, 1000$, approaching $-\frac{5}{24} = -0.20833$.

**Exercise 1.3-6.** The bound must be uniform for $|x| \le X$. Let $n \ge n_0(X) = \max(2, 2X, X^2, X^3)$ and $|x| \le X$. Write $n \ln(1 + x/n) = x - \frac{x^2}{2n} + r$ with $|r| \le \sum_{k \ge 3} |x|^k/(k n^{k-1}) \le \frac{X^3}{3 n^2} \cdot \frac{1}{1 - X/n} \le \frac{2 X^3}{3 n^2}$. Put $u = -\frac{x^2}{2n} + r$. Then $|u| \le \frac{X^2}{2n} + \frac{2X^3}{3n^2} \le \frac12 + \frac13 < 1$ by the choice of $n_0$, and $|u| \le (\frac{X^2}{2} + \frac{X^3}{3})/n$. By the lemma, $e^u = 1 + u + \theta u^2$ with $|\theta| \le 1$. So $(1 + x/n)^n = e^x e^u = e^x \bigl(1 - \frac{x^2}{2n} + R\bigr)$ with $|R| \le |r| + u^2 \le \bigl(\frac{2X^3}{3} + (\frac{X^2}{2} + \frac{X^3}{3})^2\bigr)/n^2$. The witness depends on $X$ and grows like $X^6$ in the constant and $X^3$ in $n_0$. For $X = 2$ the constant is $27.1$ and $n_0 = 8$; on the grid $x = -2, -1.9, \dots, 2$ and $8 \le n < 500$ the largest value of $|R|\,n^2$ is $4.65$.

**Exercise 1.3-7.** The power is the exponential of a small number. Write $n^{1/n} = e^{t}$ with $t = \ln n / n$. For $n \ge 3$, $t \le \frac{\ln 3}{3} < 1$, so $|e^t - 1 - t| \le t^2$ and $n^{1/n} = 1 + \frac{\ln n}{n} + O\bigl(\frac{(\ln n)^2}{n^2}\bigr)$ with the witness $(1, 3)$. At $n = 1000$: $n^{1/n} = 1.006931669$, $1 + \ln n / n = 1.006907755$, and the difference times $n^2/(\ln n)^2$ is $0.5012$, which tends to $\frac12$ (the next term of $e^t$ is $t^2/2$).

**Exercise 1.3-8.** As in Exercise 1.1-9, only the difference of the exponents matters. The ratio $e^{n + \sqrt{n}}/e^n = e^{\sqrt{n}}$ is unbounded, so $e^{n + \sqrt{n}} \ne O(e^n)$. And $n + \sqrt{n} \sim n$ since $\sqrt{n} = o(n)$. If $x = O(1)$ with $|x| \le M$ then $e^{-M} e^n \le e^{n + x} \le e^{M} e^n$, which is $\Theta(e^n)$ with $(L, M') = (e^{-M}, e^{M})$.

**Exercise 1.3-9.** Split off the alternating part, which is explicit by parity. $S(n) = \sum k^2 + \sum (-1)^k k = \frac13 n^3 + \frac12 n^2 + \frac16 n + A(n)$ with $A(n) = \sum_{k=1}^n (-1)^k k$. For even $n$, $A(n) = n/2$, for odd $n$, $A(n) = -(n+1)/2$. Hence $|A(n)| \le n$ for $n \ge 1$, $|\frac16 n + A(n)| \le \frac76 n$, and $S(n) = \frac13 n^3 + \frac12 n^2 + O(n)$ with the witness $(\frac76, 1)$. The remainder $r(n) = S(n) - \frac13 n^3 - \frac12 n^2$ is $\frac{2n}{3}$ for even $n$ and $-\frac{n}{3} - \frac12$ for odd $n$. So $r(n)/n$ has the limit points $\frac23$ and $-\frac13$, and $r(n) \ne o(n)$. For example $r(100) = 200/3 = 66.67$ and $r(101) = -205/6 = -34.17$.

**Exercise 1.3-10.** Both parts telescope. Since $\frac{1}{k(k+1)} = \frac1k - \frac1{k+1}$, the sum telescopes: $a_n = 1 - \frac{1}{n+1}$, and $|a_n - 1| = \frac{1}{n+1} \le \frac1n$. Next, $\sum_{k \ge 1} 1/k^2 = \pi^2/6$, so $\sum_{k \le n} 1/k^2 = \pi^2/6 - \sum_{k > n} 1/k^2$. Since $\frac{1}{k^2} \le \frac{1}{k(k-1)} = \frac{1}{k-1} - \frac1k$, the tail is at most $\sum_{k > n}\bigl(\frac1{k-1} - \frac1k\bigr) = \frac1n$. So $\sum_{k \le n} 1/k^2 = \pi^2/6 + O(1/n)$ with the witness $(1, 1)$. At $n = 10$: $\pi^2/6 = 1.644934$, the sum is $1.549768$, and the difference $0.095166 \le 0.1$.
