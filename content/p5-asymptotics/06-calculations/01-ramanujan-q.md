---
title: Ramanujan's function Q and its relatives
follows: "1.2.11.3"
sources: [Knu97, GKP94, dBr81, GrKn90]
reads_with: [GKP94:9.5, GKP94:9.6, GrKn90:3, dBr81:6]
requires: [P2, P3, P5.1, P5.2, P5.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Ramanujan's function Q and its relatives

### Statement

Draw numbers at random from $\{1, \dots, n\}$, with replacement, until some number appears for the second time. The first $k$ draws are all different with probability $\frac nn \cdot \frac{n-1}{n} \cdots \frac{n-k+1}{n}$, and the expected number of draws is a sum of such products (Section 6.2). The same sum is the cost of a successful search in a hash table that has just become full, and it is the first sum that TAOCP Section 1.2.11.3 expands. It has a name.

**Definition P5.6.1 (the functions $Q$ and $R$).** For an integer $n \ge 1$,
$$Q(n) = \sum_{k=1}^{n} \frac{n!}{(n-k)!\,n^k} = \sum_{k=1}^{n} \prod_{i=0}^{k-1}\Bigl(1 - \frac in\Bigr), \qquad R(n) = \sum_{k=0}^{\infty} \frac{n!\,n^k}{(n+k)!}.$$

Node: none · Lean: `TAOCP.S1_2_11.Q`, `TAOCP.S1_2_11.R`

**Example P5.6.2.** For $n = 3$ the three terms of $Q$ are $\frac33 = 1$, $\frac{3 \cdot 2}{9} = \frac23$ and $\frac{3 \cdot 2 \cdot 1}{27} = \frac29$, so $Q(3) = \frac{17}{9}$. The exact values for $n = 1, \dots, 5$ are $1$, $\frac32$, $\frac{17}{9}$, $\frac{71}{32}$ and $\frac{1569}{625}$.

**Example P5.6.3.** For $n = 1$ the terms of $R$ are $\frac{1}{(1+k)!}$, so $R(1) = e - 1 = 1.71828$. The sum $R$ never stops, but its terms $\frac{n}{n+1}\cdot\frac{n}{n+2}\cdots$ shrink like those of a convergent geometric series once $k$ is above $n$.

The size of $Q(n)$ can be guessed before any proof. The $k$-th term is a product of $k$ factors $1 - i/n$, and since $\sum_{i<k} i/n = k(k-1)/(2n)$ the product is about $e^{-k^2/(2n)}$. The terms stay near $1$ while $k$ is below $\sqrt n$ and are negligible beyond a few times $\sqrt n$, so $Q(n)$ is about half a Gaussian integral, $\int_0^\infty e^{-x^2/(2n)}\,dx = \sqrt{\pi n/2}$. That guess gets the leading term. The constants that follow it, $-\frac13$ and the rest, depend on the exact products, and the aim of this section is to find them with a proved error.

The first step turns the sum into an integral, where a smooth peak at the origin shows plainly.

**Theorem P5.6.4 (integral forms).** For every integer $n \ge 1$:

1. $Q(n) = n \displaystyle\int_0^\infty (1 + u)^{n-1} e^{-nu}\,du$,
2. $R(n) = n \displaystyle\int_{-1}^{0} (1 + u)^{n-1} e^{-nu}\,du$,
3. $Q(n) + R(n) = \dfrac{n!\,e^n}{n^n}$.

Node: none · Lean: `TAOCP.S1_2_11.eq4_QR`

For $n = 2$ item 1 reads $Q(2) = 2\int_0^\infty (1+u)e^{-2u}\,du = 2\bigl(\frac12 + \frac14\bigr) = \frac32$, the value of the definition. For $n = 1$ item 2 gives $R(1) = \int_{-1}^0 e^{-u}\,du = e - 1$, and item 3 gives $Q(1) + R(1) = 1 + (e - 1) = e = 1!\,e^1/1^1$.

The integrand of item 1 is $\exp\bigl(n(\ln(1+u) - u)\bigr)/(1+u)$, and $\ln(1+u) - u = -\frac{u^2}2 + \frac{u^3}3 - \cdots$. So it is a Gaussian of width about $n^{-1/2}$ times a smooth factor, and the expansion of $Q$ is a Laplace integral with its peak at the end of the range. One substitution makes the exponent exactly Gaussian, and the price is a weight $g$ that the next definition names.

**Definition P5.6.5 (the Gaussian coordinate).** For real $v$ let $w(v)$ be the real number with the sign of $v$ that solves $e^{w} - 1 - w = \tfrac12 v^2$, and put $g(v) = w'(v)$. (Existence and smoothness are in Lemma P5.6.8.)

**Example P5.6.6.** The point $w = \ln 2$ corresponds to $1 + u = e^w = 2$ in the integral. There $e^w - 1 - w = 1 - \ln 2$, so $v = \sqrt{2(1 - \ln 2)} = 0.78339$, and $g(v) = v/(e^w - 1) = 0.78339$ as well, because $e^w - 1 = 1$.

**Example P5.6.7.** For $v = 0.1$ the equation $e^w - 1 - w = 0.005$ has the solution $w = 0.0983607$, a little below $v$, and $g(0.1) = 0.1/(e^w - 1) = 0.967485$. For $v$ near $0$ one has $w \approx v - v^2/6$ and $g \approx 1 - v/3$, which gives $0.9667$.

**Lemma P5.6.8 (properties of $w$ and $g$).** The following hold.

1. The equation of the definition has exactly one solution $w(v)$ for each real $v$, the function $w$ is infinitely differentiable on $\mathbb R$, and $w' > 0$.
2. $0 < g(v) \le 1$ for $v \ge 0$.
3. $v\,g'(v) = g(v) - g(v)^3 - v\,g(v)^2$ for all real $v$, and $g(0) = 1$.
4. The Taylor coefficients $g(v) = \sum_j c_j v^j$ satisfy $c_0 = 1$ and
$$(j + 2)\,c_j = -s_j - \sum_{a+b = j-1} c_a c_b \qquad (j \ge 1),$$
where $s_j = \sum c_a c_b c_d$ over $a + b + d = j$ with $\max(a, b, d) < j$. They are $c_0, \dots, c_6 = 1,\ -\frac13,\ \frac1{12},\ -\frac2{135},\ \frac1{864},\ \frac1{2835},\ -\frac{139}{777600}$.
5. For each $J \ge 1$ the number $K_J = \sup_{v > 0} \bigl| g(v) - \sum_{j<J} c_j v^j \bigr| / v^J$ is finite.
6. For every $n \ge 1$, $Q(n) = n \displaystyle\int_0^\infty e^{-nv^2/2}\,g(v)\,dv$.

Node: none · Lean: not yet stated

**Example P5.6.9.** The lemma at $v = 1$: here $w(1) = 0.857677$, so $g(1) = 1/(e^w - 1) = 0.736552$. The sums of the first $3, 4, 5, 6$ terms of $\sum c_j$ are $0.75$, $0.735185$, $0.736343$ and $0.736695$, which close in on $0.736552$ from both sides although $v = 1$ is not small.

The coefficients $c_j$ turn into the terms of $Q$ by the moments of the Gaussian, and item 5 bounds what is left.

**Theorem P5.6.10 (expansion of $Q$).** For $n \ge 1$,
$$Q(n) = \sqrt{\frac{\pi n}{2}} - \frac13 + \frac1{12}\sqrt{\frac{\pi}{2n}} - \frac{4}{135\,n} + \frac{1}{288}\sqrt{\frac\pi2}\;n^{-3/2} + \varepsilon_n, \qquad |\varepsilon_n| \le \frac{8 K_5}{n^2},$$
with $K_5$ of Lemma P5.6.8. In particular $Q(n) = \sqrt{\pi n/2} - \frac13 + O(n^{-1/2})$, and the term after the five written is $\dfrac{8}{2835\,n^2}$. In general the term of $n^{(1-j)/2}$ is $n\,c_j M_j(n)$ with the Gaussian moment $M_j(n)$ of the proof.

Node: none · Lean: not yet stated

**Example P5.6.11.** For $n = 100$ the five terms give $12.2099603$ and $Q(100) = 12.2099606302$, so $\varepsilon_{100} = 2.50 \cdot 10^{-7}$. The next term is $\frac{8}{2835 \cdot 10^4} = 2.82 \cdot 10^{-7}$, so the error is the size of the first term left out, as for the series of Chapter 3. The value of $K_5$ is observed, not proved. The quotient $|g - \sum_{j<5} c_j v^j|/v^5$ tends to $c_5 = \frac1{2835} = 0.000353$ as $v \to 0$, so $K_5 \ge c_5$. On the grid $v = 0.01, 0.02, \dots, 2$ and then $v = 2.25, 2.5, \dots, 40$ its largest value is $0.000351$, at $v = 0.01$, and beyond $v = 6$ it stays below $0.00004$. For $v \ge 40$ the bound in the proof of item 5 of Lemma P5.6.8, $(1 + \sum_{j<5}|c_j|v^j)/v^5$, is below $0.00005$. So $K_5 = c_5$ is observed on the grid and not proved between its points, which would give $|\varepsilon_n| \le 8c_5\,n^{-2} = 0.0028\,n^{-2}$; the theorem uses only that $K_5$ is finite. The measured $n^2 \varepsilon_n$ is $0.00250$ at $n = 100$ and $0.00272$ at $n = 1000$, below $0.0028$.

The other sum of the definition follows from the identity of item 3, with Stirling's series from Section 3.3.

**Corollary P5.6.12 (the expansion of $R$).** For $n \ge 1$,
$$R(n) = \sqrt{\frac{\pi n}{2}} + \frac13 + \frac1{12}\sqrt{\frac{\pi}{2n}} + \frac{4}{135\,n} + \frac{1}{288}\sqrt{\frac\pi2}\;n^{-3/2} + \varepsilon_n', \qquad \varepsilon_n' = O(n^{-2}).$$
In particular $R(n) - Q(n) = \frac23 + \frac{8}{135 n} + O(n^{-2})$.

Node: none · Lean: not yet stated

**Example P5.6.13.** For $n = 100$ the five terms give $12.8772196$ and $R(100) = 12.8772193214$, so $\varepsilon'_{100} = -3.2 \cdot 10^{-7}$; the first term left out is $-\frac{8}{2835 \cdot 10^4} = -2.8 \cdot 10^{-7}$. The difference is $R(100) - Q(100) = 0.66725869$, and $\frac23 + \frac{8}{13500} = 0.66725926$.

### Proof

The identity behind Theorem P5.6.4 is an incomplete gamma integral for an integer parameter, which integration by parts evaluates.

*Proof of Theorem P5.6.4.* For an integer $m \ge 0$ and $x \ge 0$,
$$\int_x^\infty t^m e^{-t}\,dt = m!\,e^{-x} \sum_{j=0}^{m} \frac{x^j}{j!}. \tag{1}$$
For $m = 0$ both sides are $e^{-x}$. Integrating by parts, $\int_x^\infty t^{m}e^{-t}\,dt = x^m e^{-x} + m\int_x^\infty t^{m-1}e^{-t}\,dt$, and with (1) for $m - 1$ the right side is $x^m e^{-x} + m\,(m-1)!\,e^{-x}\sum_{j \le m-1} x^j/j! = m!\,e^{-x}\sum_{j \le m} x^j/j!$. For $x = 0$ the identity says $\int_0^\infty t^m e^{-t}\,dt = m!$.

Now rewrite $Q$. Put $j = n - k$: the term $\frac{n!}{(n-k)!\,n^k}$ is $\frac{n!}{n^n}\cdot\frac{n^j}{j!}$, and $k = 1, \dots, n$ becomes $j = 0, \dots, n-1$. So $Q(n) = \frac{n!}{n^n}\sum_{j=0}^{n-1} \frac{n^j}{j!}$. By (1) with $m = n-1$ and $x = n$, $\sum_{j<n} n^j/j! = \dfrac{e^n}{(n-1)!}\int_n^\infty t^{n-1}e^{-t}\,dt$. Hence $Q(n) = n\,e^n n^{-n}\int_n^\infty t^{n-1}e^{-t}\,dt$. Substitute $t = n(1+u)$: $t^{n-1}e^{-t}\,dt = n^n (1+u)^{n-1} e^{-n} e^{-nu}\,du$, and item 1 follows.

For $R$ put $j = n + k$: $\frac{n!\,n^k}{(n+k)!} = \frac{n!}{n^n}\cdot\frac{n^j}{j!}$, so $R(n) = \frac{n!}{n^n}\sum_{j \ge n} \frac{n^j}{j!} = \frac{n!}{n^n}\bigl(e^n - \sum_{j<n}\frac{n^j}{j!}\bigr)$. By (1) with $x = 0$ and $m = n-1$ the number $e^n$ equals $\frac{e^n}{(n-1)!}\int_0^\infty t^{n-1}e^{-t}\,dt$, so $R(n) = n\,e^n n^{-n}\int_0^n t^{n-1}e^{-t}\,dt$, and the substitution $t = n(1+u)$ gives item 2. Adding the two integrals, $Q(n) + R(n) = n\,e^n n^{-n}\int_0^\infty t^{n-1}e^{-t}\,dt = n\,e^n n^{-n}(n-1)! = n!\,e^n/n^n$. $\square$

Most of the work is in the lemma. Its idea is to take the logarithm of the integrand as a new coordinate, so that the Gaussian is exact and every difficulty lands in the smooth function $g$.

*Proof of Lemma P5.6.8.* Item 1. Put $\psi(w) = 2\sum_{k \ge 2} w^{k-2}/k!$, an everywhere convergent power series with $\psi(w) = 2(e^w - 1 - w)/w^2$ for $w \ne 0$, and $\psi(0) = 1$. Since $e^w > 1 + w$ for $w \ne 0$, $\psi > 0$ on $\mathbb R$. Hence $W(w) = w\sqrt{\psi(w)}$ is infinitely differentiable, $W(w)^2 = 2(e^w - 1 - w)$, $W$ has the sign of $w$, and $W'(0) = 1$. For $w \ne 0$, differentiating $W^2$ gives $W W' = e^w - 1$, so $W' = (e^w - 1)/W > 0$ because numerator and denominator have the sign of $w$. So $W$ is strictly increasing, and it is onto $\mathbb R$ because $W^2 \to \infty$ as $w \to \pm\infty$. Its inverse is $w(v)$, which is infinitely differentiable by the inverse function theorem, and the equation $W(w) = v$ is the equation of the definition. Uniqueness holds because a solution has to be $w = W^{-1}(v)$.

Item 2. If $v > 0$ then $w > 0$ and $g = 1/W'(w) = W/(e^w - 1) > 0$. Put $\phi(w) = (e^w - 1)^2 - W^2 = e^{2w} - 4e^w + 3 + 2w$. Then $\phi(0) = 0$ and $\phi'(w) = 2(e^w - 1)^2 \ge 0$, so $\phi \ge 0$ for $w \ge 0$, that is $W \le e^w - 1$ and $g \le 1$.

Item 3. Differentiate $(e^w - 1)\,w' = v$ (which is $W W' = e^w - 1$ with $W = v$) to get $e^w g^2 + (e^w - 1)\,g' = 1$. For $v \ne 0$ put $e^w = 1 + v/g$ and multiply by $g$: $g^3 + v g^2 + v g' = g$. Both sides are continuous at $0$, so the identity holds there too, and $g(0) = 1/W'(0) = 1$.

Item 4. By item 1 the function $g$ is infinitely differentiable, so it has Taylor coefficients $c_j$ of all orders, and the Taylor coefficients of both sides of item 3 are equal. The coefficient of $v^j$ is $j\,c_j$ in $v g'$, and $c_j - [v^j]g^3 - [v^{j-1}]g^2$ on the right. Since $c_0 = 1$, $[v^j]g^3 = 3c_j + s_j$, where $s_j$ collects the products with all indices below $j$. Hence $(j - 1)c_j = -3c_j - s_j - [v^{j-1}]g^2$, which is the recurrence. The values: $3c_1 = -1$ since $s_1 = 0$ and $[v^0]g^2 = 1$. Then $s_2 = 3c_1^2 = \frac13$ and $[v^1]g^2 = 2c_1 = -\frac23$, so $4c_2 = -\frac13 + \frac23 = \frac13$ and $c_2 = \frac1{12}$. Next $s_3 = 6c_1c_2 + c_1^3 = -\frac1{6} - \frac1{27} = -\frac{11}{54}$ and $[v^2]g^2 = 2c_2 + c_1^2 = \frac5{18}$, so $5c_3 = \frac{11}{54} - \frac{5}{18} = -\frac{2}{27}$ and $c_3 = -\frac2{135}$. Next $s_4 = 6c_1c_3 + 3c_2^2 + 3c_1^2c_2 = \frac4{135} + \frac1{48} + \frac1{36} = \frac{169}{2160}$ and $[v^3]g^2 = 2c_3 + 2c_1c_2 = -\frac{23}{270}$, so $6c_4 = -\frac{169}{2160} + \frac{184}{2160} = \frac1{144}$ and $c_4 = \frac1{864}$. Next $s_5 = 6c_1c_4 + 6c_2c_3 + 3c_1^2c_3 + 3c_1c_2^2 = -\frac1{432} - \frac1{135} - \frac2{405} - \frac1{144} = -\frac7{324}$ and $[v^4]g^2 = 2c_4 + 2c_1c_3 + c_2^2 = \frac{31}{1620}$, so $7c_5 = \frac7{324} - \frac{31}{1620} = \frac{4}{1620}$ and $c_5 = \frac1{2835}$. The step to $c_6 = -\frac{139}{777600}$ is the same computation with one more line, and Exercise 6.1-3 asks for it.

Item 5. On $(0, 1]$, $g$ has $J$ continuous derivatives, so Taylor's formula with Lagrange's remainder gives $|g(v) - \sum_{j<J} c_j v^j| \le \frac{1}{J!}\max_{[0,1]}|g^{(J)}|\,v^J$. For $v \ge 1$, item 2 gives $|g - \sum_{j<J} c_jv^j| \le 1 + \sum_{j<J}|c_j|v^j \le \bigl(1 + \sum_{j<J}|c_j|\bigr)v^J$, since $v^j \le v^J$. So the quotient is bounded on $(0, \infty)$.

Item 6. In item 1 of Theorem P5.6.4 substitute $1 + u = e^{w}$, $u = e^w - 1$, $du = e^w\,dw$. Then $(1+u)^{n-1}e^{-nu}\,du = e^{(n-1)w + w - n(e^w - 1)}\,dw = e^{-n(e^w - 1 - w)}\,dw = e^{-nv^2/2}\,g(v)\,dv$, because $e^w - 1 - w = v^2/2$ and $dw = w'(v)\,dv$. As $u$ runs over $(0, \infty)$, $w$ and $v$ run over $(0, \infty)$ too. $\square$

*Proof of Theorem P5.6.10.* The Gaussian moments are $M_j = \int_0^\infty v^j e^{-nv^2/2}\,dv$. Integration by parts with $v^{j+1}\cdot v e^{-nv^2/2}$ gives $M_{j+2} = \frac{j+1}{n}M_j$, and $M_0 = \sqrt{\pi/(2n)}$ (the Gaussian integral) and $M_1 = 1/n$. So $M_2 = \sqrt{\pi/2}\,n^{-3/2}$, $M_3 = 2/n^2$, $M_4 = 3\sqrt{\pi/2}\,n^{-5/2}$ and $M_5 = 8/n^3$. Write $g(v) = \sum_{j<5} c_jv^j + r(v)$ with $|r(v)| \le K_5 v^5$ (Lemma, item 5) and integrate against $n\,e^{-nv^2/2}$ by item 6:
$$Q(n) = \sum_{j=0}^{4} n\,c_j M_j + n\int_0^\infty e^{-nv^2/2} r(v)\,dv.$$
The five terms are $n\cdot\sqrt{\pi/(2n)} = \sqrt{\pi n/2}$, $n \cdot (-\frac13)\cdot\frac1n = -\frac13$, $n\cdot\frac1{12}\sqrt{\pi/2}\,n^{-3/2} = \frac1{12}\sqrt{\pi/(2n)}$, $n\cdot(-\frac{2}{135})\cdot\frac2{n^2} = -\frac4{135n}$ and $n\cdot\frac1{864}\cdot 3\sqrt{\pi/2}\,n^{-5/2} = \frac1{288}\sqrt{\pi/2}\,n^{-3/2}$. The remainder is at most $n K_5 M_5 = 8K_5/n^2$ in absolute value. The next term, $j = 5$, is $n\,c_5M_5 = \frac{8}{2835n^2}$. $\square$

*Proof of Corollary P5.6.12.* By Theorem P5.6.4 and Theorem P5.3.44, $R(n) = n!\,e^n n^{-n} - Q(n)$ with $n!\,e^n n^{-n} = \sqrt{2\pi n}\,\bigl(1 + \frac1{12n} + \frac1{288n^2} + O(n^{-3})\bigr)$. Since $\sqrt{2\pi n} = 2\sqrt{\pi n/2}$, the first terms are $2\sqrt{\pi n/2} + \frac16\sqrt{\pi/(2n)} + \frac1{144}\sqrt{\pi/2}\,n^{-3/2} + O(n^{-5/2})$. Subtract the expansion of $Q$: the three square-root terms become $\sqrt{\pi n/2}$, $(\frac16 - \frac1{12})\sqrt{\pi/(2n)}$ and $(\frac1{144} - \frac1{288})\sqrt{\pi/2}\,n^{-3/2}$, and the terms $+\frac13$ and $+\frac4{135n}$ come from the signs of $-Q$. The error is $-\varepsilon_n + O(n^{-5/2}) = O(n^{-2})$. For the difference, subtract the two expansions: the square-root terms cancel and the rest is $\frac23 + \frac8{135n}$ up to $O(n^{-2})$. $\square$

### Examples

The expansion is a short list of terms that must be read as a sequence of sharper and sharper guesses.

**Example P5.6.14 (the sequence of approximations).** At $n = 10$ the terms of the expansion, in order, are $3.9633273$, $-0.3333333$, $0.0330277$, $-0.0029630$ and $0.0001376$, and the next term is $0.0000282$. With $Q(10) = 3.66021568$, the errors after one to five terms are $-0.30311$, $0.03022$, $-0.002806$, $0.000157$ and $0.0000193$. At $n = 100$ the errors are $-0.32318$, $0.010153$, $-0.000292$, $0.0000046$ and $2.5 \cdot 10^{-7}$. Each error is about the size of the next term, and the first three errors alternate in sign. When $n$ grows by a factor of ten the five-term error shrinks by $77$, a little less than the $100$ that $n^{-2}$ predicts, since the lower terms are still active.

**Example P5.6.15 (where $-\frac13$ comes from).** Replace the products by their exponential forms. For $k \ll n$, $\prod_{i<k}(1 - i/n) = \exp\bigl(-\frac{k^2}{2n} + \frac{k}{2n} - \frac{k^3}{6n^2} + \cdots\bigr)$, because $\ln(1 - x) = -x - x^2/2 - \cdots$ and $\sum_{i<k} i^2 = k^3/3 + O(k^2)$. A sum over $k \ge 1$ of $e^{-k^2/(2n)}$ is $\sqrt{\pi n/2} - \frac12$ up to a tiny error, by Euler-Maclaurin summation (Exercise 6.1-4): the $-\frac12$ is the end term $-\frac12 f(0)$ of the formula, since $k = 0$ is missing. The factor $e^{k/(2n)}$ contributes $\sum_k \frac k{2n}e^{-k^2/(2n)} \approx \frac1{2n}\int_0^\infty x e^{-x^2/(2n)}\,dx = \frac12$, and the cubic factor contributes $-\sum_k\frac{k^3}{6n^2}e^{-k^2/(2n)} \approx -\frac{1}{6n^2}\cdot 2n^2 = -\frac13$. The total constant is $-\frac12 + \frac12 - \frac13 = -\frac13$. The numbers $-\frac12$ and $+\frac12$ cancel, which is the reason the constant is not the one that the plain Gaussian sum suggests. The sketch drops terms of lower order without bounding them; the proof above is the rigorous version.

**Example P5.6.16 (the fraction of the Poisson mass).** Since $Q(n)/(Q(n) + R(n))$ is the probability that a Poisson variable of mean $n$ is below $n$, and $Q + R$ is $\sqrt{2\pi n}(1 + O(1/n))$ by Stirling, the theorem gives $Q/(Q+R) = \frac12 - \frac{1}{3\sqrt{2\pi n}} + O(n^{-3/2})$. For $n = 100$ the fraction is $0.4867012$ and the two terms give $0.4867019$. So the chance of a count below the mean is a little under one half, and the deficit $\frac{1}{3\sqrt{2\pi n}}$ is the constant $-\frac13$ of the theorem divided by $\sqrt{2\pi n}$ (Exercise 6.1-7).

### Exercises

Exercises 1 and 2 are for the hand, and 3 pushes the recurrence for $c_j$ further. Exercise 4 is the Euler-Maclaurin side of the story, exercise 5 shows that the even coefficients of $g$ are already known from Stirling's series, and 6 and 7 are on the size of $Q$ and its share of the Poisson mass.

1. [10] Compute $Q(6)$ as a fraction and compare it with the sum of the first three terms of Theorem P5.6.10.
2. [M20] Show that $R(n) - Q(n) = \frac23 + \frac8{135n} + O(n^{-2})$ and use it at $n = 100$ to find $R(100)$ from $Q(100) = 12.2099606302$.
3. [M24] Use the recurrence of the lemma to find $c_6$ and the term of $n^{-5/2}$ in the expansion of $Q(n)$, and test it at $n = 100$. (For $j = 6$ the sums in the recurrence are $s_6 = \frac{1349}{340200}$ and $[v^5]g^2 = -\frac{23}{9072}$.)
4. [HM25] Prove by Euler-Maclaurin summation, Theorems P5.3.24 and P5.3.27, that $\sum_{k \ge 1} e^{-k^2/(2n)} = \sqrt{\pi n/2} - \frac12 + O(n^{-m})$ for each $m \ge 1$.
5. [HM30] Show that $(2k-1)!!\,c_{2k}$ is the coefficient of $n^{-k}$ in $n!\,e^n/(n^n\sqrt{2\pi n})$ for $k = 0, 1, 2, 3$, and explain why the same holds for all $k$.
6. [M20] Show that $Q(n) < \sqrt{\pi n/2}$ for $n = 1, \dots, 10$ and that $Q(n) > \sqrt{\pi n/2} - \frac13$ for the same $n$. Which of the two bounds is closer at $n = 10$?
7. [M26] Prove $Q(n)/(Q(n) + R(n)) = \frac12 - \frac{1}{3\sqrt{2\pi n}} + O(n^{-3/2})$.

### Lean

The Lean project defines $Q$ and $R$ for natural $n$ as `TAOCP.S1_2_11.Q` and `TAOCP.S1_2_11.R` (with $R$ as an infinite sum), and proves two facts about them: the exact identity $Q(n) + R(n) = n!\,e^n/n^n$ for $n \ge 1$, item 3 of Theorem P5.6.4, as `TAOCP.S1_2_11.eq4_QR`, which it derives from the exponential series, and the value $Q(2) = \frac32$ as `TAOCP.S1_2_11.Q_two`. It has no statement of an integral form or of any expansion; the half-Gaussian integral and the function $g$ of this section have no counterpart in the project.

### Notes and history

Ramanujan posed the problem of the size of $Q$ in 1911, in the form that $\frac12 e^n = \sum_{j<n} n^j/j! + \theta_n n^n/n!$ with $\theta_n$ between $\frac13$ and $\frac12$. Since $Q(n) = \frac{n!}{n^n}\sum_{j<n}\frac{n^j}{j!}$, this says $Q(n) = \frac{n!\,e^n}{2n^n} - \theta_n$, and the theorem above shows $\theta_n \to \frac13$. Szego proved the limit in 1928 and Watson gave a fuller expansion in 1929. The same integral and the same change of variable, $e^w - 1 - w = \frac12 v^2$, is the standard route to Stirling's series for $n!$, which is why the even coefficients of $g$ are those of that series (Exercise 6.1-5).
