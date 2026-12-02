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

Whenever an algorithm is averaged over $n$ equally likely cases, the sum $H_n = 1 + \frac12 + \cdots + \frac1n$ tends to turn up, so it earns a name and a small theory. Section 1.2.7 asks three questions about it. How large is $H_n$? The answer is that it grows without bound but only like $\ln n$, and the section gives the asymptotic series $H_n = \ln n + \gamma + \frac1{2n} - \cdots$. What happens when the exponent of the denominators is raised? The harmonic numbers of order $r$, $H_n^{(r)}$, stay bounded for $r > 1$, and Euler found their limit $\zeta(r)$ at the even values of $r$. How are sums with $H_k$ as a factor added up? Three are done: $\sum H_k$, the sum with the binomial weights $\binom km H_k$, and $\sum \binom nk x^k H_k$, which ends in Theorem 1.2.7A. The reader needs sums and the binomial coefficients from Sections 1.2.3 and 1.2.6. The series of the logarithm in Section 1.2.9 and the summation formula of Section 1.2.11.2 are used here and proved there.

### The ideas

A sum whose terms decrease may still grow without limit, and $H_n$ is the first example worth knowing. Group the terms from $1/(2^m+1)$ to $1/2^{m+1}$: there are $2^m$ of them and each is at least $1/2^{m+1}$, so the group adds at least $\frac12$. The sum therefore grows by $\frac12$ every time the index doubles, which is how a logarithm behaves, and the exact statement is eq. 1.2.7(3): $H_n$ is $\ln n$ plus a constant $\gamma$ plus corrections in inverse powers of $n$.

Raise the exponent and the picture changes. For $r > 1$ a comparison of $\sum k^{-r}$ with the integral of $x^{-r}$ keeps the sum below $r/(r-1)$, so the sums converge, and their limit is the zeta function. At even $r$ the limit is a rational multiple of $\pi^r$ whose rational factor is a Bernoulli number. TAOCP quotes these values; here they are proved, from the Fourier series of the Bernoulli polynomials.

Sums with $H_k$ as a factor yield to two methods, and which one to use depends on the other factor. To add the $H_k$ themselves, write each as a sum and exchange the order of summation, which gives $\sum_{k \le n} H_k = (n+1)H_n - n$. When the other factor has a simple sum and $H_k$ has a simple difference, summation by parts, the discrete integration by parts, does the work: the sum of $\binom km$ is a binomial coefficient and the difference of $H_k$ is $1/(k+1)$, and the result is eq. 1.2.7(9). The third sum, $S_n = \sum_k \binom nk x^k H_k$, needs a different idea. Pascal's rule gives a first order recursion for $S_n$; dividing by $(x+1)^{n+1}$ turns it into a telescoping sum, and the series of the logarithm then turns the closed form into an approximation, which is Theorem 1.2.7A.

### Definitions, results and proofs

Everything rests on one definition, whose recursion explains why these sums behave like logarithms.

**Definition C1.1.2.7.1 (the harmonic number, TAOCP eq. 1.2.7(1)).** For an integer $n \ge 0$, the harmonic number is the following sum, which is empty and equal to $0$ for $n = 0$:

$$H_n = \sum_{k=1}^{n} \frac1k = 1 + \frac12 + \frac13 + \cdots + \frac1n.$$

Node: TAJ5CTXKS5 · Lean: `TAOCP.S1_2_7.eq1`

The number $H_n$ is rational, and it is the partial sum of the harmonic series, which explains the name. Its recursion $H_n = H_{n-1} + 1/n$ for $n \ge 1$ says that the differences of $H_n$ are the simple numbers $1/n$, so $H_n$ is to $1/n$ what $n^2$ is to $2n-1$. Summation by parts needs exactly such a simple difference, and that is why the sums with $H_k$ as a factor later in this section can be done in closed form. In the literature $H_n$ also appears as $\psi(n+1) + \gamma$, where $\psi$ is the logarithmic derivative of the gamma function.

The first values, in lowest terms, are these.

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| $H_n$ | $0$ | $1$ | $\frac32$ | $\frac{11}6$ | $\frac{25}{12}$ | $\frac{137}{60}$ | $\frac{49}{20}$ | $\frac{363}{140}$ | $\frac{761}{280}$ |

The denominator of $H_6$ is $20$ and not $60$, because $\frac{137}{60} + \frac16 = \frac{147}{60} = \frac{49}{20}$, so cancellation must be expected when a term is added. The value that the examples below use most is $H_{10} = 7381/2520 \approx 2.928968$.

*Proof of the recursion.* A sum over $1 \le k \le n$ is the sum over $1 \le k \le n-1$ plus the term $k = n$, which gives $H_n = H_{n-1} + 1/n$. By induction on $n$ the denominator of $H_n$ divides the least common multiple of $1, \ldots, n$, since each step adds a fraction whose denominator is $n$. $\square$

The first question is whether $H_n$ is bounded. A single comparison answers it.

**Theorem C1.1.2.7.2 (a lower bound at the powers of 2, TAOCP eq. 1.2.7(2)).** For each integer $m \ge 0$ the bound below holds. Consequently $H_n$ is not bounded: for each real $N$ there is an $n$ with $H_n > N$.

$$H_{2^m} \ge 1 + \frac m2.$$

Node: TA4XT2XDNS · Lean: `TAOCP.S1_2_7.eq2`

The theorem says that the harmonic series diverges and says how fast: after $2^m$ terms the sum is at least $1 + m/2$. The bound is weak, since the true value of $H_{2^m}$ is about $m \ln 2 + 0.577$, which grows like $0.69m$ and not $0.5m$, but it has the right kind of growth. The same blocks give the upper bound $H_{2^m} \le 1 + m$ (exercise 1.2.7-2), so $H_{2^m}$ lies between $1 + m/2$ and $1 + m$. The table shows how close the two bounds come for small $m$.

| $m$ | $2^m$ | $H_{2^m}$ | $1 + m/2$ | $1 + m$ |
|---|---|---|---|---|
| 0 | 1 | 1 | 1 | 1 |
| 1 | 2 | 1.5 | 1.5 | 2 |
| 2 | 4 | 2.0833 | 2 | 3 |
| 3 | 8 | 2.7179 | 2.5 | 4 |
| 4 | 16 | 3.3807 | 3 | 5 |
| 5 | 32 | 4.0585 | 3.5 | 6 |
| 6 | 64 | 4.7439 | 4 | 7 |

The lower bound is exact at $m = 0$ and $m = 1$. In practice the sum is slow: the first $n$ with $H_n > 3$ is $11$, the first with $H_n > 4$ is $31$, and the first with $H_n > 10$ is $12367$. The theorem alone guarantees only $n \le 2^{19} = 524288$ for the last case, since $1 + 19/2 > 10$, so the bound is correct in kind but wasteful by a factor of about forty in the count of terms.

The idea of the proof is that doubling the index adds at least one half, because the added block has many terms and each is no smaller than the last.

*Proof.* Induct on $m$. For $m = 0$ the claim is $H_1 = 1 \ge 1$. Let $m \ge 0$ and suppose that $H_{2^m} \ge 1 + m/2$. The difference of two harmonic numbers is a sum of terms:

$$H_{2^{m+1}} - H_{2^m} = \sum_{j = 2^m + 1}^{2^{m+1}} \frac1j.$$

This sum has $2^{m+1} - 2^m = 2^m$ terms, and each has $j \le 2^{m+1}$, so $1/j \ge 1/2^{m+1}$. Hence the sum is at least $2^m / 2^{m+1} = \frac12$, and $H_{2^{m+1}} \ge H_{2^m} + \frac12 \ge 1 + (m+1)/2$, which is the claim for $m + 1$.

For the second part, let $N$ be real and choose an integer $m \ge 2N$ with $m \ge 0$. Then $H_{2^m} \ge 1 + m/2 > N$. $\square$

Since $H_n$ does grow, the next task is to say how: the sum is within a constant of $\ln n$, and the constant and the corrections can be found exactly.

**Theorem C1.1.2.7.3 (the asymptotic series of $H_n$, TAOCP eq. 1.2.7(3)).** Let $\gamma = \lim_{n \to \infty} (H_n - \ln n) = 0.5772156649\ldots$ be Euler's constant. For each integer $n \ge 1$,

$$H_n = \ln n + \gamma + \frac1{2n} - \frac1{12n^2} + \frac1{120n^4} - \epsilon, \qquad 0 < \epsilon < \frac1{252n^6}.$$

Node: TA3ZGC66Y9 · Lean: `TAOCP.S1_2_7.eq3_tendsto`, `TAOCP.S1_2_7.eq3_lower`, `TAOCP.S1_2_7.eq3_upper`

The first two terms, $\ln n + \gamma$, are the main part, and the others are corrections that shrink quickly. The series does not converge if it is continued forever: its terms are $B_{2k}/(2k\,n^{2k})$, and the Bernoulli numbers in the numerators outgrow every geometric sequence. For a fixed $n$ the finite sum is still useful, because its error is smaller than the first term left out, and this is the source of the bound on $\epsilon$. The statement is the case of three correction terms of the general series in eq. 1.2.11.2(16), which Euler's summation formula yields. The existence of $\gamma$ is a theorem in its own right and is proved first.

For $n = 10$, with $\ln 10 = 2.302585093\ldots$ and $\gamma = 0.577215665\ldots$,

$$\ln 10 + \gamma + \frac1{20} - \frac1{1200} + \frac1{1200000} = 2.928968257\,89\ldots,$$

while $H_{10} = 2.928968253\,96\ldots$. The difference is $\epsilon = 3.9273 \times 10^{-9}$ and the bound is $1/(252 \cdot 10^6) = 3.9683 \times 10^{-9}$, so the bound is too large by about one percent. At $n = 100$ the values are $H_{100} = 5.187377517\,64\ldots$, $\epsilon = 3.96784 \times 10^{-15}$ and a bound of $3.96825 \times 10^{-15}$, so the bound is better still as $n$ grows. At the other end, $n = 1$ gives $1.0022157 - \epsilon$ with $\epsilon = 0.0022157 < 1/252 = 0.0039683$, so the theorem holds from $n = 1$ on and not only for large $n$.

The proof has two parts: a monotone sequence gives $\gamma$, and Euler's summation formula gives the series with its error.

*Proof.* First the constant. Let $a_n = H_n - \ln n$. Then

$$a_n - a_{n+1} = \ln\Bigl(1 + \frac1n\Bigr) - \frac1{n+1}.$$

Now $\ln(1 + 1/n) = \int_n^{n+1} dx/x$ is the integral of a decreasing function over an interval of length $1$, so it exceeds $1/(n+1)$, the value at the right end. Hence $a_n - a_{n+1} > 0$ and $(a_n)$ decreases. By the same comparison $\ln(1 + 1/k) < 1/k$ for each $k$, so $\ln(n + 1) = \sum_{k=1}^{n} \ln(1 + 1/k) < H_n$, and $a_n > \ln(n+1) - \ln n > 0$. A decreasing sequence that is bounded below has a limit, and the limit $\gamma$ satisfies $0 \le \gamma \le a_1 = 1$.

Now the series. Euler's summation formula (eq. 1.2.11.2(10), proved in the chapter on Section 1.2.11.2) applies to $f(x) = 1/x$ on $[1, n]$. Its derivatives are $f^{(j)}(x) = (-1)^j j!/x^{j+1}$, so the odd ones are $f^{(2k-1)}(x) = -(2k-1)!/x^{2k}$. For the sum over $1 \le k < n$ the formula has the integral $\int_1^n dx/x = \ln n$, then the term of $B_1 = -\frac12$, which is $B_1(f(n) - f(1)) = \frac12 - \frac1{2n}$, then for each $k$ the term of $B_{2k}$,

$$\frac{B_{2k}}{(2k)!}\bigl(f^{(2k-1)}(n) - f^{(2k-1)}(1)\bigr) = \frac{B_{2k}}{2k}\Bigl(1 - \frac1{n^{2k}}\Bigr),$$

and finally a remainder $R_6(1, n)$, an integral of a Bernoulli function times $f^{(6)}$. Stop at $k = 3$ and add $1/n$ to both sides to get $H_n$:

$$H_n = \ln n + \frac1{2n} - \sum_{k=1}^{3} \frac{B_{2k}}{2k\, n^{2k}} + \Bigl(\frac12 + \sum_{k=1}^{3}\frac{B_{2k}}{2k}\Bigr) + R_6(1, n).$$

With $B_2 = \frac16$, $B_4 = -\frac1{30}$ and $B_6 = \frac1{42}$, the three terms of the sum are $-\frac1{12n^2}$, $+\frac1{120n^4}$ and $-\frac1{252n^6}$. The function $f^{(6)}(x) = 720/x^7$ has a convergent integral to $\infty$, so $R_6(1, n) = R_6(1, \infty) - R_6(n, \infty)$ with $R_6(1, \infty)$ finite. Collect everything that does not depend on $n$ into one constant $C$:

$$H_n = \ln n + C + \frac1{2n} - \frac1{12n^2} + \frac1{120n^4} - \frac1{252n^6} - R_6(n, \infty).$$

Because $R_6(n, \infty) \to 0$, the constant is $C = \lim (H_n - \ln n) = \gamma$, and the theorem holds with $\epsilon = \frac1{252n^6} + R_6(n, \infty)$.

It remains to bound $\epsilon$, and here the remainder lemma of Section 1.2.11.2 (eq. 1.2.11.2(13)) is used with $m = 6$. Its condition is that $f^{(8)}$ and $f^{(10)}$ have the same sign, which holds because $f^{(8)}(x) = 8!/x^9$ and $f^{(10)}(x) = 10!/x^{11}$ are both positive on $[n, \infty)$. The lemma then says that the remainder has the sign of the first term left out and is smaller than it in absolute value. That term is $-B_8/(8 n^8) = +1/(240 n^8)$ in the series for $H_n$, so $0 < -R_6(n, \infty) < 1/(240 n^8)$. Hence $\epsilon < 1/(252n^6)$, and $\epsilon > 0$ as soon as $1/(240 n^8) \le 1/(252 n^6)$, that is for $n \ge 2$. For $n = 1$ arithmetic settles it: $\gamma + \frac12 - \frac1{12} + \frac1{120} - H_1 = 0.5772157 + 0.5 - 0.0833333 + 0.0083333 - 1 = 0.0022157$, which lies between $0$ and $1/252 = 0.0039683$. $\square$

The proof predicts the size of $\epsilon$ more finely than the theorem states. The series for $\epsilon$ is $\frac1{252n^6} - \frac1{240n^8} + \frac1{132n^{10}} - \cdots$, and at $n = 10$ its first three terms give $3.96825 \times 10^{-9} - 0.04167 \times 10^{-9} + 0.00076 \times 10^{-9} = 3.92734 \times 10^{-9}$. The next term, $-0.00002 \times 10^{-9}$, brings it to the true error $3.92732 \times 10^{-9}$. That is what the remainder lemma of the proof predicts: the true value lies between any two consecutive partial sums, so each new term moves the estimate across it by less than the term itself.

The sums $H_n$ have a family: the exponent in the denominator can be changed.

**Definition C1.1.2.7.4 (the harmonic numbers of order $r$, TAOCP eq. 1.2.7(4)).** For $r > 0$ and $n \ge 0$,

$$H_n^{(r)} = \sum_{k=1}^{n} \frac1{k^r} = 1 + \frac1{2^r} + \cdots + \frac1{n^r}.$$

Node: TAAAPCGY2W · Lean: `TAOCP.S1_2_7.eq4`

For $r = 1$ this is $H_n$. The new numbers come up in the analysis of sorting and hashing and in sums such as $\sum H_k/k$ (exercise 1.2.7-14). The point of the definition is the contrast with $r = 1$: when $r > 1$ they stay bounded, as the next theorem shows. For $r = 2$, $H_1^{(2)} = 1$, $H_2^{(2)} = \frac54$, $H_3^{(2)} = \frac{49}{36} \approx 1.3611$, $H_4^{(2)} = \frac{205}{144} \approx 1.4236$ and $H_{10}^{(2)} \approx 1.549768$. For $r = 3$, $H_{10}^{(3)} \approx 1.197532$. After only ten terms the sum for $r = 2$ is within $0.1$ of its limit, so these sums settle down quickly where $H_n$ never does.

**Theorem C1.1.2.7.5 (the harmonic numbers of order $r > 1$ are bounded, TAOCP Section 1.2.7).** For each real $r > 1$ and each $n \ge 1$,

$$H_n^{(r)} < \frac r{r-1}.$$

Node: none · Lean: `TAOCP.S1_2_7.harmonicPow_lt_two`

The bound depends only on $r$, while for $r = 1$ no bound exists. Near $r = 1$ it is good: $\zeta(r)$ is about $\frac1{r-1} + \gamma$, so the bound $1 + \frac1{r-1}$ overshoots the limit by about $1 - \gamma = 0.42$. For large $r$ it is poor, since both tend to $1$ but the excess $\frac1{r-1}$ is much larger than $\zeta(r) - 1$, which is about $2^{-r}$. Blocks of $2^j$ terms, as in eq. 1.2.7(2), give a bound as well (exercise 1.2.7-3); the proof here compares the sum with an integral instead.

For $r = 2$ the bound is $2$ and $H_{10}^{(2)} = 1.5498$. For $r = 3$ the bound is $\frac32$ and $H_{10}^{(3)} = 1.1975$. For $r = 1.1$ the bound is $11$, and the true limit is $\zeta(1.1) \approx 10.58$, which shows how close the bound is to the truth when $r$ is near $1$.

Each term $k^{-r}$ is below the area under the curve $x^{-r}$ on the interval of length $1$ that ends at $k$, because the curve falls; summing these areas bounds the sum by an integral that can be evaluated.

*Proof.* For $k \ge 2$ the function $x^{-r}$ is decreasing, so on $[k - 1, k]$ its value is at least $k^{-r}$. Hence $k^{-r} < \int_{k-1}^{k} x^{-r}\,dx$. Add this for $k = 2, \ldots, n$:

$$\sum_{k=2}^{n} \frac1{k^r} < \int_1^n x^{-r}\,dx = \frac{1 - n^{1-r}}{r - 1} < \frac1{r-1}.$$

Add the term $k = 1$, which is $1$, to get $H_n^{(r)} < 1 + \frac1{r-1} = \frac r{r-1}$. $\square$

An increasing sequence that is bounded converges, so the limit can be given a name.

**Definition C1.1.2.7.6 (the zeta function, TAOCP eq. 1.2.7(5)).** For $r > 1$,

$$H_\infty^{(r)} = \zeta(r) = \sum_{k \ge 1} \frac1{k^r} = \lim_{n \to \infty} H_n^{(r)}.$$

Node: TASEC18JZ4 · Lean: `TAOCP.S1_2_7.eq5`, `TAOCP.S1_2_7.eq5_zeta`

The limit exists because $H_n^{(r)}$ increases and, by the theorem above, is bounded; it is Riemann's zeta function at $r$. How fast the sums approach it is again a matter of comparison with an integral, and the tail is about $n^{1-r}/(r-1)$. For $r = 2$ the limit is $\zeta(2) = 1.6449341$ and for $r = 3$ it is $\zeta(3) = 1.2020569$. After $n = 10$ terms for $r = 2$ the tail is $\zeta(2) - H_{10}^{(2)} = 0.0951663$, and the tail bounds proved next give $\frac1{11} = 0.0909$ and $\frac1{10} = 0.1$, so the actual tail lies between them.

*Proof of the tail bounds.* Take $n \ge 1$ and $k \ge n + 1$. Because $x^{-r}$ decreases, $\int_{k}^{k+1} x^{-r}\,dx < k^{-r} < \int_{k-1}^{k} x^{-r}\,dx$. Summing over $k \ge n + 1$ gives

$$\frac{(n+1)^{1-r}}{r-1} < \zeta(r) - H_n^{(r)} < \frac{n^{1-r}}{r-1}.$$

For $r = 2$ and $n = 10$ these are $\frac1{11}$ and $\frac1{10}$. $\square$

Euler's discovery, which made the zeta function more than an object of estimates, is that its values at even arguments are known exactly.

**Theorem C1.1.2.7.7 (Euler's values of $\zeta$ at even arguments, TAOCP eq. 1.2.7(6)).** For each integer $k \ge 1$,

$$\zeta(2k) = \frac12 |B_{2k}| \frac{(2\pi)^{2k}}{(2k)!}.$$

Node: TARHF9ZQ4W · Lean: `TAOCP.S1_2_7.eq6`

So $\zeta(2k)$ is a rational number times $\pi^{2k}$, and the rational number comes from the Bernoulli number $B_{2k}$. The Bernoulli numbers are defined in Section 1.2.11.2 by $B_0 = 1$ and $\sum_{j=0}^{m} \binom{m+1}{j} B_j = 0$ for $m \ge 1$; the first values are $B_1 = -\frac12$, $B_2 = \frac16$, $B_4 = -\frac1{30}$, $B_6 = \frac1{42}$, $B_8 = -\frac1{30}$. The even ones alternate in sign, with $B_{2k}$ of sign $(-1)^{k+1}$, so the absolute value in the theorem equals $(-1)^{k+1} B_{2k}$. For odd arguments, $\zeta(3), \zeta(5), \ldots$, no such formula is known.

Four cases show the arithmetic. For $k = 1$ the value is $\frac12 \cdot \frac16 \cdot \frac{4\pi^2}{2} = \frac{\pi^2}6$. For $k = 2$ it is $\frac12 \cdot \frac1{30} \cdot \frac{16\pi^4}{24} = \frac{\pi^4}{90}$. For $k = 3$ it is $\frac12 \cdot \frac1{42} \cdot \frac{64\pi^6}{720} = \frac{\pi^6}{945}$. For $k = 4$ it is $\frac12 \cdot \frac1{30} \cdot \frac{256\pi^8}{40320} = \frac{\pi^8}{9450}$, since $\frac{256}{2 \cdot 30 \cdot 40320} = \frac{256}{2419200} = \frac1{9450}$.

The idea of the proof is to expand the Bernoulli polynomials in Fourier series. Their Fourier coefficients are simple powers of $1/q$, and the value of the series at $x = 0$ is a Bernoulli number, so it equals a multiple of $\sum q^{-2k}$. This proof is not the one of TAOCP, which quotes the result.

*Proof.* Define the polynomials $B_n(x)$ by $B_0(x) = 1$, $B_n'(x) = n B_{n-1}(x)$ and $\int_0^1 B_n(x)\,dx = 0$ for $n \ge 1$. These conditions fix each $B_n(x)$: the first fixes it up to a constant and the second fixes the constant. So $B_1(x) = x - \frac12$ and $B_2(x) = x^2 - x + \frac16$. For $n \ge 2$, $B_n(1) - B_n(0) = \int_0^1 n B_{n-1}(x)\,dx = 0$, so $B_n(1) = B_n(0)$. Write $B_n = B_n(0)$. The rule for the derivative gives the Taylor expansion $B_n(x) = \sum_{j=0}^{n} \binom nj B_j x^{n-j}$, and putting $x = 1$ with $B_n(1) = B_n(0)$ for $n \ge 2$ gives $\sum_{j=0}^{n-1} \binom nj B_j = 0$. This is the recursion above with $m = n - 1$, so these $B_n$ are the Bernoulli numbers.

Now let $m \ge 2$ and let $f_m$ be the function $B_m(x)$ on $[0, 1]$, extended to the real line with period $1$. Since $B_m(1) = B_m(0)$, $f_m$ is continuous, and it is smooth except at the integers. For an integer $q \ne 0$ let $c_q^{(m)} = \int_0^1 B_m(x) e^{-2\pi i q x}\,dx$. Integrate by parts. For $m \ge 2$ the boundary term is a multiple of $B_m(1) - B_m(0) = 0$, and what is left is

$$c_q^{(m)} = \frac{1}{2\pi i q} \int_0^1 m B_{m-1}(x) e^{-2\pi i q x}\,dx = \frac{m}{2\pi i q} c_q^{(m-1)},$$

where $c^{(1)}_q$ is defined by the same integral with $m = 1$. For $m = 1$ the boundary term is $-\frac{1}{2\pi i q}(B_1(1) - B_1(0)) = -\frac1{2\pi i q}$, and the remaining integral, of $B_0 e^{-2\pi i q x}$, is $0$, so $c_q^{(1)} = -1/(2\pi i q)$. By induction $c_q^{(m)} = -m!/(2\pi i q)^m$ for $m \ge 1$. The mean value is $c_0^{(m)} = \int_0^1 B_m = 0$. The coefficients are $O(q^{-m})$ with $m \ge 2$, so the Fourier series of the continuous, piecewise smooth function $f_m$ converges absolutely and uniformly to $f_m$:

$$B_m(x) = -m! \sum_{q \ne 0} \frac{e^{2\pi i q x}}{(2\pi i q)^m}, \qquad 0 \le x \le 1.$$

Let $m = 2k$. Then $(2\pi i q)^{2k} = (-1)^k (2\pi q)^{2k}$ for $q$ and for $-q$, and the terms for $q$ and $-q$ are complex conjugates whose sum contains $e^{2\pi i q x} + e^{-2\pi i q x} = 2 \cos 2\pi q x$. Hence

$$B_{2k}(x) = (-1)^{k+1} \frac{2\,(2k)!}{(2\pi)^{2k}} \sum_{q \ge 1} \frac{\cos 2\pi q x}{q^{2k}}.$$

Put $x = 0$ to get $B_{2k} = (-1)^{k+1} \dfrac{2\,(2k)!}{(2\pi)^{2k}}\, \zeta(2k)$. Since $\zeta(2k) > 0$, the sign of $B_{2k}$ is $(-1)^{k+1}$, so $|B_{2k}| = (-1)^{k+1} B_{2k}$ and $\zeta(2k) = \frac12 |B_{2k}| (2\pi)^{2k}/(2k)!$. $\square$

The first four values deserve a statement of their own, since they are the ones that get used.

**Example C1.1.2.7.8 (the values at $r = 2, 4, 6, 8$, TAOCP eq. 1.2.7(7)).** The first four values of the theorem are

$$H_\infty^{(2)} = \frac{\pi^2}6, \qquad H_\infty^{(4)} = \frac{\pi^4}{90}, \qquad H_\infty^{(6)} = \frac{\pi^6}{945}, \qquad H_\infty^{(8)} = \frac{\pi^8}{9450}.$$

Node: TABN8N7259 · Lean: `TAOCP.S1_2_7.eq7`

The first, $\zeta(2) = \pi^2/6$, is the problem that Euler solved in 1735. These values give sharp bounds for sums that contain $H_n^{(2)}$, which appear in the average cost of several searching methods. All four are the cases $k = 1, 2, 3, 4$ of the theorem, so the proof is the arithmetic done after its statement, with $B_2 = \frac16$, $B_4 = -\frac1{30}$, $B_6 = \frac1{42}$ and $B_8 = -\frac1{30}$.

To eight digits, $\pi^2/6 = 1.6449341$, $\pi^4/90 = 1.0823232$, $\pi^6/945 = 1.0173431$ and $\pi^8/9450 = 1.0040774$. These agree with the sums: $1 + \frac1{16} + \frac1{81} + \cdots$ is $1.0823232$ for $r = 4$, and for $r = 8$ the first two terms give $1 + \frac1{256} = 1.0039063$, the third adds $\frac1{6561} = 0.0001524$ to make $1.0040587$, and all the later terms together add only the last $0.0000187$. For large $r$ the sum is almost all in its first two terms, which is the fact behind the estimate $\zeta(r) - 1 \approx 2^{-r}$ used above.

Back to the sums that have $H_k$ as a factor. The simplest is the sum of the $H_k$ themselves, and exchanging the order of summation does it.

**Theorem C1.1.2.7.9 (the sum of the first $n$ harmonic numbers, TAOCP eq. 1.2.7(8)).** For each integer $n \ge 0$,

$$\sum_{k=1}^{n} H_k = (n+1) H_n - n.$$

Node: TA398RK35R · Lean: `TAOCP.S1_2_7.eq8`

The sum of the first $n$ values of $H_k$ is almost $(n+1)$ times the last one. The correction $-n$ has the shape of the integral $\int_1^n \ln x\,dx = n \ln n - n + 1$, which is no accident, since $H_n$ is close to $\ln n$. Exercise 1.2.7-8 compares the sum with $\sum \ln k = \ln n!$, and the theorem is the case $m = 0$ of eq. 1.2.7(9). For $n = 5$, $H_1 + \cdots + H_5 = 1 + \frac32 + \frac{11}6 + \frac{25}{12} + \frac{137}{60} = \frac{87}{10}$ and $6 H_5 - 5 = \frac{137}{10} - 5 = \frac{87}{10}$, and for $n = 1$ both sides are $1$.

The proof counts the pairs $(j, k)$ with $1 \le j \le k \le n$ in two ways, once by $k$ and once by $j$.

*Proof.* Write $H_k$ as a sum and exchange the order of the sums, as in Section 1.2.3:

$$\sum_{k=1}^{n} H_k = \sum_{k=1}^{n} \sum_{j=1}^{k} \frac1j = \sum_{j=1}^{n} \sum_{k=j}^{n} \frac1j = \sum_{j=1}^{n} \frac{n+1-j}{j}.$$

Both orders run over the same set of pairs $(j, k)$ with $1 \le j \le k \le n$, and the inner sum on the right has $n - j + 1$ equal terms. Split the fraction as $\frac{n+1-j}{j} = \frac{n+1}{j} - 1$ and add over $j$ to get $(n+1) H_n - n$. $\square$

When $H_k$ is multiplied by a binomial coefficient, exchanging sums no longer suffices, and the formula takes the form of an integration by parts.

**Theorem C1.1.2.7.10 (the sum with binomial weights, TAOCP eq. 1.2.7(9)).** For integers $m \ge 0$ and $n \ge 0$,

$$\sum_{k=1}^{n} \binom km H_k = \binom{n+1}{m+1} \Bigl(H_{n+1} - \frac1{m+1}\Bigr).$$

Node: TAF82ZCVZC · Lean: `TAOCP.S1_2_7.eq9`

The weights $\binom km$ are polynomials of degree $m$ in $k$. For $m = 0$ the formula is eq. 1.2.7(8): $(n+1)(H_{n+1} - 1) = (n+1) H_n + 1 - (n+1) = (n+1) H_n - n$. The right side is the sum $\sum_k \binom km = \binom{n+1}{m+1}$ times $H_{n+1}$, minus a correction, which is the pattern of integration by parts and has the same shape as $\int_1^n x^m \ln x\,dx = \frac{n^{m+1}}{m+1}(\ln n - \frac1{m+1}) + \frac1{(m+1)^2}$. For $m = 2$ and $n = 6$, the left side is $\sum_{k=1}^{6} \binom k2 H_k = 0 + 1 \cdot \frac32 + 3 \cdot \frac{11}6 + 6 \cdot \frac{25}{12} + 10 \cdot \frac{137}{60} + 15 \cdot \frac{49}{20} = \frac{949}{12}$, and the right side is $\binom73 (H_7 - \frac13) = 35 \cdot (\frac{363}{140} - \frac13) = 35 \cdot \frac{949}{420} = \frac{949}{12}$.

The shortest proof is by induction. The two sides agree at $n = 0$, so it is enough to show that the right side increases by $\binom nm H_n$ from $n-1$ to $n$, which is a computation with Pascal's rule and the absorption rule of Section 1.2.6. Summation by parts, which is how the formula is found, follows as a second proof.

*Proof by induction on $n$.* For $n = 0$ the left side is the empty sum $0$. The right side is $\binom1{m+1}(H_1 - \frac1{m+1})$, which for $m = 0$ is $1 \cdot (1 - 1) = 0$, and for $m \ge 1$ is $0$ because $\binom1{m+1} = 0$. Now let $n \ge 1$ and suppose that the formula holds for $n - 1$. Call the right side $R(n)$. It is enough to show that $R(n) - R(n-1) = \binom nm H_n$. Use $\binom{n+1}{m+1} = \binom n{m+1} + \binom nm$ and $H_{n+1} = H_n + \frac1{n+1}$ to write

$$R(n) = \binom{n+1}{m+1} H_n + \frac{1}{n+1}\binom{n+1}{m+1} - \frac1{m+1} \binom{n+1}{m+1}.$$

The absorption rule of Section 1.2.6 gives $\frac{1}{n+1}\binom{n+1}{m+1} = \frac1{m+1}\binom nm$. Also $R(n-1) = \binom n{m+1}(H_n - \frac1{m+1})$, so

$$R(n) - R(n-1) = \Bigl(\binom{n+1}{m+1} - \binom n{m+1}\Bigr) H_n + \frac1{m+1}\binom nm - \frac1{m+1}\Bigl(\binom{n+1}{m+1} - \binom n{m+1}\Bigr).$$

Both differences of binomial coefficients equal $\binom nm$ by Pascal's rule. So the last two terms cancel and $R(n) - R(n-1) = \binom nm H_n$. $\square$

*Second proof, by parts.* Summation by parts (exercise 1.2.7-10) states that $\sum_{1 \le k < n}(a_{k+1} - a_k) b_k = a_n b_n - a_1 b_1 - \sum_{1 \le k < n} a_{k+1}(b_{k+1} - b_k)$. Take $a_k = \binom k{m+1}$ and $b_k = H_k$, so that $a_{k+1} - a_k = \binom km$ by Pascal's rule and $b_{k+1} - b_k = \frac1{k+1}$. Replace $n$ by $n+1$. The sum of $\binom km H_k$ over $1 \le k \le n$ is then $\binom{n+1}{m+1} H_{n+1} - \binom1{m+1}H_1 - \sum_{1 \le k \le n} \binom{k+1}{m+1}\frac1{k+1}$. By absorption, $\binom{k+1}{m+1}\frac1{k+1} = \frac1{m+1}\binom km$. The sum of $\binom km$ over $0 \le k \le n$ is $\binom{n+1}{m+1}$ (eq. 1.2.6(11)), so the sum over $1 \le k \le n$ is $\binom{n+1}{m+1} - [m = 0]$, and $\binom1{m+1}H_1 = [m = 0]$. The two terms with $[m = 0]$ contribute $-[m = 0] + \frac1{m+1}[m = 0]$, which is $0$ because $m + 1 = 1$ when $m = 0$. What is left is $\binom{n+1}{m+1} H_{n+1} - \frac1{m+1}\binom{n+1}{m+1}$. $\square$

The last sum of the section has $x^k$ as well as a binomial coefficient, so the way in is a recursion in $n$.

**Theorem C1.1.2.7.11 (the step of the proof of Theorem 1.2.7A, TAOCP eq. 1.2.7(10)).** Let $x \ne -1$ and $S_n = \sum_{k} \binom nk x^k H_k$. Then $S_1 = x$ and $S_{n+1} = (x + 1) S_n + \frac{(x+1)^{n+1} - 1}{n+1}$ for $n \ge 0$, and for $n \ge 1$

$$\frac{S_n}{(x+1)^n} = H_n - \sum_{k=1}^{n} \frac1{k(x+1)^k}.$$

Node: TAYWT10542 · Lean: `TAOCP.S1_2_7.eq10`, `TAOCP.S1_2_7.S_succ`

The formula is exact: the sum with $H_k$ has become $H_n$ minus a partial sum of a series, and that series is the one of $\ln(1/(1-z))$ from Section 1.2.9 at $z = 1/(x+1)$. So the theorem is the exact form behind Theorem 1.2.7A, which only says that the partial sum is close to the logarithm. For $x = 1$ and $n = 3$, $S_3 = \binom31 H_1 + \binom32 H_2 + \binom33 H_3 = 3 + \frac92 + \frac{11}6 = \frac{28}3$, so the left side of the formula is $\frac{28}{3 \cdot 8} = \frac76$, and the right side is $H_3 - (\frac12 + \frac18 + \frac1{24}) = \frac{11}6 - \frac23 = \frac76$. The recursion agrees: $S_3 = 2 S_2 + \frac{2^3 - 1}{3}$ with $S_2 = 2 H_1 + H_2 = \frac72$, so $S_3 = 7 + \frac73 = \frac{28}3$.

The key is that Pascal's rule splits $\binom{n+1}{k}$ into two sums, one of which is $S_n$ itself while the other is $xS_n$ plus a term that absorption turns into a binomial sum.

*Proof.* Since $H_0 = 0$, $S_1 = \binom10 \cdot 0 + \binom11 x H_1 = x$. For the recursion, use $\binom{n+1}k = \binom nk + \binom n{k-1}$:

$$S_{n+1} = \sum_k \binom nk x^k H_k + \sum_{k \ge 1} \binom n{k-1} x^k H_k.$$

The first sum is $S_n$. In the second, put $H_k = H_{k-1} + \frac1k$ and $x^k = x \cdot x^{k-1}$; it splits into $x \sum_{k \ge 1}\binom n{k-1} x^{k-1} H_{k-1} = x S_n$ and $x\sum_{k \ge 1} \binom n{k-1}\frac{x^{k-1}}{k}$. In the last sum use absorption in the form $\binom n{k-1}\frac1k = \frac1{n+1}\binom{n+1}{k}$, which turns it into $\frac1{n+1}\sum_{k \ge 1}\binom{n+1}{k} x^k = \frac{(x+1)^{n+1} - 1}{n+1}$. Together, $S_{n+1} = (x + 1) S_n + \frac{(x+1)^{n+1} - 1}{n+1}$. Divide by $(x+1)^{n+1}$:

$$\frac{S_{n+1}}{(x+1)^{n+1}} = \frac{S_n}{(x+1)^n} + \frac1{n+1} - \frac1{(n+1)(x+1)^{n+1}}.$$

Let $T_n = S_n/(x+1)^n$. The last equation says $T_k - T_{k-1} = \frac1k - \frac1{k (x+1)^k}$ for each $k \ge 1$. Also $T_0 = S_0 = H_0 = 0$, and the case $k = 1$ agrees with $T_1 = x/(x+1) = 1 - \frac1{x+1}$. Add the differences for $k = 1, \ldots, n$, which telescope, to get $T_n = H_n - \sum_{k=1}^{n}\frac1{k(x+1)^k}$. $\square$

What remains is to replace the partial sum by the logarithm and to bound the error.

**Theorem C1.1.2.7.12 (a sum of binomial terms with $H_k$, TAOCP Theorem 1.2.7A).** Let $x > 0$ and $n \ge 1$. Then

$$\sum_{k=1}^{n} \binom nk x^k H_k = (x+1)^n \Bigl(H_n - \ln\Bigl(1 + \frac1x\Bigr)\Bigr) + \epsilon, \qquad 0 < \epsilon < \frac1{x(n+1)}.$$

Node: TA179D7MH2 · Lean: `TAOCP.S1_2_7.theoremA`

For large $n$ and fixed $x$ the sum is $(x+1)^n$ times $H_n - \ln(1 + 1/x)$, and the error does not even grow with $n$: it is below $1/(x(n+1))$, while the main term grows like $(x+1)^n \ln n$. So $S_n / (x+1)^n = H_n - \ln(1 + 1/x) + o(1)$, and the case $x = 1$ reads $\sum_k \binom nk H_k \approx 2^n (H_n - \ln 2)$. The condition $x > 0$ is used by the proof, which needs $0 < y < 1$ for a convergent series with positive terms. For $x = -1$ the logarithm is not defined, and exercise 1.2.7-9 asks for the exact value of the sum in that case.

For $x = 1$ and $n = 10$ the exact sum is $S_{10} = \frac{721213}{315} = 2289.56508$ and the main term is $2^{10}(H_{10} - \ln 2) = 1024 \cdot (2.928968 - 0.693147) = 2289.48078$, so $\epsilon = 0.08430$ against a bound of $\frac1{1 \cdot 11} = 0.0909$. For $x = 2$ and $n = 5$ the sum is $S_5 = \frac{2282}5 = 456.4$, the main term is $3^5(H_5 - \ln\frac32) = 456.3220$, and $\epsilon = 0.0780$ against a bound of $\frac1{2 \cdot 6} = 0.0833$. In both cases the bound is within ten percent of the truth, so it is nearly sharp.

The proof takes the exact formula of the last theorem and replaces the partial sum of the logarithmic series by its limit; the tail that is cut off is the error, and a geometric series bounds it.

*Proof.* By eq. 1.2.7(10), $S_n = (x+1)^n(H_n - \sum_{k=1}^{n} \frac1{k(x+1)^k})$. Let $y = 1/(x+1)$, so $0 < y < 1$. The series $\sum_{k \ge 1} y^k/k$ converges to $-\ln(1 - y)$ (Section 1.2.9, eq. 1.2.9(17)), and since $1 - y = x/(x+1)$, $-\ln(1 - y) = \ln\frac{x+1}x = \ln(1 + 1/x)$. So

$$\sum_{k=1}^{n}\frac{y^k}k = \ln\Bigl(1 + \frac1x\Bigr) - \sum_{k > n}\frac{y^k}k.$$

Let $\delta_n = \sum_{k > n} y^k/k$, which is positive. For $k > n$, $\frac1k \le \frac1{n+1}$, so $\delta_n < \frac1{n+1} \sum_{k \ge n+1} y^k = \frac{y^{n+1}}{(n+1)(1 - y)}$, and with $y/(1-y) = 1/x$ this is $\frac{y^n}{(n+1)x}$. Hence $S_n = (x+1)^n(H_n - \ln(1 + 1/x) + \delta_n)$, and $\epsilon = (x+1)^n \delta_n$ satisfies $0 < \epsilon < (x+1)^n \frac{y^n}{(n+1) x} = \frac1{x(n+1)}$. $\square$

### Algorithms and programs

Section 1.2.7 has no algorithm and no program. The one computation in it is the exact evaluation of $H_n$ as a fraction, and each formula above can be tested with rational arithmetic. To test eq. 1.2.7(9), for instance, add $\binom km H_k$ over $1 \le k \le n$ with exact fractions in a language that has them, and compare the result with $\binom{n+1}{m+1}(H_{n+1} - \frac1{m+1})$ for several $m$ and $n$.

### The exercises

Begin with exercises 1.2.7-1 and 4, which give a feeling for the size of $H_n$, and then 1.2.7-2 and 3, which repeat the argument of eq. 1.2.7(2) with other bounds; exercise 1.2.7-16 writes a sum of odd reciprocals in terms of $H_n$. Exercises 1.2.7-10, 11, 14, 15 and 21 train summation by parts and the exchange of sums: 1.2.7-10 proves the rule that eq. 1.2.7(9) needs, and 1.2.7-11 is its first use. Exercise 1.2.7-6 connects $H_n$ with the Stirling numbers of Section 1.2.6, and 1.2.7-13 and 25 are identities with short proofs by induction on $n$. Exercises 1.2.7-8 and 9 go with eq. 1.2.7(8) and Theorem 1.2.7A, and test the proofs of this chapter most directly. Exercises 1.2.7-17, 18 and 19 ask about the numerators and denominators of harmonic numbers and use number theory, so they belong after Section 1.2.4. The last group uses calculus and the gamma function: 1.2.7-20 is the analytic way to the sums of Theorem 1.2.7A, and 1.2.7-23 and 24 extend $H_n$ to noninteger $n$ and give the product for $1/\Gamma(x)$.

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

### Lean

The Lean file for this section proves eqs. (1) to (10) and Theorem 1.2.7A, and the places where it is weaker than this chapter are worth knowing. Eq. (3) appears only as the limit $H_n - \ln n \to \gamma$ together with the bounds $\ln n + \gamma < H_n < \ln(n+1) + \gamma$; the terms $\frac1{2n}$, $\frac1{12n^2}$ and $\frac1{120n^4}$ and the bound on $\epsilon$ are not there, so Theorem C1.1.2.7.3 rests on the proof above. The harmonic numbers of order $r$ and the zeta function are taken for natural numbers $r \ge 2$ only, and for these the bound is $2$, which is the bound $r/(r-1)$ at its worst case $r = 2$; the real exponents near $1$, where the bound is interesting, are left out. Eq. (6) comes from the values of the zeta function at even integers in Mathlib, whose Bernoulli numbers have the same sign convention $B_1 = -\frac12$ as the book, and not from the Fourier argument given here; eq. (7) gives all four values. The identities (8), (9) and (10) are proved by induction on $n$, as above, and Theorem 1.2.7A is proved with $\epsilon$ defined as the difference of the two sides, shown to lie strictly between $0$ and $1/(x(n+1))$.

### Notes and history

The divergence of the harmonic series was known to Nicole Oresme in the 14th century and was proved again by Pietro Mengoli in 1650 and by Jakob Bernoulli in 1689. The proof by blocks of $2^m$ terms is Oresme's. Leonhard Euler studied the partial sums in 1734 and 1735, found the asymptotic series and the constant, and soon computed the constant to 15 decimal places. In the same years he found $\zeta(2) = \pi^2/6$ and then the values at all even integers, which settled the problem that Mengoli had posed in 1650 and that Jakob and Johann Bernoulli had tried in vain. Euler's series for $H_n$ diverges; the theory of such series, with an error bounded by the first term left out, belongs to Section 1.2.11.

The Bernoulli numbers come from the formula for the sum of powers $1^p + \cdots + n^p$, and they appear in the posthumous book of Jakob Bernoulli, *Ars Conjectandi* (1713). The proof above by Fourier series of the Bernoulli polynomials is classical, and it needs nothing beyond the formula for Fourier coefficients. The letter $H$ for these numbers is the choice of TAOCP.

The numerator of $H_{p-1}$ is divisible by $p$ for an odd prime $p$ (exercise 1.2.7-17), a theorem of E. Waring of 1782, and J. Wolstenholme proved in 1862 that for $p \ge 5$ it is divisible by $p^2$. The number $H_n$ is an integer only for $n = 0$ and $n = 1$ (exercise 1.2.7-19): L. Theisinger proved in 1915 that $H_n$ is not an integer for $n \ge 2$, and J. Kürschák proved in 1918 that no sum $\frac1m + \frac1{m+1} + \cdots + \frac1n$ with $n > m \ge 1$ is an integer. The function $\psi(x + 1) + \gamma$ extends $H_x$ to noninteger $x$ (exercise 1.2.7-23).

The sums of this section are a first example of a method that the next two sections develop: find a closed form with a recursion or a generating function, and then approximate it. Section 1.2.9 gives the series of $\ln(1/(1-z))$ that Theorem 1.2.7A uses.
