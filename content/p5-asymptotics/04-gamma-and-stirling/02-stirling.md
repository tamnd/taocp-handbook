---
title: Stirling's series and the constant
follows: "1.2.11.2"
sources: [Knu97, GKP94, dBr81, GrKn90]
reads_with: [GKP94:9.6, dBr81:3.7, GrKn90:2.3]
requires: [P2, P3, P5.3, P5.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Stirling's series and the constant

### Statement

Theorem P5.3.44 already gave $\ln n!$ as a series in $1/n$, with the constant $\frac12\ln 2\pi$ found from the Wallis integrals. But that series lives on the integers, while the gamma function of Section 4.1 is defined for all real $x > 0$, and the estimates of the next section need $\Gamma$ at half integers and at $\frac n2$ as well as at $n$. The same Euler-Maclaurin argument, applied to $\ln(x + t)$ instead of $\ln t$, gives the series for every real $x > 0$ with the same kind of error bound, and the value $\Gamma(\frac12) = \sqrt\pi$ of Section 4.1 fixes the constant once more, now through the product of Wallis.

The deviation of $\ln\Gamma$ from its main part is the quantity to study, so it gets a name.

**Definition P5.4.34 (the Stirling remainder).** For $x > 0$ let $\mu(x) = \ln\Gamma(x) - \bigl(x - \tfrac12\bigr)\ln x + x - \tfrac12\ln 2\pi$. Then $\Gamma(x) = \sqrt{2\pi/x}\,(x/e)^x\,e^{\mu(x)}$.

**Example P5.4.35.** At $x = 1$ the definition can be evaluated by hand: $\mu(1) = \ln\Gamma(1) - 0 + 1 - \frac12\ln 2\pi = 1 - 0.9189385 = 0.0810615$. So $\Gamma(1) = 1 = \sqrt{2\pi}\,e^{-1}e^{0.0810615}$.

**Example P5.4.36.** $\mu(10) = 0.0083306$, which is close to $\frac1{12\cdot 10} = 0.0083333$. Already at $x = 10$, $\mu(x)$ is within $0.04\%$ of $\frac1{12x}$, and the theorem below says that $\mu(x) \approx \frac1{12x}$ in general.

That theorem needs the constant $\frac12\ln 2\pi$ first. Gauss's limit formula gives the value at $\frac12$ from which the constant follows, and the same value gives the Wallis product.

**Theorem P5.4.37 (Wallis' product).** $\displaystyle\frac\pi2 = \prod_{k=1}^{\infty}\frac{(2k)^2}{(2k-1)(2k+1)} = \frac21\cdot\frac23\cdot\frac43\cdot\frac45\cdot\frac65\cdot\frac67\cdots$. For the partial product $W_n$ of the first $n$ factors, $W_n = \dfrac{4^n(n!)^2(2n+1)}{((2n+1)!!)^2}$, where $(2n+1)!! = 1\cdot3\cdot5\cdots(2n+1)$.

Node: none · Lean: `Real.tendsto_prod_pi_div_two`, from Mathlib

**Example P5.4.38.** $W_1 = \frac43$, $W_2 = \frac43\cdot\frac{16}{15} = \frac{64}{45}$, and $W_{10} = 1.5338519$, $W_{100} = 1.5668937$, $W_{1000} = 1.5704039$, against $\frac\pi2 = 1.5707963$. The differences $0.0369$, $0.00390$ and $0.000392$ approach $\frac{\pi}{8n}$ for large $n$.

**Example P5.4.39.** Each factor $\frac{(2k)^2}{(2k)^2 - 1}$ exceeds $1$, so $W_n$ increases with $n$ and therefore $W_n < \frac\pi2$ for every $n$. So $\pi > 2W_n$ gives rational lower bounds for $\pi$, for instance $\pi > 2W_{10} = 3.0677$ and $\pi > 2W_{1000} = 3.14081$, and the convergence is slow.

The next theorem is the main result of the section. It says how large the error is when Stirling's series is cut off, and not only that the error is small: the error has the sign of the first term omitted and is smaller than it.

**Theorem P5.4.40 (Stirling's series for $\Gamma$).** For real $x > 0$ and integer $m \ge 1$,
$$\ln\Gamma(x) = \Bigl(x - \frac12\Bigr)\ln x - x + \frac12\ln 2\pi + \sum_{j=1}^{m}\frac{B_{2j}}{2j(2j-1)\,x^{2j-1}} + E_m(x),$$
where $E_m(x) = \theta\,\dfrac{B_{2m+2}}{(2m+2)(2m+1)\,x^{2m+1}}$ with some $\theta \in [0, 1]$ that depends on $m$ and $x$. In words, the error has the sign of the first omitted term and is smaller than it in absolute value. In particular
$$\frac1{12x} - \frac1{360x^3} \le \mu(x) \le \frac1{12x}\qquad (x > 0).$$

Node: none · Lean: not yet stated

**Example P5.4.41.** For $x = 3$, $\mu(3) = 0.0276779$ and the partial sums of the series with $m = 1, 2, 3, 4$ terms leave the errors $-9.985\cdot10^{-5}$, $3.029\cdot10^{-6}$, $-2.375\cdot10^{-7}$ and $3.468\cdot10^{-8}$. The first omitted terms are $-1.0288\cdot10^{-4}$, $3.266\cdot10^{-6}$, $-2.722\cdot10^{-7}$ and $4.277\cdot10^{-8}$. Each error has the sign of its omitted term and is smaller, with $\theta = 0.971$, $0.927$, $0.873$ and $0.811$.

**Example P5.4.42.** At $x = 1$ the inequality for $\mu$ reads $0.080556 \le \mu(1) \le 0.083333$, and $\mu(1) = 0.081061$. At $x = \frac12$ it reads $0.14444 \le \mu(\frac12) \le 0.16667$, and $\mu(\frac12) = 0.15343$, so the bounds hold on the whole half line, not only for large $x$.

Exponentiating the inequality turns it into the form that is used to estimate factorials.

**Corollary P5.4.43 (bounds for $n!$).** For $n \ge 1$,
$$\sqrt{2\pi n}\,\Bigl(\frac ne\Bigr)^n\,e^{1/(12n) - 1/(360n^3)} \le n! \le \sqrt{2\pi n}\,\Bigl(\frac ne\Bigr)^n\,e^{1/(12n)}.$$
Hence $n!/\bigl(\sqrt{2\pi n}\,(n/e)^n\bigr) \to 1$, and the relative error of the leading term $\sqrt{2\pi n}\,(n/e)^n$ is between $\frac1{12n} - \frac1{360n^3}$ and $e^{1/(12n)} - 1$.

Node: none · Lean: not yet stated

**Example P5.4.44.** The relative error of $\sqrt{2\pi n}\,(n/e)^n$ is $8.44\%$ for $n = 1$, $1.68\%$ for $n = 5$, $0.837\%$ for $n = 10$, $0.418\%$ for $n = 20$ and $0.0834\%$ for $n = 100$. Multiplying by the factor $1 + \frac1{12n}$ lowers these to $0.102\%$, $0.0115\%$, $0.00318\%$, $0.000831\%$ and $0.0000344\%$. The error of the leading term falls like $1/n$ and that of the corrected term like $1/n^2$.

**Example P5.4.45.** The corollary at $n = 10$: $3598695.62 \cdot e^{1/120 - 1/360000} = 3628799.97$ and $3598695.62\cdot e^{1/120} = 3628810.05$ enclose $10! = 3628800$. The interval has a relative width of $2.8\cdot10^{-6}$, and $10!$ lies very near its lower end.

Often the series for $\Gamma$ itself is wanted, not for its logarithm, and exponentiating the series for $\ln\Gamma$ gives it.

**Theorem P5.4.46 (the series for $\Gamma$).** As $x \to \infty$,
$$\Gamma(x) = \sqrt{\frac{2\pi}{x}}\Bigl(\frac xe\Bigr)^x\Bigl(1 + \frac1{12x} + \frac1{288x^2} - \frac{139}{51840x^3} - \frac{571}{2488320x^4} + O\bigl(x^{-5}\bigr)\Bigr).$$

Node: none · Lean: not yet stated

**Example P5.4.47.** At $x = 10.5$, $\Gamma(10.5) = 1133278.38895$. The leading term is $1124322.40$, with relative error $0.797\%$. Adding $\frac1{12x}$, $\frac1{288x^2}$, $-\frac{139}{51840x^3}$ and $-\frac{571}{2488320x^4}$ in turn gives $1133245.60$, $1133281.01$, $1133278.40$ and $1133278.38$, with relative errors $2.9\cdot10^{-5}$, $-2.3\cdot10^{-6}$, $-1.3\cdot10^{-8}$ and $6.1\cdot10^{-9}$. So four corrections give $\Gamma(10.5)$ to eight significant digits from a formula with no sum or integral in it.

**Example P5.4.48.** The same exponentiation gives the next coefficient, $\frac{163879}{209018880} = 0.00078\ldots$ of $x^{-5}$. The coefficients are small at first and do not stay small: the series is divergent, like the series of the exponent.

More terms do not always help. None of the Stirling series converges, but the terms first decrease and then grow, and the turning point fixes the best accuracy that a truncation can give.

**Theorem P5.4.49 (divergence).** For each $x > 0$ the terms $u_j = \dfrac{|B_{2j}|}{2j(2j-1)x^{2j-1}}$ of the series tend to $\infty$ as $j \to \infty$, so the series diverges. They decrease, $u_{j+1} < u_j$, whenever $2j(2j-1) \le (2\pi x)^2$, and they increase whenever $2j(2j-1) > \zeta(2)(2\pi x)^2$. The smallest term has index about $\pi x$ and size about $\dfrac{e^{-2\pi x}}{\pi\sqrt x}$.

Node: none · Lean: not yet stated

**Example P5.4.50.** For $x = 3$ the smallest term is $u_{10} = 1.198\cdot10^{-9}$, against the estimate $e^{-6\pi}/(\pi\sqrt3) = 1.197\cdot10^{-9}$, and the sum of the first ten terms has the error $-6.09\cdot10^{-10}$. For $x = 10$ the smallest term is $u_{32} = 5.19\cdot10^{-29}$, and the estimate gives $5.19\cdot10^{-29}$. So at $x = 10$ the best truncation gives $\ln\Gamma(10) = 12.80\ldots$ with an error near $2.6\cdot10^{-29}$, about half the smallest term, that is to some $28$ decimal places.

**Example P5.4.51.** For $x = 5$ the smallest term is $u_{16} = 3.27\cdot10^{-15}$, with the estimate $3.23\cdot10^{-15}$. The index $\pi x = 15.7$ is within one of the true one.

### Proof

The proof of Wallis' product is the quickest, because Gauss's formula at $x = \frac12$ is the product in disguise.

*Proof.* The factors satisfy $\prod_{k=1}^n(2k)^2 = 4^n(n!)^2$ and $\prod_{k=1}^n(2k-1)(2k+1) = (2n-1)!!\,(2n+1)!! = (2n+1)!!^2/(2n+1)$, which gives the formula for $W_n$. The Gauss limit formula at $x = \frac12$ reads
$$P_n(\tfrac12) = \frac{n!\sqrt n}{\frac12\cdot\frac32\cdots(n+\frac12)} = \frac{n!\sqrt n\,2^{n+1}}{(2n+1)!!},\qquad P_n(\tfrac12)^2 = \frac{4n\,4^{n}(n!)^2}{((2n+1)!!)^2} = W_n\,\frac{4n}{2n+1}.$$
By Theorem P5.4.10 and the value $\Gamma(\frac12) = \sqrt\pi$ (Theorem P5.4.19), $P_n(\frac12)^2 \to \pi$. Since $\frac{4n}{2n+1} \to 2$, $W_n \to \frac\pi2$. $\square$

The proof of the series has three parts: Euler-Maclaurin summation for $\ln(x + t)$ on a finite interval, the limit formula of Gauss to bring in $\Gamma$, and Wallis' product to find the constant. The sum is taken from $0$ and its remainder is kept as a whole, so the only unknown constant is the $\sigma$ that $\ln N!$ brings in, and Wallis' product determines it. The proof first gets the series with $\sigma$ in place of $\frac12\ln2\pi$, then bounds the error, and last finds $\sigma$.

*Proof.* Fix $x > 0$ and put $f(t) = \ln(x+t)$ on $[0, \infty)$. Its derivatives are $f^{(k)}(t) = (-1)^{k-1}(k-1)!\,(x+t)^{-k}$. For an integer $N$, Theorem P5.3.24 with $p = 2m$ gives
$$\sum_{k=0}^{N}\ln(x+k) = \int_0^N\ln(x+t)\,dt + \frac{\ln x + \ln(x+N)}{2} + \sum_{j=1}^m\frac{B_{2j}}{2j(2j-1)}\Bigl[(x+N)^{1-2j} - x^{1-2j}\Bigr] + R_{2m}[0, N],$$
because $\frac{B_{2j}}{(2j)!}f^{(2j-1)}(t) = \frac{B_{2j}}{2j(2j-1)}(x+t)^{1-2j}$. Here $\int_0^N\ln(x+t)\,dt = (x+N)\ln(x+N) - N - x\ln x$.

The limit formula of Theorem P5.4.10 gives $\ln\Gamma(x) = \lim_N\bigl[\ln N! + x\ln N - \sum_{k=0}^N\ln(x+k)\bigr]$. For the factorial use Theorem P5.3.44: its proof shows that there is a number $\sigma$ with $\ln N! = (N + \frac12)\ln N - N + \sigma + o(1)$. Insert both and collect the terms with $N$:
$$\ln N! + x\ln N - \sum_{k=0}^N\ln(x+k) = \sigma - \Bigl(N + x + \frac12\Bigr)\ln\Bigl(1 + \frac xN\Bigr) + \Bigl(x - \frac12\Bigr)\ln x + \sum_{j=1}^m\frac{B_{2j}\bigl(x^{1-2j} - (x+N)^{1-2j}\bigr)}{2j(2j-1)} - R_{2m}[0, N] + o(1).$$
Indeed, the terms in $\ln(x+N)$ are $-(x+N)\ln(x+N) - \frac12\ln(x+N)$, and together with $(N + x + \frac12)\ln N$ they make $-(N+x+\frac12)\ln(1 + x/N)$; the terms $N$ and $-N$ cancel; and $x\ln x - \frac12\ln x$ is what remains. As $N \to \infty$ the logarithm term tends to $-x$ (since $\ln(1 + x/N) = x/N + O(N^{-2})$), the powers $(x+N)^{1-2j}$ tend to $0$, and $R_{2m}[0, N] \to R_{2m}[0, \infty)$, because
$$R_{2m}[0, N] = -\frac{1}{(2m)!}\int_0^N\bar B_{2m}(t)f^{(2m)}(t)\,dt,\qquad |f^{(2m)}(t)| = (2m-1)!\,(x+t)^{-2m}$$
is integrable on $[0, \infty)$ and $\bar B_{2m}$ is bounded (Theorem P5.3.16). Hence
$$\ln\Gamma(x) = \sigma - x + \Bigl(x - \frac12\Bigr)\ln x + \sum_{j=1}^m\frac{B_{2j}}{2j(2j-1)x^{2j-1}} + E_m(x),\qquad E_m(x) = -R_{2m}[0, \infty).$$

For the size of $E_m(x)$ the sign of the derivatives is what matters: $f^{(2m+2)}$ and $f^{(2m+4)}$ are both negative, so Theorem P5.3.27, item 3, applies with $s = -1$ and gives $R_{2m}[0, N] = \theta_N\,T_{m+1}[0, N]$ with $0 \le \theta_N \le 1$. As $N \to \infty$ the end term tends to $T = -\frac{B_{2m+2}}{(2m+2)!}f^{(2m+1)}(0) = -\frac{B_{2m+2}}{(2m+2)(2m+1)x^{2m+1}}$, which is not $0$ since $B_{2m+2} \ne 0$ (Theorem P5.3.16). So $\theta_N = R_{2m}[0, N]/T_{m+1}[0, N] \to R_{2m}[0, \infty)/T =: \theta \in [0, 1]$, and $E_m(x) = -\theta T = \theta\,\frac{B_{2m+2}}{(2m+2)(2m+1)x^{2m+1}}$. This is the bound of the theorem, once $\sigma$ is known to be $\frac12\ln 2\pi$.

It remains to find the constant, and the series cannot do it: at integers it restates $\ln N! = (N+\frac12)\ln N - N + \sigma + o(1)$. The new information is the value $\Gamma(\frac12) = \sqrt\pi$, which enters through the Gauss formula at $x = \frac12$. Put $A = e^\sigma$, so $N! = A\sqrt N\,(N/e)^N(1 + o(1))$. Then $(2N+1)! = (2N+1)\,A\sqrt{2N}\,(2N/e)^{2N}(1 + o(1))$, and in
$$\pi = \lim_{n}P_n(\tfrac12)^2 = \lim\frac{(n!)^4\,n\,2^{4n+2}}{((2n+1)!)^2}$$
(this is Wallis' product in the form $P_n(\frac12)^2 = W_n\cdot\frac{4n}{2n+1}$, rewritten by $(2n+1)!! = (2n+1)!/(2^nn!)$) the numerator is $A^4n^2(n/e)^{4n}\cdot n\,2^{4n+2}$ and the denominator is $(2n+1)^2A^2\,2n\,(2n/e)^{4n}$. Their ratio is $\dfrac{A^2\cdot 4\,n^3}{2n(2n+1)^2} \to \dfrac{A^2}{2}$. So $A^2 = 2\pi$ and $\sigma = \frac12\ln 2\pi$. $\square$

The bounds for $\mu$ are the case $m = 1$ of the theorem, and those for $n!$ follow from $n! = n\Gamma(n)$.

*Proof.* With $m = 1$ the sum is $\frac{B_2}{2x} = \frac1{12x}$ and $E_1(x) = \theta\frac{B_4}{12x^3} = -\frac{\theta}{360x^3}$. So $\mu(x) = \frac1{12x} - \frac{\theta}{360x^3}$ with $\theta \in [0, 1]$. For the corollary, $n! = n\Gamma(n)$ and $\ln n! = \ln n + (n - \frac12)\ln n - n + \frac12\ln 2\pi + \mu(n) = (n+\frac12)\ln n - n + \frac12\ln 2\pi + \mu(n)$. Exponentiate and use the bounds for $\mu(n)$. For the relative error: $e^{y} - 1 \ge y$, and the lower bound of the corollary gives $e^{1/(12n) - 1/(360n^3)} - 1 \ge \frac1{12n} - \frac1{360n^3}$. $\square$

The series for $\Gamma$ is an exponentiation, and the work is to collect the coefficients of the product of two exponentials.

*Proof.* By Theorem P5.4.40 with $m = 2$, $\mu(x) = \frac1{12x} - \frac1{360x^3} + O(x^{-5})$. Let $y = 1/x$ and exponentiate: $\exp\bigl(\frac y{12} - \frac{y^3}{360} + O(y^5)\bigr) = e^{y/12}\,e^{-y^3/360}\,\bigl(1 + O(y^5)\bigr)$. Now $e^{y/12} = 1 + \frac y{12} + \frac{y^2}{288} + \frac{y^3}{10368} + \frac{y^4}{497664} + O(y^5)$, since $12^2\cdot2 = 288$, $12^3\cdot6 = 10368$ and $12^4\cdot24 = 497664$, and $e^{-y^3/360} = 1 - \frac{y^3}{360} + O(y^6)$. The product has the coefficients $1$, $\frac1{12}$, $\frac1{288}$ for $y^0, y^1, y^2$; for $y^3$ it has $\frac1{10368} - \frac1{360} = \frac{5 - 144}{51840} = -\frac{139}{51840}$; and for $y^4$, $\frac1{497664} - \frac1{12\cdot360} = \frac{5 - 576}{2488320} = -\frac{571}{2488320}$. Since $\Gamma(x) = \sqrt{2\pi/x}\,(x/e)^xe^{\mu(x)}$, this is the claim. $\square$

For the divergence, compare $u_j$ with a lower bound whose growth is easy to see, then compare consecutive terms exactly to locate the minimum.

*Proof.* By Theorem P5.3.16, item 1, $|B_{2j}| \ge 2(2j)!/(2\pi)^{2j}$, so $u_j \ge 2\,(2j-2)!\,x\,/(2\pi x)^{2j}$. The ratio of consecutive lower bounds is $\frac{(2j)(2j-1)}{(2\pi x)^2}$, which grows without limit, so $u_j \to \infty$. The ratio of $u_{j+1}$ to $u_j$ is, by Theorem P5.3.13, $\frac{2j(2j-1)}{(2\pi x)^2}\cdot\frac{\zeta(2j+2)}{\zeta(2j)}$. The last factor is less than $1$, because $\zeta$ decreases, and it is more than $1/\zeta(2j) \ge 1/\zeta(2)$, because $\zeta(2j+2) > 1$. So the ratio is below $1$ when $2j(2j-1) \le (2\pi x)^2$ and above $1$ when $2j(2j-1) > \zeta(2)(2\pi x)^2$, which proves the two monotonicity claims; since the factor tends to $1$, the smallest term has $2j \approx 2\pi x$ when $x$ is large. For its size put $X = 2\pi x$ and use $u_j \approx 2x\,(X-2)!/X^{X}$ at $2j = X$. Stirling's formula gives $(X-2)! = X!/(X(X-1)) \approx \sqrt{2\pi X}\,(X/e)^X/X^2$, so $u_j \approx 2x\sqrt{2\pi X}\,e^{-X}/X^2 = e^{-2\pi x}/(\pi\sqrt x)$, because $2x\sqrt{2\pi\cdot 2\pi x}/(2\pi x)^2 = \frac{4\pi x\sqrt x}{4\pi^2x^2} = \frac{1}{\pi\sqrt x}$. $\square$

The size of the smallest term is an estimate, not a bound: the computation treats $\pi x$ as an integer and drops the factor $\zeta(2j)$. It is a good estimate all the same; at $x = 3, 4, 5, 10$ it is within $1.3\%$ of the true smallest term.

### Examples

**Example P5.4.52 (the digits of $100!$).** The series gives the number of digits of a factorial and its leading digits at once. Take the logarithm of $n!$ for $n = 100$ with Theorem P5.4.40: $\ln 100! = 100.5\ln 100 - 100 + \frac12\ln 2\pi + \frac1{1200} + E$. The leading terms give $\log_{10}100! = 157.969642$, and adding $\frac1{12n}$ gives $157.970004$; with one more term $-\frac1{360n^3}$ the value is $157.9700036547$, correct to the digits shown. So $100!$ has $158$ digits and begins with $10^{0.9700037} = 9.3326\ldots$, and indeed $100! = 9.3326\ldots\times10^{157}$.

**Example P5.4.53 (a small $n$).** The bounds are useful even at $n = 4$. The leading term is $\sqrt{8\pi}\,(4/e)^4 = 23.5062$ against $4! = 24$, a ratio of $1.021008$. The Corollary encloses the ratio between $e^{1/48 - 1/23040} = 1.0210075$ and $e^{1/48} = 1.0210519$, and the actual value lies inside, close to the lower end. So even at $n = 4$ the bounds fix the second digit after the decimal point of the error: the leading term is low by $2.1\%$, close to $\frac1{12n} = 2.08\%$.

### Exercises

Exercises 1 and 3 are drill with the Corollary, and Exercise 2 carries the series for $\Gamma$ one term further. Exercises 4 and 5 get the central binomial coefficient from Wallis' product alone. Exercises 6 and 7 lead further: they give a second proof, with no Bernoulli numbers, that $\mu$ is positive and decreasing. Exercise 8 finds how fast $(n!)^{1/n}$ grows, and Exercises 9 and 10 test Theorem P5.4.49 where it is weakest, at small $x$.

1. [10] Estimate $15!$ by $\sqrt{2\pi n}(n/e)^n(1 + \frac1{12n})$, and use the Corollary to bound the relative error of this estimate before comparing it with $15! = 1307674368000$.
2. [M22] Derive the coefficient of $x^{-5}$ in the series for $\Gamma$, and check that it is $\frac{163879}{209018880}$.
3. [M24] Find the smallest $n$ such that $\sqrt{2\pi n}\,(n/e)^n\,(1 + \frac1{12n})$ is within a relative error of $10^{-6}$ of $n!$, and the smallest $n$ for which the leading term alone is within $10^{-3}$.
4. [M20] Show that $W_n = \dfrac{16^n}{(2n+1)\binom{2n}{n}^2}$, and check it for $n = 3$.
5. [M22] Use Wallis' product to prove that $\binom{2n}{n} \sim 4^n/\sqrt{\pi n}$ without any use of Stirling's formula.
6. [M25] Show that $\mu(x) - \mu(x+1) = (x + \frac12)\ln(1 + \frac1x) - 1$, that this is positive, and deduce $\mu(x) = \sum_{k \ge 0}\bigl[(x+k+\frac12)\ln(1 + \frac1{x+k}) - 1\bigr]$. Evaluate the sum for $x = 1$ to $4$ digits.
7. [M26] Show that $\mu$ is decreasing and positive on $(0, \infty)$, and that $\mu(x) \to 0$.
8. [M25] Use Theorem P5.4.40 to prove that $(n!)^{1/n}\,e/n \to 1$ and find the next term of the expansion of $\ln\bigl((n!)^{1/n}\,e/n\bigr)$.
9. [M24] For $x = 1$ list the terms $u_1, \dots, u_6$ of the Stirling series, find the smallest, and find the error of the sum of the terms before it.
10. [M28] Find the smallest term and the error of the truncation before it for $x = 4$ and compare with $e^{-2\pi x}/(\pi\sqrt x)$.

### Lean

Mathlib has the leading term of Stirling's formula: `Stirling.tendsto_stirlingSeq_sqrt_pi` says that $n!/(\sqrt{2n}\,(n/e)^n)$ tends to $\sqrt\pi$, which is the statement $n! \sim \sqrt{2\pi n}\,(n/e)^n$ in the form used in the Lean library, and the project has the same statement as `TAOCP.S1_2_11.eq19_stirling`. The series with Bernoulli numbers, the bounds for $\mu$ and the extension to real $x$ have no Lean statement. Wallis' product is in Mathlib with the factors written as $\frac{2i+2}{2i+1}\cdot\frac{2i+2}{2i+3}$, and Mathlib uses it, as the proof above does, to find the constant $\sqrt\pi$ in its limit. What Lean does not have is any error bound: the inequality $\frac1{12x} - \frac1{360x^3} \le \mu(x) \le \frac1{12x}$ and everything in the next section that rests on it are proved here only on paper.

### Notes and history

De Moivre found the series for $\ln n!$ with an unknown constant, and Stirling identified the constant $\sqrt{2\pi}$ in 1730 by means of Wallis' product. The coefficients are Bernoulli numbers because of Euler's summation formula. Binet gave the integral $\mu(x) = \int_0^\infty\bigl(\frac12 - \frac1t + \frac1{e^t - 1}\bigr)\frac{e^{-xt}}{t}\,dt$ in the nineteenth century, and Robbins proved $\frac1{12n+1} < \mu(n) < \frac1{12n}$ for the integers in 1955.
