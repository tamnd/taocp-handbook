---
title: Implicit equations and recurrences
follows: "1.2.11.3"
sources: [Knu97, GKP94, dBr81, GrKn90]
reads_with: [GKP94:9.3, GKP94:9.4, dBr81:2, dBr81:3, GrKn90:2.1]
requires: [P2, P5.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Implicit equations and recurrences

### Statement

A cost formula is often given implicitly. The size of a table may be chosen as the least $x$ with $x \ln x \ge n$, or a recurrence such as $a_{n+1} = a_n + 1/a_n$ has no closed form, and yet its size is wanted to several terms with a proved error. The method proves a crude bound from the equation and puts it back into the equation, which returns a better one. Each round gains a factor that is small for large $n$, so a few rounds give several terms.

**Definition P5.2.43 (bootstrapping).** *Bootstrapping* is the method that solves an equation $x = \Phi(x, n)$ for $x = x(n)$ as $n \to \infty$ as follows. First prove a crude estimate $x = x_0(n) + O(\delta_0(n))$ from the equation, for example by monotonicity. Then put $x_0 + O(\delta_0)$ in place of $x$ on the right side. If $\Phi$ is smooth, the right side is $x_1(n) + O(\delta_1(n))$ with $\delta_1$ smaller than $\delta_0$. Repeat until the error is as small as the problem needs.

Lean: no statement. Mathlib has no Lambert function, and the project states no asymptotic solution of an implicit equation.

A cubic shows the method at its plainest, since the crude bounds come from monotonicity alone.

**Example P5.2.44.** Solve $x^3 + x = n$ for $x > 0$. The left side increases with $x$, so the solution is unique and $x^3 \le n$ gives $x \le n^{1/3}$. Also $x \ge n^{1/3} - 1$, since $(n^{1/3} - 1)^3 + n^{1/3} - 1 \le n$ for $n \ge 1$. Write $y = n^{1/3}$. The equation says $x = y(1 - x/n)^{1/3}$, and with $x = y + O(1)$, $x/n = n^{-2/3} + O(n^{-1})$. So $x = y\bigl(1 - \frac13 n^{-2/3} + O(n^{-1})\bigr) = n^{1/3} - \frac13 n^{-1/3} + O(n^{-2/3})$. A second round, done in the proof, gives $x = y - \frac{1}{3y} + \frac{1}{81 y^5} + O(y^{-7})$. At $n = 1000$ the root is $9.96666679$, the two-term sum is $9.96666667$, and the difference $1.24 \cdot 10^{-7}$ matches $\frac{1}{81 y^5} = 1.23 \cdot 10^{-7}$.

With a logarithm in the equation the same steps give terms in $\ln n$.

**Example P5.2.45.** Solve $x + \ln x = n$ for $x \ge 1$. The left side increases, so the solution is unique, and $x \le n$ since $\ln x \ge 0$. Then $\ln x \le \ln n$ and $x \ge n - \ln n$, so $\ln x = \ln n + O(\ln n/n)$. Put the bound in $\ln x = \ln n + \ln(1 - \frac{\ln x}{n})$. The second term is $-\frac{\ln x}{n} + O(\frac{\ln^2 n}{n^2})$, so $\ln x = \ln n - \frac{\ln n}{n} + O(\frac{\ln^2 n}{n^2})$, and $x = n - \ln n + \frac{\ln n}{n} + O\!\left(\frac{\ln^2 n}{n^2}\right)$. At $n = 1000$ the root is $993.0991695$. The two-term sum is $993.0922447$ and the three-term sum is $993.0991525$, with errors $6.9 \cdot 10^{-3}$ and $1.7 \cdot 10^{-5}$.

The equation $x e^x = n$ comes up so often, and has no solution in elementary functions, that its solution gets a name.

**Definition P5.2.46 (the Lambert function).** For $n \ge 0$ let $W(n)$ be the unique real $x \ge 0$ with $x e^x = n$.

Lean: the project has no definition of $W$, and Mathlib has none.

**Example P5.2.47.** $W(0) = 0$, $W(e) = 1$ since $1 \cdot e^1 = e$. The value $W(1) = 0.5671433$, the omega constant, satisfies $x = e^{-x}$.

**Example P5.2.48.** $W(2e^2) = 2$ since $2 e^2$ is the value of $x e^x$ at $x = 2$. The function $x e^x$ increases for $x \ge 0$ from $0$ to $\infty$, so $W$ is well defined and increasing.

For $x = W(n)$ the equation is $x + \ln x = \ln n$, that of Example P5.2.45 with $\ln n$ in place of $n$, so bootstrapping applies.

**Theorem P5.2.49 (the Lambert function for large $n$).** Let $L_1 = \ln n$ and $L_2 = \ln\ln n$. As $n \to \infty$
$$W(n) = L_1 - L_2 + \frac{L_2}{L_1} + \frac{L_2(L_2 - 2)}{2 L_1^2} + O\!\left(\frac{L_2^3}{L_1^3}\right).$$
The first three terms have the error $O(L_2^2/L_1^2)$, and the next term, which the proof method gives, is $\frac{L_2(2L_2^2 - 9L_2 + 6)}{6 L_1^3}$.

Lean: no statement.

**Example P5.2.50.** For $n = 10^6$ the values are $L_1 = 13.8155$ and $L_2 = 2.6258$, and $W(n) = 11.383358$. The sums with $1, 2, 3$ terms are $11.189719$, $11.379780$ and $11.384084$, with errors $0.19364$, $0.00358$ and $-0.00073$. The fourth term brings the error to $-8.9 \cdot 10^{-5}$. For $n = 10^{12}$ the value is $W = 24.435004$ and the errors are $0.12292$, $0.00281$ and $-6.1 \cdot 10^{-5}$ for the sums of $1, 2, 3$ terms. For $n = 10^{30}$ they are $0.0623$, $0.00100$ and $7.6 \cdot 10^{-6}$.

**Example P5.2.51.** The expansion is in powers of $L_2/L_1$, and this ratio falls slowly with $n$: it is $0.19$ at $n = 10^6$ and $0.061$ at $n = 10^{30}$. At $n = 10^6$ the three-term sum has a relative error of about $6 \cdot 10^{-5}$.

The root of $x \ln x = n$ is the size of the table at the head of this section, and it reduces to $W$.

**Theorem P5.2.52 (the root of $x \ln x = n$).** For $n > 1$ let $x(n) > 1$ solve $x \ln x = n$. Then $x(n) = e^{W(n)} = n/W(n)$ and
$$x(n) = \frac{n}{\ln n}\left(1 + \frac{\ln\ln n}{\ln n} + \frac{(\ln\ln n)^2 - \ln\ln n}{(\ln n)^2} + O\!\left(\frac{(\ln\ln n)^3}{(\ln n)^3}\right)\right).$$

Lean: no statement.

**Example P5.2.53.** For $n = 10^6$ the root is $x(10^6) = n/W(n) = 87\,847.5$. The ratio of $x(n)$ to the sums with $1, 2, 3$ terms is $1.2137$, $1.0198$ and $1.0010$. For $n = 10^{12}$ the ratios are $1.1308$, $1.0095$ and $1.00053$.

**Example P5.2.54.** The size of a table with $x$ entries that must satisfy $x \ln x \ge 10^6$ is $87\,848$. The estimate $n/\ln n = 72\,382$ is $17.6\%$ low, and with the second term the estimate is $n(1 + L_2/L_1)/L_1 = 86\,139$, which is $1.9\%$ low.

The recurrence $a_{n+1} = a_n + 1/a_n$ yields to the same method once it is squared, since $s_n = a_n^2$ grows by almost exactly $2$ at each step.

**Theorem P5.2.55 (a recurrence).** Let $a_1 = 1$ and $a_{n+1} = a_n + 1/a_n$, and let $s_n = a_n^2$. Then there is a constant $C$ with
$$s_n = 2n + \tfrac12 \ln n + C + O\!\left(\frac{\ln n}{n}\right),$$
and $C = -0.2768576\ldots$. So $a_n = \sqrt{2n}\,\bigl(1 + \frac{\ln n}{8n} + O(1/n)\bigr)$.

Lean: no statement.

**Example P5.2.56.** The first values are $s_1 = 1$, $s_2 = 4$, $s_3 = 4 + 2 + \frac14 = 6.25$ and $s_4 = 6.25 + 2 + 0.16 = 8.41$. So $a_2 = 2$, $a_3 = 2.5$, $a_4 = 2.9$. The formula gives for $n = 4$ the value $8 + 0.6931 - 0.2769 = 8.4163$, and the error is $0.006$.

**Example P5.2.57.** At $n = 10, 100, 1000$ the numbers $s_n$ are $20.88384$, $202.02954$ and $2003.17769$. The differences $s_n - 2n - \frac12 \ln n$ are $-0.26745$, $-0.27305$ and $-0.27619$, tending to $C = -0.27686$.

### Proof

The second round of Example P5.2.44 is a matter of undetermined coefficients, once the equation is scaled to have the root $1$.

*Proof of the first example.* For the second round of $x^3 + x = n$ put $x = y(1 + \alpha e + \beta e^2 + \gamma e^3 + \cdots)$ with $y = n^{1/3}$ and $e = y^{-2}$. The equation divided by $y^3$ is $X^3 + eX = 1$ with $X = x/y$. Collect the powers of $e$: the coefficient of $e$ is $3\alpha + 1 = 0$, so $\alpha = -\frac13$. The coefficient of $e^2$ is $3\beta + 3\alpha^2 + \alpha = 3\beta + \frac13 - \frac13 = 3\beta$, so $\beta = 0$. The coefficient of $e^3$ is $3\gamma + 6\alpha\beta + \alpha^3 + \beta = 3\gamma - \frac1{27}$, so $\gamma = \frac{1}{81}$. This is the series of the example. The error bound follows from the fact that the equation $X^3 + eX = 1$ has an analytic solution $X(e)$ near $e = 0$, by the implicit function theorem, and Taylor's theorem. $\square$

For $W$, the crude bound $L_1 - L_2 \le W \le L_1$ makes $u = \ln W/L_1$ small, and then each round puts the last value of $\ln W$ into $\ln(1-u)$.

*Proof of the Lambert theorem.* Let $n \ge 16$, so that $L_1 \ge 2.77$ and $L_2 \le L_1/2$. First the crude bound. Put $x = W(n)$. The equation $x e^x = n$ gives $x + \ln x = L_1$. Since $W(n) \ge W(e) = 1$ for $n \ge e$, $\ln x \ge 0$ and so $x \le L_1$. Then $0 \le \ln x \le L_2$ and $L_1 - L_2 \le x \le L_1$. Now the first round. Put $\ell = \ln x$ and $u = \ell/L_1$, so that $0 \le u \le L_2/L_1 \le \frac12$. The equation is $\ell = \ln(L_1 - \ell) = L_2 + \ln(1 - u)$. By the lemma of Chapter 1, Section 1.3, $\ln(1 - u) = -u + O(u^2)$, and so $\ell = L_2 - u + O(L_2^2/L_1^2)$. Divide by $L_1$: $u = L_2/L_1 + O(L_2/L_1^2)$, since $u = O(L_2/L_1)$. So $\ell = L_2 - \frac{L_2}{L_1} + O\bigl(\frac{L_2^2}{L_1^2}\bigr)$ and $x = L_1 - \ell = L_1 - L_2 + \frac{L_2}{L_1} + O\bigl(\frac{L_2^2}{L_1^2}\bigr)$.

For the second round use $\ln(1 - u) = -u - \frac{u^2}{2} + O(u^3)$ and the new value of $\ell$. Now $u = \ell/L_1 = \frac{L_2}{L_1} - \frac{L_2}{L_1^2} + O\bigl(\frac{L_2^2}{L_1^3}\bigr)$ and $u^2 = \frac{L_2^2}{L_1^2} + O\bigl(\frac{L_2^2}{L_1^3}\bigr)$. Then $\ell = L_2 - \frac{L_2}{L_1} + \frac{L_2}{L_1^2} - \frac{L_2^2}{2L_1^2} + O\bigl(\frac{L_2^3}{L_1^3}\bigr)$, and $x = L_1 - \ell = L_1 - L_2 + \frac{L_2}{L_1} - \frac{L_2}{L_1^2} + \frac{L_2^2}{2L_1^2} + O\bigl(\frac{L_2^3}{L_1^3}\bigr)$. The two terms of order $L_1^{-2}$ combine to $\frac{L_2^2 - 2L_2}{2L_1^2}$. $\square$

Since the root is $n/W(n)$, the next proof only inverts the expansion of $W$.

*Proof of the root of $x\ln x = n$.* Put $\ell = \ln x$. Then $x = e^\ell$ and the equation is $\ell e^\ell = n$, so $\ell = W(n)$ and $x = e^{W(n)} = n/W(n)$. Write $W = L_1(1 - v)$. The theorem on $W$ gives $v = \frac{L_2}{L_1} - \frac{L_2}{L_1^2} + O(L_2^2/L_1^3)$. Then $\frac{1}{1 - v} = 1 + v + v^2 + O(v^3) = 1 + \frac{L_2}{L_1} - \frac{L_2}{L_1^2} + \frac{L_2^2}{L_1^2} + O\bigl(\frac{L_2^3}{L_1^3}\bigr)$, which gives the stated terms after multiplication by $n/L_1$. $\square$

For the recurrence, $s_n$ grows by $2$ at each step plus a correction $1/s_n$, and the corrections sum to a logarithm plus a convergent series.

*Proof of the recurrence theorem.* Since $a_{n+1}^2 = a_n^2 + 2 + 1/a_n^2$, $s_{n+1} = s_n + 2 + 1/s_n$. Step 1: $s_n \ge 2n - 1$, by induction from $s_1 = 1$, since $s_{n+1} \ge s_n + 2$. Step 2: put $t_n = s_n - 2n$. Then $t_1 = -1$ and $t_{n+1} = t_n + 1/s_n$, so $t_n = -1 + \sum_{k < n} 1/s_k$. By step 1, $1/s_k \le 1/(2k-1) \le 1/k$, so $-1 \le t_n \le -1 + H_{n-1} \le \ln n$. So $|t_n| \le 1 + \ln n$. Step 3: write $\frac{1}{s_k} = \frac{1}{2k + t_k} = \frac{1}{2k} + d_k$ with $d_k = -\frac{t_k}{2k\,s_k}$. By steps 1 and 2 and $s_k \ge 2k - 1 \ge k$, $|d_k| \le \frac{1 + \ln k}{2k^2}$. The series $\sum d_k$ converges, and its tail satisfies $\sum_{k \ge n} |d_k| = O(\ln n/n)$, by comparison with the integral of the decreasing function $(1 + \ln t)/(2t^2)$, namely $\int_n^\infty \frac{1 + \ln t}{2t^2}\,dt = \frac{2 + \ln n}{2n}$. Step 4: $t_n = -1 + \frac12 H_{n-1} + \sum_{k<n} d_k = -1 + \frac12 H_{n-1} + D - \sum_{k \ge n} d_k$ with $D = \sum_{k \ge 1} d_k$. With $H_{n-1} = \ln n + \gamma + O(1/n)$ (Chapter 3, Section 3.3) this gives $t_n = \frac12 \ln n + C + O(\ln n/n)$, where $C = -1 + \frac\gamma2 + D$. Exercise 8 gives the next terms of the expansion, and with them the value of $s_n$ at $n = 2 \cdot 10^5$ determines $C = -0.2768576$ to seven digits. The last claim: $a_n = \sqrt{s_n} = \sqrt{2n}\sqrt{1 + (\frac12\ln n + C + O(\ln n/n))/(2n)} = \sqrt{2n}\bigl(1 + \frac{\ln n}{8n} + O(1/n)\bigr)$. $\square$

### Examples

**Example P5.2.58 (a loop with a floor).** A loop doubles $x$, from $x = 1$, until $x \ln x \ge n$. The number of doublings is $\lceil \log_2 x(n) \rceil$, and $\log_2 x(n) = \log_2 n - \log_2 \ln n + \frac{L_2}{L_1 \ln 2} + \cdots$. For $n = 10^6$ the value is $\log_2 87\,847.5 = 16.42$. The first two terms give $19.93 - 3.79 = 16.14$, and the third term $\frac{L_2}{L_1 \ln 2} = 0.27$ gives $16.42$.

**Example P5.2.59 (a root of $\tan$).** The $k$-th positive root of $\tan x = x$ is near $q = (k + \frac12)\pi$. Put $x = q - \varepsilon$. Then $\tan x = \cot \varepsilon$ and $\cot\varepsilon = q - \varepsilon$, so $\varepsilon \approx 1/q$. A second round gives $x_k = q - \frac1q - \frac{2}{3q^3} - \frac{13}{15 q^5} - \cdots$. For $k = 5$ the root is $17.2207553$, and the sum through the term in $q^{-5}$ is $17.2207553$, with error $-3.0 \cdot 10^{-9}$.

### Exercises

Exercises 1, 2 and 5 repeat the method, each with a numerical test. Exercise 3 asks for one more round of the Lambert expansion, Exercise 6 applies the theorem on $x \ln x = n$ to $x^x = n$, and Exercise 7 compares bootstrapping with a fixed-point iteration for $W$. Exercises 4 and 8 extend the recurrence of Theorem P5.2.55, the first to a cube and the second by one more term.

1. [M15] Find the first three terms of the root of $x^3 + 2x = n$ and check at $n = 1000$.
2. [M20] Show that the root of $x + \ln x = n$ is $n - \ln n + \frac{\ln n}{n} + \frac{\ln^2 n}{2n^2} - \frac{\ln n}{n^2} + O(\ln^3 n/n^3)$ and test at $n = 1000$.
3. [M22] Verify the coefficient $\frac{L_2(2L_2^2 - 9L_2 + 6)}{6L_1^3}$ of the Lambert expansion by one more round of bootstrapping, and test it at $n = 10^{12}$.
4. [M24] Let $a_1 = 1$ and $a_{n+1} = a_n + a_n^{-2}$. Show that $a_n^3 = 3n + \ln n + O(1)$, and find numerically the next constant.
5. [M25] Show that the $k$-th positive root of $\tan x = x$ satisfies $x_k = q - \frac1q - \frac{2}{3q^3} + O(q^{-5})$ with $q = (k + \frac12)\pi$, and test it for $k = 1, 2, 5, 10$.
6. [M24] Solve $x^x = n$ for $n = 10^{100}$ by the theorem on $x \ln x = N$ with $N = \ln n$, using two and three terms.
7. [M26] Let $x_0 = \ln n$ and $x_{j+1} = \ln n - \ln x_j$. Show that $x_j \to W(n)$ for $n \ge 16$ with $|x_{j+1} - W| \le |x_j - W|/\min(x_j, W)$, and find $j$ for an accuracy of $10^{-9}$ at $n = 10^6$.
8. [M30] Show that $s_n = 2n + \frac12 \ln n + C + \frac{\ln n}{8n} + \frac{C/4 - 1/8}{n} + O\bigl(\frac{\ln^2 n}{n^2}\bigr)$ for the recurrence of this section, and use this form to compute $C$ to seven digits from $s_{200000}$.

### Lean

No result of this section is stated in Lean, and Mathlib has no Lambert function. Only the first step, that $x e^x$ increases for $x \ge 0$, is within reach, since it follows from the monotonicity of the exponential.

### Notes and history

Lambert studied the equation that gave the function its name in 1758, and Euler solved it by a series in 1779. The expansion at infinity with $L_1$ and $L_2$ is in de Bruijn's book, dBr81 Chapter 2, where the method is called iteration, and the term bootstrapping is the name of GKP94 Section 9.3. The recurrence $a_{n+1} = a_n + 1/a_n$ is a standard example for the use of the squared sequence.
