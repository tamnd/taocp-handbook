---
title: Consequences of Stirling's formula
follows: "1.2.6"
sources: [Knu97, GKP94, dBr81, GrKn90]
reads_with: [GKP94:9.6, dBr81:3.7, GrKn90:2.3]
requires: [P2, P3, P5.3, P5.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Consequences of Stirling's formula

### Statement

The cost formulas of TAOCP are full of binomial coefficients, central ones such as $\binom{2n}{n}$ for the number of ways to interleave two sequences, and unbalanced ones such as $\binom{n}{k}$ with $k$ proportional to $n$ for the number of subsets. Stirling's formula turns each of them into an expression whose size can be read off, and the bounds of Section 4.2 come along, so that every result has an error that can be trusted. The central case comes first, since it needs only $\binom{2n}{n} = (2n)!/(n!)^2$ and the bounds for $\mu$; the Catalan numbers, the proportional case and the values of $\Gamma$ at half integers follow.

**Theorem P5.4.54 (the central binomial coefficient).** For $n \ge 1$,
$$\frac{4^n}{\sqrt{\pi n}}\,\exp\Bigl(-\frac1{8n} - \frac1{2880n^3}\Bigr) \le \binom{2n}{n} \le \frac{4^n}{\sqrt{\pi n}}\,\exp\Bigl(-\frac1{8n} + \frac1{180n^3}\Bigr).$$
In particular $\binom{2n}{n} = \dfrac{4^n}{\sqrt{\pi n}}\Bigl(1 - \dfrac1{8n} + O(n^{-2})\Bigr)$.

Node: none · Lean: not yet stated

**Example P5.4.55.** For $n = 10$ the bounds are $184754.98$ and $184756.07$, and $\binom{20}{10} = 184756$. The leading term $4^{10}/\sqrt{10\pi} = 187078.97$ is $1.2\%$ high, and the factor $e^{-1/80}$ removes this.

**Example P5.4.56.** For $n = 30$ the bounds are $1.18264557\cdot10^{17}$ and $1.18264583\cdot10^{17}$ and $\binom{60}{30} = 118264581564861424$. The width of the interval is $2\cdot10^{-7}$ relative, and the true value lies between its ends.

The Catalan numbers $C_n = \frac1{n+1}\binom{2n}{n}$ count binary trees with $n$ nodes and many other structures, so their growth is needed often, and it follows from the theorem at once.

**Corollary P5.4.57 (Catalan numbers).** $C_n = \dfrac{4^n}{\sqrt\pi\,n^{3/2}}\Bigl(1 - \dfrac{9}{8n} + O(n^{-2})\Bigr)$. More exactly, $C_n = \dfrac{4^n}{\sqrt\pi\,n^{3/2}}\cdot\dfrac{n}{n+1}\,e^{\nu_n}$ with $-\frac1{8n} - \frac1{2880n^3} \le \nu_n \le -\frac1{8n} + \frac1{180n^3}$.

Node: none · Lean: not yet stated

**Example P5.4.58.** For $n = 10$, $C_{10} = 16796$ and $4^{10}/(\sqrt\pi\,10^{3/2}) = 18707.90$, a ratio of $0.8978$. The factor $1 - \frac9{80} = 0.8875$ gives $0.8875\cdot18707.9 = 16603$, which is within $1.1\%$ of $C_{10}$.

**Example P5.4.59.** For $n = 20$, $C_{20} = 6564120420$ and the leading term is $6.9355\cdot10^9$, a ratio of $0.9464$, against $1 - \frac9{160} = 0.94375$. The error of the correction has fallen from $1.1\%$ to $0.3\%$, as the $n^{-2}$ term predicts.

For binomial coefficients with $k$ proportional to $n$ the right quantity is the entropy function, which also appears in the exponent of the bound that is used in the analysis of searching and sorting by comparisons.

**Definition P5.4.60 (the binary entropy function).** For $0 < \alpha < 1$ let $H(\alpha) = -\alpha\log_2\alpha - (1-\alpha)\log_2(1-\alpha)$, and $H(0) = H(1) = 0$.

**Example P5.4.61.** $H(\frac12) = 1$, $H(\frac14) = \frac14\cdot2 + \frac34\log_2\frac43 = 0.8112781$, and $H(\alpha) = H(1-\alpha)$.

**Example P5.4.62.** $H(0.3) = 0.8812909$ and $H(0.1) = 0.4689956$. The function rises from $0$ at $\alpha = 0$ to its maximum $1$ at $\alpha = \frac12$, with infinite slope at $0$: $H(0.01) = 0.0808$ is eight times $0.01$.

The elementary bounds do not need Stirling's formula at all. They come first, both because they are often enough and because they show what the precise formula adds.

**Theorem P5.4.63 (elementary entropy bounds).** Let $0 \le k \le n$ and $\alpha = k/n$. Then
$$\frac{2^{nH(\alpha)}}{n+1} \le \binom nk \le 2^{nH(\alpha)}.$$
If also $\alpha \le \frac12$, then $\displaystyle\sum_{j \le k}\binom nj \le 2^{nH(\alpha)}$.

Node: none · Lean: not yet stated

**Example P5.4.64.** For $n = 20$, $k = 10$ the bounds are $\frac{2^{20}}{21} = 49932$ and $2^{20} = 1048576$ around $\binom{20}{10} = 184756$. For $n = 100$ and $k = 30$ the bounds are $3.35\cdot10^{24}$ and $3.38\cdot10^{26}$ around $2.937\cdot10^{25}$. They fix the exponent but not the leading digit.

**Example P5.4.65.** The sum $\sum_{j \le 3}\binom{10}{j} = 1 + 10 + 45 + 120 = 176$ is at most $2^{10H(0.3)} = 2^{8.81} = 449.7$. The condition $\alpha \le \frac12$ is needed: for $k = 8$, $\alpha = 0.8$, the sum $\sum_{j \le 8}\binom{10}{j} = 1013$ exceeds $2^{10H(0.8)} = 2^{7.22} = 149.0$.

Stirling's formula supplies the polynomial factor that the elementary bounds leave out.

**Theorem P5.4.66 (binomial coefficients with a proportional lower index).** For $1 \le k \le n-1$ and $\alpha = k/n$,
$$\binom nk = \sqrt{\frac{n}{2\pi k(n-k)}}\;2^{nH(\alpha)}\,e^{\delta},\qquad -\frac1{12}\Bigl(\frac1k + \frac1{n-k}\Bigr) < \delta < \frac1{12n}.$$
Equivalently $\binom nk = \dfrac{2^{nH(\alpha)}}{\sqrt{2\pi n\alpha(1-\alpha)}}\,e^\delta$.

Node: none · Lean: not yet stated

**Example P5.4.67.** For $n = 100$, $k = 30$ the main term is $2.94646\cdot10^{25}$, and the bounds on $\delta$ give $2.9348\cdot10^{25} \le \binom{100}{30} \le 2.9489\cdot10^{25}$. The true value is $2.93723\cdot10^{25}$, and the ratio to the main term is $0.99687$, so $\delta = -0.00313$ and the interval for $\delta$ is $(-0.00397, 0.00083)$.

**Example P5.4.68.** For $n = 1000$, $k = 300$ the ratio of $\binom{1000}{300} = 5.42825\cdot10^{263}$ to the main term $5.42995\cdot10^{263}$ is $0.999687$. The main term errs by $0.03\%$, one tenth of what it was for $n = 100$: the correction $\delta$ is of order $\frac1{n}$.

Finally the gamma function itself, at half integers and at nearby arguments.

**Theorem P5.4.69 (half integers).** For $n \ge 0$,
$$\Gamma\bigl(n + \tfrac12\bigr) = \frac{(2n)!}{4^n\,n!}\sqrt\pi = \frac{1\cdot3\cdots(2n-1)}{2^n}\sqrt\pi,\qquad \Gamma\bigl(\tfrac12 - n\bigr) = \frac{(-4)^n\,n!}{(2n)!}\sqrt\pi.$$
In particular $\dbinom{2n}{n} = \dfrac{4^n\,\Gamma(n + \frac12)}{\sqrt\pi\,\Gamma(n+1)}$.

Node: none · Lean: not yet stated

**Example P5.4.70.** $\Gamma(\frac92) = \frac{8!}{4^4\cdot4!}\sqrt\pi = \frac{40320}{6144}\sqrt\pi = \frac{105}{16}\sqrt\pi = 11.6317284$, and $\Gamma(-\frac52) = \frac{(-4)^3\cdot6}{720}\sqrt\pi = -\frac8{15}\sqrt\pi = -0.9453087$.

**Example P5.4.71.** The last identity of the theorem at $n = 4$: $\binom84 = 4^4\Gamma(\frac92)/(\sqrt\pi\,4!) = \frac{256\cdot\frac{105}{16}\sqrt\pi}{\sqrt\pi\cdot24} = \frac{256\cdot105}{16\cdot24} = 70$.

The ratio of two gamma values whose arguments differ by $\frac12$ occurs in the central binomial coefficient, and it has an expansion with a sharp bracket.

**Theorem P5.4.72 (a ratio of gamma values).** For $x > 0$,
$$\frac{x}{\sqrt{x + \frac12}} \le \frac{\Gamma(x + \frac12)}{\Gamma(x)} \le \sqrt x,\qquad \frac{\Gamma(x+\frac12)}{\Gamma(x)} = \sqrt x\Bigl(1 - \frac1{8x} + \frac1{128x^2} + O(x^{-3})\Bigr).$$

Node: none · Lean: not yet stated

**Example P5.4.73.** For $x = 10$ the bounds are $3.0861 \le 3.1230 \le 3.1623$, and the expansion gives $3.12275$ with two terms and $3.12300$ with three, against $\Gamma(10.5)/\Gamma(10) = 3.123011$.

**Example P5.4.74.** For $x = 100$ the ratio is $9.987507861$, and the three-term expansion gives $9.987507812$. The error is $4.9\cdot10^{-8}$, of order $\sqrt x\,x^{-3}$; the next term of the expansion is $\frac{5}{1024x^3}$, and $\sqrt x\cdot\frac5{1024x^3} = 4.9\cdot10^{-8}$ accounts for it.

### Proof

The central binomial coefficient is a quotient of three factorials, so the idea is to write each as $\Gamma$ with its remainder $\mu$ and let the leading terms collapse.

*Proof.* Write $\binom{2n}{n} = \Gamma(2n+1)/\Gamma(n+1)^2$. By Theorem P5.4.40 in the form $n! = \sqrt{2\pi n}\,(n/e)^ne^{\mu(n)}$ (Corollary on the bounds for $n!$) applied to $(2n)!$ and to $n!$,
$$\binom{2n}{n} = \frac{\sqrt{4\pi n}\,(2n/e)^{2n}}{2\pi n\,(n/e)^{2n}}\,e^{\mu(2n) - 2\mu(n)} = \frac{4^n}{\sqrt{\pi n}}\,e^{\mu(2n) - 2\mu(n)}.$$
The bounds $\frac1{12x} - \frac1{360x^3} \le \mu(x) \le \frac1{12x}$ give $\mu(2n) - 2\mu(n) \le \frac1{24n} - \frac1{6n} + \frac{1}{180n^3} = -\frac1{8n} + \frac1{180n^3}$ and $\mu(2n) - 2\mu(n) \ge \frac1{24n} - \frac1{2880n^3} - \frac1{6n} = -\frac1{8n} - \frac1{2880n^3}$. The last assertion follows since $e^{y} = 1 + y + O(y^2)$. $\square$

The Catalan numbers differ from the central coefficients only by the factor $\frac1{n+1}$.

*Proof.* Divide by $n + 1$: $\frac1{n+1} = \frac1n\cdot\frac{n}{n+1}$ and $\frac n{n+1} = 1 - \frac1n + O(n^{-2})$. Combined with the factor $1 - \frac1{8n} + O(n^{-2})$ of the theorem, the product is $1 - \frac9{8n} + O(n^{-2})$. $\square$

The elementary bounds come from the binomial theorem applied to $(\alpha + (1 - \alpha))^n$ with $\alpha = k/n$. The terms of the expansion sum to $1$, and the term with $j = k$ is the largest, so it lies between $\frac1{n+1}$ and $1$ and is the binomial coefficient up to the factor $2^{-nH(\alpha)}$.

*Proof.* For $0 < \alpha < 1$ the numbers $t_j = \binom nj\alpha^j(1-\alpha)^{n-j}$ for $0 \le j \le n$ sum to $(\alpha + 1 - \alpha)^n = 1$. Their ratio is $t_{j+1}/t_j = \frac{(n-j)\alpha}{(j+1)(1-\alpha)}$. Here $(n-j)\alpha - (j+1)(1-\alpha) = n\alpha - j - 1 + \alpha = k - j - (1 - \alpha)$, which is positive for $j \le k - 1$ and negative for $j \ge k$. So $t_j$ increases up to $j = k$ and decreases afterwards: $t_k$ is the largest of $n+1$ numbers that sum to $1$. Hence $\frac1{n+1} \le t_k \le 1$. Now $t_k = \binom nk\alpha^{k}(1-\alpha)^{n-k}$ and $\alpha^{k}(1-\alpha)^{n-k} = \bigl(\alpha^\alpha(1-\alpha)^{1-\alpha}\bigr)^n = 2^{-nH(\alpha)}$, so $\binom nk = t_k2^{nH(\alpha)}$, which gives both bounds. The cases $k = 0$ and $k = n$ are trivial.

For the sum, let $\alpha \le \frac12$, so that $\alpha/(1-\alpha) \le 1$. For $j \le k$, $\alpha^j(1-\alpha)^{n-j} = \alpha^k(1-\alpha)^{n-k}\bigl(\frac{1-\alpha}{\alpha}\bigr)^{k-j} \ge \alpha^k(1-\alpha)^{n-k}$. Hence $1 \ge \sum_{j \le k}t_j \ge \alpha^k(1-\alpha)^{n-k}\sum_{j\le k}\binom nj = 2^{-nH(\alpha)}\sum_{j \le k}\binom nj$. $\square$

For a proportional lower index the same collapse of leading terms happens as for the central coefficient, but now three factorials of different sizes appear, and the remainders $\mu(k)$ and $\mu(n-k)$ are the ones that limit the accuracy.

*Proof.* By the Corollary on the bounds for $n!$, $n! = \sqrt{2\pi n}\,(n/e)^ne^{\mu(n)}$, so for $1 \le k \le n-1$
$$\binom nk = \sqrt{\frac{n}{2\pi k(n-k)}}\cdot\frac{n^n}{k^k(n-k)^{n-k}}\,e^{\mu(n) - \mu(k) - \mu(n-k)}.$$
The powers of $e$ cancel since $n = k + (n-k)$. Next $\frac{n^n}{k^k(n-k)^{n-k}} = \alpha^{-k}(1-\alpha)^{-(n-k)} = 2^{nH(\alpha)}$, as in the previous proof. So the formula holds with $\delta = \mu(n) - \mu(k) - \mu(n-k)$. Since $\mu$ is positive and $\mu(x) \le \frac1{12x}$, it follows that $\delta < \mu(n) \le \frac1{12n}$ and $\delta > -\mu(k) - \mu(n-k) \ge -\frac1{12k} - \frac1{12(n-k)}$. The last form uses $\frac{n}{k(n-k)} = \frac1{n\alpha(1-\alpha)}$. Only integer arguments occur, and $\mu(m) \ge \frac1{12m} - \frac1{360m^3} > 0$ for $m \ge 1$ by Theorem P5.4.40. $\square$

The half integer values come from duplication, and the negative ones from reflection.

*Proof.* The duplication formula at $x = n \ge 1$ reads $\Gamma(n)\Gamma(n+\frac12) = 2^{1-2n}\sqrt\pi\,\Gamma(2n)$. Insert $\Gamma(n) = (n-1)!$ and $\Gamma(2n) = (2n-1)!$: $\Gamma(n+\frac12) = 2^{1-2n}\sqrt\pi\,\frac{(2n-1)!}{(n-1)!} = \sqrt\pi\,\frac{(2n)!}{4^nn!}$, since $(2n-1)! = (2n)!/(2n)$ and $(n-1)! = n!/n$. The case $n = 0$ is $\Gamma(\frac12) = \sqrt\pi$. Also $(2n)! = 2^nn!\cdot1\cdot3\cdots(2n-1)$, which gives the product form. For negative arguments use the reflection formula (all non-integers, Theorem P5.4.28) at $x = n + \frac12$: $\Gamma(n + \frac12)\Gamma(\frac12 - n) = \pi/\sin(\pi n + \frac\pi2) = (-1)^n\pi$. Hence $\Gamma(\frac12 - n) = (-1)^n\pi/\Gamma(n + \frac12) = (-1)^n\pi\,\frac{4^nn!}{\sqrt\pi\,(2n)!}$. Finally $\binom{2n}{n} = \frac{(2n)!}{n!^2} = \frac{4^n\Gamma(n+\frac12)}{\sqrt\pi\,n!}$. $\square$

The bounds of the ratio theorem need only log-convexity, which sandwiches $\Gamma(x+\frac12)$ between neighbours; the expansion needs Stirling's formula.

*Proof.* Bounds: log-convexity (Lemma P5.4.7) with $\lambda = \frac12$ at the points $x$ and $x+1$ gives $\Gamma(x+\frac12)^2 \le \Gamma(x)\Gamma(x+1) = x\Gamma(x)^2$, hence $\Gamma(x+\frac12)/\Gamma(x) \le \sqrt x$. The same lemma at $x + \frac12$ and $x + \frac32$ gives $\Gamma(x+1)^2 \le \Gamma(x+\frac12)\Gamma(x+\frac32) = (x+\frac12)\Gamma(x+\frac12)^2$. With $\Gamma(x+1) = x\Gamma(x)$ this reads $x^2\Gamma(x)^2 \le (x+\frac12)\Gamma(x+\frac12)^2$, that is $\Gamma(x+\frac12)/\Gamma(x) \ge x/\sqrt{x+\frac12}$.

Expansion: by the Definition of $\mu$, the $\frac12\ln2\pi$ cancels in the difference, and
$$\ln\frac{\Gamma(x+\frac12)}{\Gamma(x)} = x\ln\Bigl(x + \frac12\Bigr) - \Bigl(x + \frac12\Bigr) - \Bigl(x - \frac12\Bigr)\ln x + x + \mu\bigl(x+\tfrac12\bigr) - \mu(x) = \frac12\ln x + \Bigl[x\ln\Bigl(1 + \frac1{2x}\Bigr) - \frac12\Bigr] + \mu\bigl(x+\tfrac12\bigr) - \mu(x).$$
With $\ln(1 + u) = u - \frac{u^2}2 + \frac{u^3}3 + O(u^4)$ at $u = \frac1{2x}$, the bracket is $-\frac1{8x} + \frac1{24x^2} + O(x^{-3})$. By Theorem P5.4.40, $\mu(x) = \frac1{12x} + O(x^{-3})$, so $\mu(x+\frac12) - \mu(x) = \frac1{12}\bigl(\frac1{x + 1/2} - \frac1x\bigr) + O(x^{-3}) = -\frac1{24x^2} + O(x^{-3})$. The terms in $x^{-2}$ cancel and
$$\ln\frac{\Gamma(x+\frac12)}{\Gamma(x)} = \frac12\ln x - \frac1{8x} + O(x^{-3}).$$
Exponentiate: $e^{-1/(8x) + O(x^{-3})} = 1 - \frac1{8x} + \frac1{128x^2} + O(x^{-3})$. $\square$

### Examples

**Example P5.4.75 (the number of digits of $1000!$).** The number of decimal digits of $N$ is $\lfloor\log_{10}N\rfloor + 1$, so a value of $\log_{10}1000!$ with a known error settles it. With $\ln 1000! = 1000.5\ln 1000 - 1000 + \frac12\ln 2\pi + \mu(1000)$ and $\mu(1000)$ between $8.33333\cdot10^{-5} - 2.8\cdot10^{-12}$ and $8.33333\cdot10^{-5}$, one gets $\log_{10}1000! = 2567.6046$ with an error below $10^{-9}$ (the value is $2567.60464422$). So $1000!$ has $2568$ digits and begins with $10^{0.60464} = 4.0239$, that is $1000! = 4.0239\ldots\times10^{2567}$.

**Example P5.4.76 (a comparison of methods).** Estimate $\binom{40}{20}$ in three ways. The elementary bounds give $\frac{2^{40}}{41} = 2.68\cdot10^{10}$ and $2^{40} = 1.0995\cdot10^{12}$, which differ by a factor of $41$. The central theorem with $n = 20$ gives $1.378464\cdot10^{11} \le \binom{40}{20} \le 1.378465\cdot10^{11}$, and indeed $\binom{40}{20} = 137846528820$. The one-term estimate $4^{20}/\sqrt{20\pi} = 1.3871\cdot10^{11}$ is in between in accuracy, with error $0.6\%$. So the elementary bounds settle no digit at all, the one-term estimate gets about two, and the bounds of the central theorem get six.

**Example P5.4.77 (an unbalanced binomial coefficient).** The correction $\delta$ matters most when $k$ is small, because $\mu(k)$ is then largest. For $\binom{50}{5} = 2118760$ the theorem with $\alpha = 0.1$ gives the main term $\frac{2^{50H(0.1)}}{\sqrt{2\pi\cdot50\cdot0.09}} = \frac{2^{23.4498}}{5.3174}$. Here $2^{23.4498} = 1.1450\cdot10^7$ and the main term is $2.1547\cdot10^6$, high by $1.7\%$ because $k = 5$ is small and $\delta \approx -\frac1{12\cdot5} = -0.0167$ is not negligible. The bounds $-\frac1{12}(\frac15 + \frac1{45}) = -0.0185$ and $\frac1{600}$ for $\delta$ enclose the actual $\delta = \ln(2118760/2154720) = -0.0168$. At $k = 0$ the formula has no meaning, since $\sqrt{n/(2\pi k(n-k))}$ is infinite, which is why the theorem starts at $k = 1$.

### Exercises

Exercise 1 tests the central binomial bounds, and Exercises 2 and 3 the entropy bounds; Exercises 4 and 5 sharpen the central binomial coefficient and the Catalan numbers. Exercises 6 to 8 apply the formulas to a random walk, a volume and a factorial, and Exercises 9 and 10 extend the theorems to a shifted argument and to several parts.

1. [M15] Use the bounds of the central binomial theorem to find the number of digits of $\binom{200}{100}$ and as many of its leading digits as the bounds determine.
2. [M20] Show from the elementary entropy bounds that $\binom{n}{\lfloor n/2\rfloor} \ge 2^n/(n+1)$, and compare with $\binom{20}{10}$.
3. [M22] Prove that $\sum_{j \le k}\binom nj \le r^{-k}(1 + r)^n$ for every $r$ with $0 < r \le 1$. For $k = \alpha n$ with $0 < \alpha \le \frac12$, find the $r$ that makes the bound smallest, and show that it gives the bound $2^{nH(\alpha)}$ of the elementary entropy theorem. Use it to bound the fraction of subsets of $\{1, \dots, 100\}$ with at most $20$ elements.
4. [M24] Show from Lemma P5.4.7 that $\dfrac1{\sqrt{\pi(n+\frac12)}} \le \dfrac{1}{4^n}\dbinom{2n}{n} \le \dfrac{\sqrt{n+1}}{\sqrt\pi\,(n+\frac12)}$, and test at $n = 10$.
5. [M23] Find $C_n$ to the order $n^{-2}$ relative: show $C_n = \dfrac{4^n}{\sqrt\pi\,n^{3/2}}\Bigl(1 - \dfrac9{8n} + \dfrac{145}{128n^2} + O(n^{-3})\Bigr)$ and check at $n = 20$.
6. [M26] Show that $\binom{2n}{n} / 4^n$ is the probability that a random walk of $2n$ steps of $\pm1$ is at the origin at time $2n$. Use $\sum_{n=0}^N\binom{2n}{n}4^{-n} = (2N+1)\binom{2N}{N}4^{-N}$ (prove it by induction) to find the expected number of returns in the first $2N$ steps, to leading order, and compute it for $N = 100$.
7. [M25] The volume of the unit ball in $\mathbb R^n$ is $V_n = \pi^{n/2}/\Gamma(\frac n2 + 1)$ (Exercise 8 of Section 4.1). Show that $V_n \sim \dfrac{1}{\sqrt{\pi n}}\Bigl(\dfrac{2\pi e}{n}\Bigr)^{n/2}$, and compare for $n = 10$ and $n = 20$.
8. [M25] Find the number of digits of $2000!$ and its leading digit.
9. [M28] Prove that $\dfrac{\Gamma(x+a)}{\Gamma(x)} = x^a\Bigl(1 + \dfrac{a(a-1)}{2x} + O(x^{-2})\Bigr)$ for fixed real $a$, and check that $a = \frac12$ gives Theorem P5.4.72.
10. [M30] For $r \ge 2$ and $n = n_1 + \dots + n_r$ with all $n_i \ge 1$, show that the multinomial coefficient $\frac{n!}{n_1!\cdots n_r!}$ is at most $2^{nH(p_1, \dots, p_r)}$ with $p_i = n_i/n$ and $H(p_1, \dots, p_r) = -\sum p_i\log_2p_i$, by expanding $(p_1 + \dots + p_r)^n$. Test it for $n_1 = n_2 = n_3 = 4$.

### Lean

Mathlib has the central ingredient, $n!\sim\sqrt{2\pi n}(n/e)^n$, as `Stirling.factorial_isEquivalent_stirling`, and the project restates it as `TAOCP.S1_2_11.eq19_stirling`. The consequences of this section, namely the bounds for $\binom{2n}{n}$, the Catalan numbers, the entropy bounds and the ratio of gamma values, have no Lean statement, so the estimates of binomial coefficients of TAOCP 1.2.6 rest on the proofs above. The half-integer values follow from the duplication formula and $\Gamma(\frac12) = \sqrt\pi$, both in Mathlib, but no Lean theorem in the project states them in the closed form above.

### Notes and history

The use of the entropy function for binomial coefficients comes from information theory, and the bound for the tail sum is a case of the bound that Chernoff published in 1952; Exercise 3 gives it in his form. The estimate of the central binomial coefficient by Stirling's formula was known to de Moivre, who used it to approximate the binomial distribution by what is now called the normal curve. The Catalan numbers are named for Eugene Catalan, who counted bracketings in 1838; they had appeared earlier in the work of Euler on triangulations of polygons.
