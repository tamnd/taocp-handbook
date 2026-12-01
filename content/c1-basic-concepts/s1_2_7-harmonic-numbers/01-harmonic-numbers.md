---
title: Harmonic numbers and sums that contain them
follows: "1.2.7"
nodes: [TAJ5CTXKS5, TA4XT2XDNS, TA3ZGC66Y9, TAAAPCGY2W, TASEC18JZ4, TARHF9ZQ4W, TABN8N7259, TA398RK35R, TAF82ZCVZC, TAYWT10542, TA179D7MH2]
sources: []
reads_with: []
requires: [P1, P2, C1.1.2.3, C1.1.2.6]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Harmonic numbers and sums that contain them

### Overview

Section 1.2.7 of TAOCP names one sum, the harmonic number $H_n = 1 + \frac12 + \cdots + \frac1n$, and collects what a reader of the later chapters needs about it. The section shows that $H_n$ grows without bound but very slowly, and it gives the asymptotic series $H_n = \ln n + \gamma + \frac1{2n} - \cdots$. It defines the harmonic numbers of order $r$, $H_n^{(r)}$, which stay bounded for $r > 1$, and it quotes Euler's values of their limit $\zeta(r)$ at even $r$. Then it turns to sums that have $H_k$ as a factor. Three of them are done: $\sum H_k$, the sum with binomial weights $\binom km H_k$ by summation by parts, and the sum $\sum \binom nk x^k H_k$, which ends in Theorem 1.2.7A. The section uses the sums and the binomial coefficients of Sections 1.2.3 and 1.2.6. It points forward to Section 1.2.9, which gives the series of the logarithm, and to Section 1.2.11.2, which proves the asymptotic series.

### The ideas

**The sum grows like a logarithm.** Each new term of $H_n$ is smaller than the one before, so it is easy to believe that the sum levels off. It does not. The terms from $1/(2^m + 1)$ to $1/2^{m+1}$ are $2^m$ numbers, and each is at least $1/2^{m+1}$, so the block adds at least $\frac12$. The sum grows by $\frac12$ each time the index doubles. This is the behavior of a logarithm. The exact statement is eq. 1.2.7(3): $H_n$ is $\ln n$ plus a constant $\gamma$ plus a small correction that has an inverse power of $n$ in each term.

**Raising the exponent makes the sum converge.** If each term is $1/k^r$ with $r > 1$, then the sum stays below a fixed bound. The comparison with an integral shows this: the sum is less than $r/(r-1)$. The limit is the zeta function. At even $r$ the limit is a rational multiple of $\pi^r$, and the multiple comes from a Bernoulli number. The book quotes these values without proof. The C1 chapter proves them with the Fourier series of the Bernoulli polynomials.

**A sum with $H_k$ as a factor is done in two ways.** One way is to write $H_k$ as a sum, and to exchange the order of the two sums. This gives $\sum_{k \le n} H_k = (n+1)H_n - n$. The other way is summation by parts, the discrete form of integration by parts. It works when one factor of the term has a simple sum and the other has a simple difference. For $\binom km H_k$, the sum of $\binom km$ is a binomial coefficient, and the difference of $H_k$ is $1/(k+1)$. The result is eq. 1.2.7(9).

**A recursion in $n$ gives a closed form.** For the sum $S_n = \sum_k \binom nk x^k H_k$, the rule $\binom{n+1}{k} = \binom nk + \binom n{k-1}$ gives a first order recursion for $S_n$. Divide by $(x+1)^{n+1}$ and the recursion becomes a telescoping sum. The series of the logarithm turns the closed form into an approximation, and this is Theorem 1.2.7A.

C1 proves eq. 1.2.7(9) by induction on $n$ and gives the book's derivation by parts as a second proof. The book states the asymptotic series (3) and the values (6) of the zeta function without proof, and the proof is left to Section 1.2.11.2 and to the literature. C1 proves (6) in full, and it proves (3) from Euler's summation formula of Section 1.2.11.2.

### Definitions, results and proofs

**Definition C1.1.2.7.1 (the harmonic number, TAOCP eq. 1.2.7(1)).** For an integer $n \ge 0$, the harmonic number is the following sum, which is empty and equal to $0$ for $n = 0$:

$$H_n = \sum_{k=1}^{n} \frac1k = 1 + \frac12 + \frac13 + \cdots + \frac1n.$$

Node: TAJ5CTXKS5 · Lean: `TAOCP.S1_2_7.eq1`

*Explanation.* The number $H_n$ is rational. It is the partial sum of the harmonic series, and this is the reason for the name. It has the recursion $H_n = H_{n-1} + 1/n$ for $n \ge 1$, so the differences of $H_n$ are the simple numbers $1/n$. This is what makes the sums of Sections 1.2.7 and 1.2.9 work: $H_n$ is to $1/n$ what $n^2$ is to $2n - 1$. In the literature the number also appears as $\psi(n+1) + \gamma$, where $\psi$ is the logarithmic derivative of the gamma function. In Mathlib the number is `harmonic n`, of type `ℚ`, with `harmonic_zero` and `harmonic_succ`. The project defines $H_n^{(r)}$ as `TAOCP.harmonicPow r n`, and `TAOCP.harmonicPow_one` shows that it agrees with `harmonic n` at $r = 1$.

*Example.* The first values are

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| $H_n$ | $0$ | $1$ | $\frac32$ | $\frac{11}6$ | $\frac{25}{12}$ | $\frac{137}{60}$ | $\frac{49}{20}$ | $\frac{363}{140}$ | $\frac{761}{280}$ |

For $n = 10$ the value is $H_{10} = 7381/2520 \approx 2.928968$. Note that the denominator of $H_6$ is $20$, not $60$, because $\frac{137}{60} + \frac16 = \frac{147}{60} = \frac{49}{20}$. The fractions are reduced.

*Proof of the recursion.* A sum over $1 \le k \le n$ is the sum over $1 \le k \le n-1$ plus the term $k = n$. This gives $H_n = H_{n-1} + 1/n$. By induction on $n$, the denominator of $H_n$ divides the least common multiple of $1, \ldots, n$, since each new term adds a fraction with denominator $n$. $\square$

**Theorem C1.1.2.7.2 (a lower bound at the powers of 2, TAOCP eq. 1.2.7(2)).** For each integer $m \ge 0$ the bound below holds. Consequently $H_n$ is not bounded: for each real $N$ there is an $n$ with $H_n > N$.

$$H_{2^m} \ge 1 + \frac m2.$$

Node: TA4XT2XDNS · Lean: `TAOCP.S1_2_7.eq2`

*Explanation.* The theorem says that the harmonic series diverges, and it gives a number: after $2^m$ terms the sum is at least $1 + m/2$. The bound is weak. The true value of $H_{2^m}$ is about $m \ln 2 + 0.577$, which is $0.69 m$ and not $0.5 m$. The bound has the right kind of growth, and this is why it is the first estimate of the section. The argument of the proof also gives an upper bound $H_{2^m} \le 1 + m$ (exercise 1.2.7-2), so $H_{2^m}$ lies between $1 + m/2$ and $1 + m$.

*Example.* The exact values and the bounds for $m = 0, \ldots, 6$:

| $m$ | $2^m$ | $H_{2^m}$ | $1 + m/2$ | $1 + m$ |
|---|---|---|---|---|
| 0 | 1 | 1 | 1 | 1 |
| 1 | 2 | 1.5 | 1.5 | 2 |
| 2 | 4 | 2.0833 | 2 | 3 |
| 3 | 8 | 2.7179 | 2.5 | 4 |
| 4 | 16 | 3.3807 | 3 | 5 |
| 5 | 32 | 4.0585 | 3.5 | 6 |
| 6 | 64 | 4.7439 | 4 | 7 |

The bound is exact at $m = 0$ and $m = 1$. The first $n$ with $H_n > 3$ is $n = 11$, and the first $n$ with $H_n > 4$ is $n = 31$. The first $n$ with $H_n > 10$ is $n = 12367$. So a sum that exceeds $10$ needs more than twelve thousand terms. The bound of the theorem guarantees only $n \le 2^{19} = 524288$ for this case, since $1 + 19/2 > 10$.

*Proof.* The proof is by induction on $m$. For $m = 0$ the claim is $H_1 = 1 \ge 1$. Let $m \ge 0$ and suppose that $H_{2^m} \ge 1 + m/2$. The difference of two harmonic numbers is a sum of terms:

$$H_{2^{m+1}} - H_{2^m} = \sum_{j = 2^m + 1}^{2^{m+1}} \frac1j.$$

This sum has $2^{m+1} - 2^m = 2^m$ terms. Each term has $j \le 2^{m+1}$, so $1/j \ge 1/2^{m+1}$. Hence the sum is at least $2^m / 2^{m+1} = \frac12$. So $H_{2^{m+1}} \ge H_{2^m} + \frac12 \ge 1 + (m+1)/2$. This is the claim for $m + 1$.

For the second part, let $N$ be real. Choose an integer $m \ge 0$ with $m \ge 2N$. Then $H_{2^m} \ge 1 + m/2 > N$. $\square$

**Theorem C1.1.2.7.3 (the asymptotic series of $H_n$, TAOCP eq. 1.2.7(3)).** Let $\gamma = \lim_{n \to \infty} (H_n - \ln n) = 0.5772156649\ldots$ be Euler's constant. For each integer $n \ge 1$,

$$H_n = \ln n + \gamma + \frac1{2n} - \frac1{12n^2} + \frac1{120n^4} - \epsilon, \qquad 0 < \epsilon < \frac1{252n^6}.$$

Node: TA3ZGC66Y9 · Lean: `TAOCP.S1_2_7.eq3_tendsto`, `TAOCP.S1_2_7.eq3_lower`, `TAOCP.S1_2_7.eq3_upper` (partial)

*Explanation.* This is the main tool for the size of $H_n$. The first two terms, $\ln n + \gamma$, are the main part. The next terms are corrections that get small fast. The series is asymptotic and does not converge as an infinite series: the terms $B_{2k}/(2k\, n^{2k})$ have Bernoulli numbers in the numerator, and these grow faster than any geometric sequence. For a fixed $n$, the error of the finite sum is less than the first term that is left out, and this is the reason for the bound on $\epsilon$. The statement in the book is the case of three correction terms. The book proves the series in Section 1.2.11.2, where Euler's summation formula gives the general form (eq. 1.2.11.2(16)). The existence of $\gamma$ is a theorem in its own right, and C1 proves it first. In Mathlib the constant is `Real.eulerMascheroniConstant`, and `Real.tendsto_harmonic_sub_log` is the statement that $H_n - \ln n$ tends to it.

*Example.* Take $n = 10$. With $\ln 10 = 2.302585093\ldots$ and $\gamma = 0.577215665\ldots$,

$$\ln 10 + \gamma + \frac1{20} - \frac1{1200} + \frac1{1200000} = 2.928968257\,89\ldots$$

The exact value is $H_{10} = 2.928968253\,96\ldots$. The difference is $\epsilon = 3.9273 \times 10^{-9}$, and the bound is $1/(252 \cdot 10^6) = 3.9683 \times 10^{-9}$. So $0 < \epsilon < 1/(252 n^6)$ holds, and the bound is sharp to $1\%$. For $n = 100$, $H_{100} = 5.187377517\,64\ldots$, $\epsilon = 3.96784 \times 10^{-15}$ and the bound is $3.96825 \times 10^{-15}$. For $n = 1$ the series gives $1.0022157 - \epsilon$ with $\epsilon = 0.0022157 < 1/252 = 0.0039683$, so the theorem is true even for $n = 1$.

*Proof.* First, the constant exists. Let $a_n = H_n - \ln n$. Then

$$a_n - a_{n+1} = \ln\Bigl(1 + \frac1n\Bigr) - \frac1{n+1}.$$

The function $\ln(1 + 1/n) = \int_n^{n+1} dx/x$ is the integral of a decreasing function over an interval of length $1$, so it is larger than $1/(n+1)$, the value at the right end. Hence $a_n - a_{n+1} > 0$, and $(a_n)$ decreases. For the same reason, $\ln(1 + 1/k) < 1/k$ for each $k$, so $\ln(n + 1) = \sum_{k=1}^{n} \ln(1 + 1/k) < H_n$. Thus $a_n > \ln(n+1) - \ln n > 0$. A decreasing sequence that is bounded below has a limit, and the limit $\gamma$ satisfies $0 \le \gamma \le a_1 = 1$.

Second, the series. Euler's summation formula (eq. 1.2.11.2(10), proved in the C1 chapter on Section 1.2.11.2) applies to $f(x) = 1/x$ on $[1, n]$. Its derivatives are $f^{(j)}(x) = (-1)^j j!/x^{j+1}$, so the odd derivatives are $f^{(2k-1)}(x) = -(2k-1)!/x^{2k}$. The formula for the sum over $1 \le k < n$ has the integral $\int_1^n dx/x = \ln n$, then the term of $B_1 = -\frac12$, which is $B_1(f(n) - f(1)) = \frac12 - \frac1{2n}$, then for each $k$ the term of $B_{2k}$, which is

$$\frac{B_{2k}}{(2k)!}\bigl(f^{(2k-1)}(n) - f^{(2k-1)}(1)\bigr) = \frac{B_{2k}}{2k}\Bigl(1 - \frac1{n^{2k}}\Bigr),$$

and then a remainder $R_6(1, n)$, an integral of a Bernoulli function times $f^{(6)}$. Take the terms up to $k = 3$ and add $1/n$ to both sides to get $H_n$:

$$H_n = \ln n + \frac1{2n} - \sum_{k=1}^{3} \frac{B_{2k}}{2k\, n^{2k}} + \Bigl(\frac12 + \sum_{k=1}^{3}\frac{B_{2k}}{2k}\Bigr) + R_6(1, n).$$

With $B_2 = \frac16$, $B_4 = -\frac1{30}$ and $B_6 = \frac1{42}$, the three terms of the sum are $-\frac1{12n^2}$, $+\frac1{120n^4}$ and $-\frac1{252n^6}$. The function $f^{(6)}(x) = 720/x^7$ has a convergent integral to $\infty$, so $R_6(1, n) = R_6(1, \infty) - R_6(n, \infty)$ with a finite number $R_6(1, \infty)$. Collect all the terms that do not depend on $n$ into one constant $C$. Then

$$H_n = \ln n + C + \frac1{2n} - \frac1{12n^2} + \frac1{120n^4} - \frac1{252n^6} - R_6(n, \infty).$$

Since $R_6(n, \infty) \to 0$, $C = \lim (H_n - \ln n) = \gamma$. So the theorem holds with $\epsilon = \frac1{252n^6} + R_6(n, \infty)$. The remainder lemma of Section 1.2.11.2 (eq. 1.2.11.2(13)) applies with $m = 6$. Its condition is that $f^{(8)}$ and $f^{(10)}$ have the same sign, and $f^{(8)}(x) = 8!/x^9$ and $f^{(10)}(x) = 10!/x^{11}$ are both positive on $[n, \infty)$. It says that the remainder has the sign of the first term left out and is smaller than this term in absolute value. The first term left out is $-B_8/(8 n^8) = +1/(240 n^8)$ in the series for $H_n$. So $0 < -R_6(n, \infty) < 1/(240 n^8)$, which gives $0 < \epsilon < 1/(252 n^6)$ for each $n$ with $1/(240 n^8) \le 1/(252 n^6)$, that is for $n \ge 2$. For $n = 1$ the check is by arithmetic: $\gamma + \frac12 - \frac1{12} + \frac1{120} - H_1 = 0.5772157 + 0.5 - 0.0833333 + 0.0083333 - 1 = 0.0022157$, which lies between $0$ and $1/252 = 0.0039683$. $\square$

The error at $n = 10$ is a test of this proof. The series for $\epsilon$ is $\frac1{252n^6} - \frac1{240n^8} + \frac1{132n^{10}} - \cdots$, which at $n = 10$ is $3.96825 \times 10^{-9} - 0.04167 \times 10^{-9} + 0.00076 \times 10^{-9} = 3.92734 \times 10^{-9}$. The true error is $3.92732 \times 10^{-9}$.

**Definition C1.1.2.7.4 (the harmonic numbers of order $r$, TAOCP eq. 1.2.7(4)).** For $r > 0$ and $n \ge 0$,

$$H_n^{(r)} = \sum_{k=1}^{n} \frac1{k^r} = 1 + \frac1{2^r} + \cdots + \frac1{n^r}.$$

Node: TAAAPCGY2W · Lean: `TAOCP.S1_2_7.eq4` (partial)

*Explanation.* The number $H_n^{(1)}$ is $H_n$. The new numbers change the exponent of the denominator. They come up in the analysis of sorting and hashing, and in the evaluation of sums like $\sum H_k/k$ (exercise 1.2.7-14). The statement of the section is that these numbers are bounded when $r > 1$. The theorem below proves this and gives a bound. The project has `TAOCP.harmonicPow r n` for natural $r$. The book also uses real $r$, and a definition for these has not been made yet.

*Example.* With $r = 2$: $H_1^{(2)} = 1$, $H_2^{(2)} = \frac54$, $H_3^{(2)} = \frac{49}{36} \approx 1.3611$, $H_4^{(2)} = \frac{205}{144} \approx 1.4236$, and $H_{10}^{(2)} \approx 1.549768$. With $r = 3$: $H_{10}^{(3)} \approx 1.197532$. For $r = 2$ the sum after ten terms is already within $0.1$ of its limit.

**Theorem C1.1.2.7.5 (the harmonic numbers of order $r > 1$ are bounded, TAOCP Section 1.2.7).** For each real $r > 1$ and each $n \ge 1$,

$$H_n^{(r)} < \frac r{r-1}.$$

Node: none · Lean: `TAOCP.S1_2_7.harmonicPow_lt_two` (partial)

*Explanation.* The theorem is the contrast to eq. 1.2.7(2): for $r = 1$ there is no bound, and for each $r > 1$ there is a bound that depends only on $r$. Near $r = 1$ the bound is good in ratio: $\zeta(r)$ is about $\frac1{r-1} + \gamma$, so the bound $1 + \frac1{r-1}$ exceeds the limit by about $1 - \gamma = 0.42$. For large $r$ the bound tends to $1$, as $H_n^{(r)}$ does, but its excess $\frac1{r-1}$ is much larger than $\zeta(r) - 1$, which is about $2^{-r}$. The argument of eq. 1.2.7(2), with blocks of $2^j$ terms, also gives a bound (exercise 1.2.7-3). The proof here uses an integral and gives another bound.

*Example.* For $r = 2$ the bound is $2$, and $H_{10}^{(2)} = 1.5498$. For $r = 3$ the bound is $\frac32$, and $H_{10}^{(3)} = 1.1975$. For $r = 1.1$ the bound is $11$. The real limit is $\zeta(1.1) \approx 10.58$, so near $r = 1$ the bound is close to the truth.

*Proof.* For $k \ge 2$ the function $x^{-r}$ is decreasing, so on the interval $[k - 1, k]$ its value is at least $k^{-r}$. Hence $k^{-r} < \int_{k-1}^{k} x^{-r}\,dx$. Add this for $k = 2, \ldots, n$:

$$\sum_{k=2}^{n} \frac1{k^r} < \int_1^n x^{-r}\,dx = \frac{1 - n^{1-r}}{r - 1} < \frac1{r-1}.$$

Add the term $k = 1$, which is $1$, to get $H_n^{(r)} < 1 + \frac1{r-1} = \frac r{r-1}$. $\square$

**Definition C1.1.2.7.6 (the zeta function, TAOCP eq. 1.2.7(5)).** For $r > 1$,

$$H_\infty^{(r)} = \zeta(r) = \sum_{k \ge 1} \frac1{k^r} = \lim_{n \to \infty} H_n^{(r)}.$$

Node: TASEC18JZ4 · Lean: `TAOCP.S1_2_7.eq5`, `TAOCP.S1_2_7.eq5_zeta` (partial)

*Explanation.* The sequence $H_n^{(r)}$ is increasing and, by the theorem above, bounded, so it has a limit. The limit is Riemann's zeta function at $r$. The speed of the approach is given by a comparison with an integral: the tail is about $n^{1-r}/(r-1)$. For $r \ge 2$ the limit is close to the sum of a few terms. In Mathlib, `riemannZeta` is the function for complex arguments, and `riemannZeta_two`, `riemannZeta_four` and `riemannZeta_two_mul_nat` are the values of eq. 1.2.7(6) and (7).

*Example.* The limit for $r = 2$ is $\zeta(2) = 1.6449341$, and $\zeta(3) = 1.2020569$. The tail after $n = 10$ terms for $r = 2$ is $\zeta(2) - H_{10}^{(2)} = 0.0951663$. The tail bounds below give $\frac1{11} = 0.0909$ and $\frac1{10} = 0.1$. So the value $0.0952$ is between them.

*Proof of the tail bounds.* For $n \ge 1$ and $k \ge n + 1$, the decreasing function $x^{-r}$ gives $\int_{k}^{k+1} x^{-r}\,dx < k^{-r} < \int_{k-1}^{k} x^{-r}\,dx$. Sum over $k \ge n + 1$:

$$\frac{(n+1)^{1-r}}{r-1} < \zeta(r) - H_n^{(r)} < \frac{n^{1-r}}{r-1}.$$

For $r = 2$ and $n = 10$ these are $\frac1{11}$ and $\frac1{10}$. $\square$

**Theorem C1.1.2.7.7 (Euler's values of $\zeta$ at even arguments, TAOCP eq. 1.2.7(6)).** For each integer $k \ge 1$,

$$\zeta(2k) = \frac12 |B_{2k}| \frac{(2\pi)^{2k}}{(2k)!}.$$

Node: TARHF9ZQ4W · Lean: `TAOCP.S1_2_7.eq6`

*Explanation.* The theorem expresses $\zeta(2k)$ as a rational number times $\pi^{2k}$. The rational number comes from the Bernoulli number $B_{2k}$. The Bernoulli numbers of the book are defined in Section 1.2.11.2 by $B_0 = 1$ and $\sum_{j=0}^{m} \binom{m+1}{j} B_j = 0$ for $m \ge 1$, and the first values are $B_1 = -\frac12$, $B_2 = \frac16$, $B_4 = -\frac1{30}$, $B_6 = \frac1{42}$, $B_8 = -\frac1{30}$. They have alternating signs at even index: $B_{2k}$ has the sign $(-1)^{k+1}$, so the absolute value in the theorem is the same as $(-1)^{k+1} B_{2k}$. The values at odd arguments, $\zeta(3), \zeta(5), \ldots$, have no such formula. The theorem is due to Euler. In Mathlib it is `riemannZeta_two_mul_nat`, in a form with `bernoulli (2 * k)` and a power of $-1$.

*Example.* With $k = 1$: $\frac12 \cdot \frac16 \cdot \frac{4\pi^2}{2} = \frac{\pi^2}6$. With $k = 2$: $\frac12 \cdot \frac1{30} \cdot \frac{16\pi^4}{24} = \frac{\pi^4}{90}$. With $k = 3$: $\frac12 \cdot \frac1{42} \cdot \frac{64\pi^6}{720} = \frac{\pi^6}{945}$. With $k = 4$: $\frac12 \cdot \frac1{30} \cdot \frac{256\pi^8}{40320} = \frac{\pi^8}{9450}$. The computation for $k = 4$ is $\frac{256}{2 \cdot 30 \cdot 40320} = \frac{256}{2419200} = \frac1{9450}$.

*Proof.* The proof uses the Bernoulli polynomials and their Fourier series. This is not the proof of the book, which quotes the result.

Define the polynomials $B_n(x)$ by $B_0(x) = 1$, $B_n'(x) = n B_{n-1}(x)$ and $\int_0^1 B_n(x)\,dx = 0$ for $n \ge 1$. These conditions fix each $B_n(x)$, since the first fixes it up to a constant and the second fixes the constant. So $B_1(x) = x - \frac12$ and $B_2(x) = x^2 - x + \frac16$. For $n \ge 2$, $B_n(1) - B_n(0) = \int_0^1 n B_{n-1}(x)\,dx = 0$, so $B_n(1) = B_n(0)$. Let $B_n = B_n(0)$. The derivative rule gives the Taylor expansion $B_n(x) = \sum_{j=0}^{n} \binom nj B_j x^{n-j}$. Put $x = 1$ and use $B_n(1) = B_n(0)$ for $n \ge 2$ to get $\sum_{j=0}^{n-1} \binom nj B_j = 0$. This is the recursion of the book, with $m = n - 1$. So the numbers $B_n$ here are the Bernoulli numbers of the book.

Now let $m \ge 2$ and let $f_m$ be the function $B_m(x)$ on $[0, 1]$, extended to the real line with period $1$. Since $B_m(1) = B_m(0)$, $f_m$ is continuous, and it is smooth except at the integers. For an integer $q \ne 0$, let $c_q^{(m)} = \int_0^1 B_m(x) e^{-2\pi i q x}\,dx$. Integrate by parts. For $m \ge 2$ the boundary term is $B_m(1) - B_m(0) = 0$, and the rest is

$$c_q^{(m)} = \frac{1}{2\pi i q} \int_0^1 m B_{m-1}(x) e^{-2\pi i q x}\,dx = \frac{m}{2\pi i q} c_q^{(m-1)},$$

where $c^{(1)}_q$ is defined by the same integral with $m = 1$. For $m = 1$ the boundary term is $-\frac{1}{2\pi i q}(B_1(1) - B_1(0)) = -\frac1{2\pi i q}$, and the integral of $B_0 e^{-2\pi i q x}$ is $0$. So $c_q^{(1)} = -1/(2\pi i q)$. By induction, $c_q^{(m)} = -m!/(2\pi i q)^m$ for $m \ge 1$. The mean value is $c_0^{(m)} = \int_0^1 B_m = 0$. The coefficients are $O(q^{-m})$ with $m \ge 2$, so the Fourier series of the continuous, piecewise smooth function $f_m$ converges absolutely and uniformly to $f_m$:

$$B_m(x) = -m! \sum_{q \ne 0} \frac{e^{2\pi i q x}}{(2\pi i q)^m}, \qquad 0 \le x \le 1.$$

Let $m = 2k$. Then $(2\pi i q)^{2k} = (-1)^k (2\pi q)^{2k}$ for $q$ and for $-q$. The terms for $q$ and $-q$ are complex conjugates, and their sum has $e^{2\pi i q x} + e^{-2\pi i q x} = 2 \cos 2\pi q x$. Hence

$$B_{2k}(x) = (-1)^{k+1} \frac{2\,(2k)!}{(2\pi)^{2k}} \sum_{q \ge 1} \frac{\cos 2\pi q x}{q^{2k}}.$$

Put $x = 0$: $B_{2k} = (-1)^{k+1} \dfrac{2\,(2k)!}{(2\pi)^{2k}}\, \zeta(2k)$. Since $\zeta(2k) > 0$, the sign of $B_{2k}$ is $(-1)^{k+1}$, so $|B_{2k}| = (-1)^{k+1} B_{2k}$ and $\zeta(2k) = \frac12 |B_{2k}| (2\pi)^{2k}/(2k)!$. $\square$

**Example C1.1.2.7.8 (the values at $r = 2, 4, 6, 8$, TAOCP eq. 1.2.7(7)).** The first four values of the theorem are

$$H_\infty^{(2)} = \frac{\pi^2}6, \qquad H_\infty^{(4)} = \frac{\pi^4}{90}, \qquad H_\infty^{(6)} = \frac{\pi^6}{945}, \qquad H_\infty^{(8)} = \frac{\pi^8}{9450}.$$

Node: TABN8N7259 · Lean: `TAOCP.S1_2_7.eq7` (partial)

*Explanation.* The first of these, $\zeta(2) = \pi^2/6$, was the famous problem that Euler solved in 1735. The values give sharp bounds for the sums that use $H_n^{(2)}$, which appear in the average cost of several searching methods. All four are the instances $k = 1, 2, 3, 4$ of the theorem above, and the check of the arithmetic is in its example. The numerical values are given below.

*Example.* To eight digits, $\pi^2/6 = 1.6449341$, $\pi^4/90 = 1.0823232$, $\pi^6/945 = 1.0173431$ and $\pi^8/9450 = 1.0040774$. These agree with the sums: $1 + \frac1{16} + \frac1{81} + \cdots$ is $1.0823232$ for $r = 4$. For $r = 8$ the first two terms give $1 + \frac1{256} = 1.0039$, and the third adds $\frac1{6561} = 0.00015$.

*Proof.* Put $k = 1, 2, 3, 4$ in the theorem with $B_2 = \frac16$, $B_4 = -\frac1{30}$, $B_6 = \frac1{42}$ and $B_8 = -\frac1{30}$. The arithmetic is in the example of the theorem. $\square$

**Theorem C1.1.2.7.9 (the sum of the first $n$ harmonic numbers, TAOCP eq. 1.2.7(8)).** For each integer $n \ge 0$,

$$\sum_{k=1}^{n} H_k = (n+1) H_n - n.$$

Node: TA398RK35R · Lean: `TAOCP.S1_2_7.eq8`

*Explanation.* The sum of the first $n$ values of $H_k$ is almost $(n+1)$ times the last one. The correction $-n$ has the same form as in the integral $\int_1^n \ln x\,dx = n \ln n - n + 1$, since $H_n$ is close to $\ln n$. Exercise 1.2.7-8 asks to compare the sum with $\sum \ln k = \ln n!$. The result is the case $m = 0$ of eq. 1.2.7(9).

*Example.* With $n = 5$: $H_1 + \cdots + H_5 = 1 + \frac32 + \frac{11}6 + \frac{25}{12} + \frac{137}{60} = \frac{87}{10}$, and $6 H_5 - 5 = \frac{137}{10} - 5 = \frac{87}{10}$. With $n = 1$: $H_1 = 1$ and $2 H_1 - 1 = 1$.

*Proof.* Write $H_k$ as a sum and exchange the order of the sums, as in Section 1.2.3:

$$\sum_{k=1}^{n} H_k = \sum_{k=1}^{n} \sum_{j=1}^{k} \frac1j = \sum_{j=1}^{n} \sum_{k=j}^{n} \frac1j = \sum_{j=1}^{n} \frac{n+1-j}{j}.$$

The set of pairs $(j, k)$ with $1 \le j \le k \le n$ is the same in both orders. The inner sum on the right has $n - j + 1$ equal terms. Split the fraction: $\frac{n+1-j}{j} = \frac{n+1}{j} - 1$. Hence the sum is $(n+1) H_n - n$. $\square$

**Theorem C1.1.2.7.10 (the sum with binomial weights, TAOCP eq. 1.2.7(9)).** For integers $m \ge 0$ and $n \ge 0$,

$$\sum_{k=1}^{n} \binom km H_k = \binom{n+1}{m+1} \Bigl(H_{n+1} - \frac1{m+1}\Bigr).$$

Node: TAF82ZCVZC · Lean: `TAOCP.S1_2_7.eq9`

*Explanation.* The formula adds the harmonic numbers with the weights $\binom km$, which are polynomials of degree $m$ in $k$. For $m = 0$ it is eq. 1.2.7(8): $(n+1)(H_{n+1} - 1) = (n+1) H_n + 1 - (n+1) = (n+1) H_n - n$. The right side is the product of the sum $\sum_k \binom km = \binom{n+1}{m+1}$ with $H_{n+1}$, minus a correction. This is the pattern of the discrete integration by parts: the book compares it with the integral $\int_1^n x^m \ln x\,dx = \frac{n^{m+1}}{m+1}(\ln n - \frac1{m+1}) + \frac1{(m+1)^2}$, which has the same shape. The derivation of the book uses summation by parts, a rule that is proved in exercise 1.2.7-10. C1 proves the formula by induction on $n$, and then it shows the summation by parts.

*Example.* With $m = 2$ and $n = 6$: $\sum_{k=1}^{6} \binom k2 H_k = 0 + 1 \cdot \frac32 + 3 \cdot \frac{11}6 + 6 \cdot \frac{25}{12} + 10 \cdot \frac{137}{60} + 15 \cdot \frac{49}{20} = \frac{949}{12}$. The right side is $\binom73 (H_7 - \frac13) = 35 \cdot (\frac{363}{140} - \frac13) = 35 \cdot \frac{949}{420} = \frac{949}{12}$.

*Proof by induction on $n$.* For $n = 0$ the left side is the empty sum $0$. The right side is $\binom1{m+1}(H_1 - \frac1{m+1})$. For $m = 0$ this is $1 \cdot (1 - 1) = 0$, and for $m \ge 1$ the binomial coefficient $\binom1{m+1}$ is $0$. Now let $n \ge 1$ and suppose that the formula holds for $n - 1$. Call the right side $R(n)$. It is enough to show that $R(n) - R(n-1) = \binom nm H_n$. Use $\binom{n+1}{m+1} = \binom n{m+1} + \binom nm$ and $H_{n+1} = H_n + \frac1{n+1}$. Then

$$R(n) = \binom{n+1}{m+1} H_n + \frac{1}{n+1}\binom{n+1}{m+1} - \frac1{m+1} \binom{n+1}{m+1}.$$

The absorption rule of Section 1.2.6 gives $\frac{1}{n+1}\binom{n+1}{m+1} = \frac1{m+1}\binom nm$. So

$$R(n) - R(n-1) = \Bigl(\binom{n+1}{m+1} - \binom n{m+1}\Bigr) H_n + \frac1{m+1}\binom nm - \frac1{m+1}\Bigl(\binom{n+1}{m+1} - \binom n{m+1}\Bigr),$$

where $R(n-1) = \binom n{m+1}(H_n - \frac1{m+1})$ was written in the same form. The two differences of binomial coefficients are equal to $\binom nm$. So the last two terms cancel, and $R(n) - R(n-1) = \binom nm H_n$. $\square$

*Second proof, by parts.* Summation by parts (exercise 1.2.7-10) is $\sum_{1 \le k < n}(a_{k+1} - a_k) b_k = a_n b_n - a_1 b_1 - \sum_{1 \le k < n} a_{k+1}(b_{k+1} - b_k)$. Take $a_k = \binom k{m+1}$ and $b_k = H_k$. By Pascal's rule, $a_{k+1} - a_k = \binom km$, and $b_{k+1} - b_k = \frac1{k+1}$. The sum of $\binom km H_k$ over $1 \le k \le n$, which is the sum over $1 \le k < n + 1$, is then $\binom{n+1}{m+1} H_{n+1} - \binom1{m+1}H_1 - \sum_{1 \le k \le n} \binom{k+1}{m+1}\frac1{k+1}$. By absorption, $\binom{k+1}{m+1}\frac1{k+1} = \frac1{m+1}\binom km$. The sum of $\binom km$ over $0 \le k \le n$ is $\binom{n+1}{m+1}$ (eq. 1.2.6(11)), so the sum over $1 \le k \le n$ is $\binom{n+1}{m+1} - [m = 0]$. Also $\binom1{m+1}H_1 = [m = 0]$. The two terms with $[m = 0]$ are $-[m = 0] + \frac1{m+1}[m = 0]$, which is $0$ since $m + 1 = 1$ when $m = 0$. What is left is $\binom{n+1}{m+1} H_{n+1} - \frac1{m+1}\binom{n+1}{m+1}$. $\square$

**Theorem C1.1.2.7.11 (the step of the proof of Theorem 1.2.7A, TAOCP eq. 1.2.7(10)).** Let $x \ne -1$ and $S_n = \sum_{k} \binom nk x^k H_k$. Then $S_1 = x$ and $S_{n+1} = (x + 1) S_n + \frac{(x+1)^{n+1} - 1}{n+1}$ for $n \ge 0$, and for $n \ge 1$

$$\frac{S_n}{(x+1)^n} = H_n - \sum_{k=1}^{n} \frac1{k(x+1)^k}.$$

Node: TAYWT10542 · Lean: `TAOCP.S1_2_7.eq10`, `TAOCP.S1_2_7.S_succ`

*Explanation.* This is an exact formula for $S_n$. The sum with $H_k$ has been turned into $H_n$ minus a partial sum of a series. The series is the one of $\ln(1/(1-z))$ in Section 1.2.9, at $z = 1/(x+1)$. So the closed form is the exact form behind Theorem 1.2.7A, and the theorem is the statement that the partial sum is close to the logarithm.

*Example.* Let $x = 1$ and $n = 3$. Then $S_3 = \binom31 H_1 + \binom32 H_2 + \binom33 H_3 = 3 + \frac92 + \frac{11}6 = \frac{28}3$. The left side is $\frac{28}{3 \cdot 8} = \frac76$. The right side is $H_3 - (\frac12 + \frac18 + \frac1{24}) = \frac{11}6 - \frac23 = \frac76$. The recursion gives $S_3 = 2 S_2 + \frac{2^3 - 1}{3}$, with $S_2 = 2 H_1 + H_2 = 2 + \frac32 = \frac72$, so $S_3 = 7 + \frac73 = \frac{28}3$.

*Proof.* The value $S_1 = \binom10 \cdot 0 + \binom11 x H_1 = x$, since $H_0 = 0$. For the recursion, use $\binom{n+1}k = \binom nk + \binom n{k-1}$:

$$S_{n+1} = \sum_k \binom nk x^k H_k + \sum_{k \ge 1} \binom n{k-1} x^k H_k.$$

The first sum is $S_n$. In the second, replace $H_k$ by $H_{k-1} + \frac1k$ and put $x^k = x \cdot x^{k-1}$. It splits into $x \sum_{k \ge 1}\binom n{k-1} x^{k-1} H_{k-1} = x S_n$ and $x\sum_{k \ge 1} \binom n{k-1}\frac{x^{k-1}}{k}$. In the last sum use the absorption rule $\binom n{k-1}\frac1k = \frac1{n+1}\binom{n+1}{k}$. Then it becomes $\frac1{n+1}\sum_{k \ge 1}\binom{n+1}{k} x^k = \frac{(x+1)^{n+1} - 1}{n+1}$. Together, $S_{n+1} = (x + 1) S_n + \frac{(x+1)^{n+1} - 1}{n+1}$. Divide by $(x+1)^{n+1}$:

$$\frac{S_{n+1}}{(x+1)^{n+1}} = \frac{S_n}{(x+1)^n} + \frac1{n+1} - \frac1{(n+1)(x+1)^{n+1}}.$$

Let $T_n = S_n/(x+1)^n$. By the last equation, $T_k - T_{k-1} = \frac1k - \frac1{k (x+1)^k}$ for each $k \ge 1$. Also $T_0 = S_0 = H_0 = 0$, and the case $k = 1$ agrees with $T_1 = x/(x+1) = 1 - \frac1{x+1}$. Add the differences for $k = 1, \ldots, n$ to get $T_n = H_n - \sum_{k=1}^{n}\frac1{k(x+1)^k}$. $\square$

**Theorem C1.1.2.7.12 (a sum of binomial terms with $H_k$, TAOCP Theorem 1.2.7A).** Let $x > 0$ and $n \ge 1$. Then

$$\sum_{k=1}^{n} \binom nk x^k H_k = (x+1)^n \Bigl(H_n - \ln\Bigl(1 + \frac1x\Bigr)\Bigr) + \epsilon, \qquad 0 < \epsilon < \frac1{x(n+1)}.$$

Node: TA179D7MH2 · Lean: `TAOCP.S1_2_7.theoremA`

*Explanation.* For large $n$ and fixed $x$, the sum is $(x+1)^n$ times $H_n - \ln(1 + 1/x)$, and the error is small compared with this: it is bounded by $1/(x(n+1))$, which is a bound that does not grow with $n$, while the main term grows like $(x+1)^n \ln n$. So $S_n / (x+1)^n = H_n - \ln(1 + 1/x) + o(1)$. The case $x = 1$ gives $\sum_k \binom nk H_k \approx 2^n (H_n - \ln 2)$. The condition $x > 0$ is needed: the proof uses a convergent series with positive terms. For $x = -1$ the logarithm $\ln(1 + 1/x)$ is not defined, and exercise 1.2.7-9 asks for the exact value of the sum in that case.

*Example.* Take $x = 1$ and $n = 10$. The exact sum is $S_{10} = \frac{721213}{315} = 2289.56508$. The main term is $2^{10}(H_{10} - \ln 2) = 1024 \cdot (2.928968 - 0.693147) = 2289.48078$. So $\epsilon = 0.08430$, and the bound is $\frac1{1 \cdot 11} = 0.0909$. Another case: $x = 2$ and $n = 5$ gives $S_5 = \frac{2282}5 = 456.4$, the main term $3^5(H_5 - \ln\frac32) = 456.3220$, $\epsilon = 0.0780$, and the bound is $\frac1{2 \cdot 6} = 0.0833$.

*Proof.* By eq. 1.2.7(10), $S_n = (x+1)^n(H_n - \sum_{k=1}^{n} \frac1{k(x+1)^k})$. Let $y = 1/(x+1)$, so $0 < y < 1$. The series $\sum_{k \ge 1} y^k/k$ converges to $-\ln(1 - y)$ (Section 1.2.9, eq. 1.2.9(17)). Since $1 - y = x/(x+1)$, $-\ln(1 - y) = \ln\frac{x+1}x = \ln(1 + 1/x)$. So

$$\sum_{k=1}^{n}\frac{y^k}k = \ln\Bigl(1 + \frac1x\Bigr) - \sum_{k > n}\frac{y^k}k.$$

Let $\delta_n = \sum_{k > n} y^k/k$. It is positive. For $k > n$, $\frac1k \le \frac1{n+1}$, so $\delta_n < \frac1{n+1} \sum_{k \ge n+1} y^k = \frac{y^{n+1}}{(n+1)(1 - y)}$. With $y/(1-y) = 1/x$ this is $\frac{y^n}{(n+1)x}$. Hence $S_n = (x+1)^n(H_n - \ln(1 + 1/x) + \delta_n)$, and $\epsilon = (x+1)^n \delta_n$ satisfies $0 < \epsilon < (x+1)^n \frac{y^n}{(n+1) x} = \frac1{x(n+1)}$. $\square$

### Algorithms and programs

Section 1.2.7 has no algorithm and no program. The only computation in it is the exact evaluation of $H_n$ as a fraction, and each of its formulas can be run with exact rational arithmetic. To check eq. 1.2.7(9) by machine, add the terms with the exact fractions of a language with rational numbers, and compare with the closed form. The numbers of this chapter were found in that way.

### The exercises

The table has the exercises of Section 1.2.7. The kind is the class of spec 06.3 that C1 proposes, and the indexer of S0 fixes it in the map. The book marks no exercise of this section as recommended in the text that C1 reads.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 1.2.7-1 | 01 | | K3 | not yet stated | X1, 1.2.7-1 |
| 1.2.7-2 | 13 | | K1 | not yet stated | X1, 1.2.7-2 |
| 1.2.7-3 | 21 | M | K3 | not yet stated | X1, 1.2.7-3 |
| 1.2.7-4 | 10 | ▶ | K2 | not yet stated | X1, 1.2.7-4 |
| 1.2.7-5 | 15 | | informal | not yet stated | X1, 1.2.7-5 |
| 1.2.7-6 | 15 | M | K1 | not yet stated | X1, 1.2.7-6 |
| 1.2.7-7 | 21 | M | K3 | not yet stated | X1, 1.2.7-7 |
| 1.2.7-8 | 18 | HM | K4 | not yet stated | X1, 1.2.7-8 |
| 1.2.7-9 | 18 | ▶ M | K3 | not yet stated | X1, 1.2.7-9 |
| 1.2.7-10 | 20 | M | K1 | not yet stated | X1, 1.2.7-10 |
| 1.2.7-11 | 21 | ▶ M | K3 | not yet stated | X1, 1.2.7-11 |
| 1.2.7-12 | 10 | ▶ M | K3 | not yet stated | X1, 1.2.7-12 |
| 1.2.7-13 | 22 | M | K1 | not yet stated | X1, 1.2.7-13 |
| 1.2.7-14 | 22 | M | K3 | not yet stated | X1, 1.2.7-14 |
| 1.2.7-15 | 23 | ▶ M | K3 | not yet stated | X1, 1.2.7-15 |
| 1.2.7-16 | 18 | | K3 | not yet stated | X1, 1.2.7-16 |
| 1.2.7-17 | 24 | M | K1 | not yet stated | X1, 1.2.7-17 |
| 1.2.7-18 | 33 | M | K3 | not yet stated | X1, 1.2.7-18 |
| 1.2.7-19 | 30 | ▶ M | K3 | not yet stated | X1, 1.2.7-19 |
| 1.2.7-20 | 22 | HM | K1 | not yet stated | X1, 1.2.7-20 |
| 1.2.7-21 | 24 | M | K3 | not yet stated | X1, 1.2.7-21 |
| 1.2.7-22 | 28 | M | K3 | not yet stated | X1, 1.2.7-22 |
| 1.2.7-23 | 20 | ▶ HM | informal | not yet stated | X1, 1.2.7-23 |
| 1.2.7-24 | 21 | HM | K1 | not yet stated | X1, 1.2.7-24 |
| 1.2.7-25 | 21 | M | K1 | not yet stated | X1, 1.2.7-25 |

The order to do them: 1.2.7-1 and 4 first, to get a feel for the size of $H_n$. Then 1.2.7-2 and 3, which repeat the argument of eq. 1.2.7(2) with other bounds, and 1.2.7-16, which writes a sum of odd reciprocals in $H_n$. Exercises 1.2.7-10, 11, 14, 15 and 21 train summation by parts and the exchange of sums. Exercise 1.2.7-10 is the rule that eq. 1.2.7(9) needs, and 1.2.7-11 is its first use. Exercise 1.2.7-6 connects $H_n$ with the Stirling numbers of Section 1.2.6. Exercise 1.2.7-13 and 25 are identities that have short proofs by induction on $n$. Exercise 1.2.7-8 and 9 go with eq. 1.2.7(8) and Theorem 1.2.7A. Exercises 1.2.7-17, 18 and 19 are about the numerators and denominators of harmonic numbers, and they use number theory, so do them after Section 1.2.4. Exercises 1.2.7-20, 23 and 24 use calculus and the gamma function: 20 is the analytic way to the sums of Theorem 1.2.7A, and 23 and 24 extend $H_n$ to noninteger $n$ and give the product for $1/\Gamma(x)$.

### Lean

The Lean code of tamnd/taocp-lean at main (commit b48ef97) has the file `TAOCP/V1/S1_2_7.lean`. It states eqs. (1) to (10) and Theorem 1.2.7A as `TAOCP.S1_2_7.eq1` to `TAOCP.S1_2_7.eq10` and `TAOCP.S1_2_7.theoremA`. Some of them are weaker than the book, and their Node lines say "partial". Eq. (3) is stated as the limit with Euler's constant and two one-sided bounds, not as the asymptotic series. The harmonic numbers of order $r$, the zeta function and the bound of the theorem for $r > 1$ are stated for a natural $r \ge 2$ only. Eq. (7) has the values of $\zeta(2)$ and $\zeta(4)$ only. The Node lines of this chapter that have no Lean name say "not yet stated". The chapter also uses the file `TAOCP/Notation/Harmonic.lean` with the definition $H_n^{(r)}$ for a natural $r$ as `TAOCP.harmonicPow`, and the lemmas `TAOCP.harmonicPow_zero_right`, `TAOCP.harmonicPow_succ` and `TAOCP.harmonicPow_one`. The Mathlib names that the statements will use are these. Each name was found in the source of Mathlib at the time of writing.

- The harmonic number: `harmonic : ℕ → ℚ`, with `harmonic_zero`, `harmonic_succ`, `harmonic_eq_sum_Icc` and `harmonic_pos`. Mathlib also has the bounds `log_add_one_le_harmonic` and `harmonic_le_one_add_log`, which are weaker than eq. 1.2.7(3).
- Euler's constant: `Real.eulerMascheroniConstant`, with `Real.tendsto_harmonic_sub_log`. The asymptotic series of eq. 1.2.7(3) is not in Mathlib. The statement will use `Asymptotics` and a remainder with an explicit bound.
- The zeta function and the Bernoulli numbers: `riemannZeta`, `bernoulli`, `riemannZeta_two`, `riemannZeta_four` and `riemannZeta_two_mul_nat`. Mathlib's `bernoulli` follows the convention $B_1 = -\frac12$, as the book does, so a statement of eq. 1.2.7(6) in Lean needs no change of sign. The zeta function of Mathlib is a function on the complex numbers, and the book's $H_\infty^{(r)}$ for natural $r$ is the real number `(riemannZeta r).re`, or the sum `∑' k, 1 / (k + 1) ^ r`.
- The binomial coefficient: `Nat.choose`, with `Nat.choose_succ_succ'` for the rule of Pascal and `Nat.add_one_mul_choose_eq` for absorption.

Eq. 1.2.7(8) and (9) are identities of rational numbers and can be proved in Lean by induction on $n$, as in the proof above. For eq. 1.2.7(9) the statement is a sum over `k ∈ Finset.Icc 1 n` of `(k.choose m : ℚ) * harmonic k`. Theorem 1.2.7A has a real logarithm, so it is a statement in `ℝ` with the cast of `harmonic n`. Theorem 1.2.7A has an error term $\epsilon$ that the book defines by the equation, so in Lean it is a statement of the two inequalities on the difference.

### Notes and history

The divergence of the harmonic series was known to Nicole Oresme in the 14th century, and it was proved again by Pietro Mengoli in 1650 and by Jakob Bernoulli in 1689. The proof by blocks of $2^m$ terms is the proof of Oresme. Leonhard Euler studied the partial sums in 1734 and 1735. He found the asymptotic series and the constant, and he soon computed the constant to 15 decimal places. In the same years he found $\zeta(2) = \pi^2/6$ and then the values at all even integers, which solved the problem of Mengoli of 1650 that Jakob and Johann Bernoulli had tried in vain. The series of Euler for $H_n$ is divergent. The theory of such series, with a bound by the first term that is left out, is in the chapters of Section 1.2.11.

The Bernoulli numbers come from the formula for the sum of the powers $1^p + \cdots + n^p$. They appear in the posthumous book of Jakob Bernoulli, *Ars Conjectandi* (1713). The proof in this chapter by the Fourier series of the Bernoulli polynomials is classical. C1 prefers it, since it needs only the formula for Fourier coefficients. The letter $H$ for the numbers is the choice of the book. Mathlib uses `harmonic`.

The numerator of $H_{p-1}$ is divisible by $p$ for an odd prime $p$ (exercise 1.2.7-17). This is the theorem of E. Waring of 1782, and J. Wolstenholme proved in 1862 that for $p \ge 5$ the numerator is divisible by $p^2$. The number $H_n$ is an integer only for $n = 0$ and $n = 1$ (exercise 1.2.7-19). L. Theisinger proved in 1915 that $H_n$ is not an integer for $n \ge 2$, and J. Kürschák proved in 1918 that no sum $\frac1m + \frac1{m+1} + \cdots + \frac1n$ with $n > m \ge 1$ is an integer. Mathlib has the first result as `harmonic_not_int`. The function $\psi(x + 1) + \gamma$ extends $H_x$ to non-integers $x$ (exercise 1.2.7-23).

The sums of this section are a first example of the method of the next two sections: use a recursion or a generating function to find a closed form, and then find an approximation for it. Section 1.2.9 gives the series of $\ln(1/(1-z))$ that Theorem 1.2.7A uses.

The project has no errata of Section 1.2.7 to report.
