---
title: Scales and asymptotic series
follows: "1.2.11.1"
sources: [Knu97, GKP94, dBr81, GrKn90]
reads_with: [GKP94:9.3, GKP94:9.4, dBr81:2, GrKn90:2.1]
requires: [P2, P3, P5.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Scales and asymptotic series

### Statement

A statement such as $f = O(g)$ bounds $f$ but approximates nothing. An approximation with a known error is a sum of terms, each negligible beside the one before. To make that precise, the terms must be taken from a fixed list of comparison functions, a scale, and the sum must satisfy a condition at every length, which is the definition of an asymptotic expansion.

Here $x$ is a real number that tends to $+\infty$, and all functions are real valued and defined for $x \ge x_1$ with some $x_1$. A statement for an integer $n$ is the same with $x = n$. The symbols $O$ and $o$ have the meaning of Chapter 1, with the constants allowed to depend on the functions but not on $x$.

**Definition P5.2.1 (asymptotic scale).** A sequence of functions $\varphi_0, \varphi_1, \varphi_2, \dots$ is an *asymptotic scale* (as $x \to \infty$) when $\varphi_k(x) \ne 0$ for large $x$ and $\varphi_{k+1} = o(\varphi_k)$ for each $k \ge 0$.

Lean: the project has no definition of a scale. Mathlib has `Asymptotics.IsLittleO`, written `f =o[Filter.atTop] g`, for the relation $\varphi_{k+1} = o(\varphi_k)$.

**Example P5.2.2.** The functions $\varphi_k(x) = x^{-k}$ form a scale, since $\varphi_{k+1}/\varphi_k = 1/x \to 0$. So do the functions $\varphi_k(x) = x^{\alpha - k}$ for any real $\alpha$, which have the same ratio. A series in it is a series in $1/x$ with a fixed leading power.

**Example P5.2.3.** The functions $\varphi_k(x) = (\ln x)^{-k}$ form a scale: the ratio is $1/\ln x \to 0$, only more slowly. The functions $\varphi_k(x) = x^{-k/2}$ form a scale with the ratio $x^{-1/2}$, and a series in this scale has half-integer steps, as in the expansion of $\sum \sqrt{k}$ in Chapter 3. The sequence $\varphi_k(x) = 1/x$ for all $k$ is not a scale, since the ratio is $1$.

Each partial sum must be accurate to the size of its last term; asking only that the full sum tend to $f$ would say nothing about the terms.

**Definition P5.2.4 (asymptotic expansion).** Let $(\varphi_k)$ be a scale and let $a_0, a_1, \dots$ be real numbers. Write
$$f(x) \sim a_0 \varphi_0(x) + a_1 \varphi_1(x) + a_2 \varphi_2(x) + \cdots \qquad (x \to \infty)$$
when for each $m \ge 0$
$$f(x) - \sum_{k=0}^{m} a_k \varphi_k(x) = o(\varphi_m(x)).$$
The series on the right is an *asymptotic expansion* of $f$, or an asymptotic series for $f$. The series need not converge.

Lean: the project has no definition of an asymptotic expansion, and a statement in Lean writes the $m$ conditions out, each as an `IsLittleO` statement of Mathlib.

The definition has an equivalent form that states an error bound. If $f - \sum_{k \le m} a_k \varphi_k = o(\varphi_m)$ for all $m$, then $f - \sum_{k \le m} a_k \varphi_k = a_{m+1}\varphi_{m+1} + o(\varphi_{m+1}) = O(\varphi_{m+1})$. In the other direction, $O(\varphi_{m+1})$ is $o(\varphi_m)$ since $\varphi_{m+1} = o(\varphi_m)$. So the definition says the same as $f - \sum_{k < m} a_k \varphi_k = O(\varphi_m)$ for each $m$, the form of Chapter 1; this chapter uses both.

**Example P5.2.5.** The function $f(x) = 1/(x - 1)$ has the expansion $x^{-1} + x^{-2} + x^{-3} + \cdots$ in the scale $x^{-k-1}$. The geometric sum gives, for $x > 1$, $f(x) - \sum_{k=1}^{m} x^{-k} = x^{-m}/(x - 1)$, and this is $O(x^{-m-1})$ with the witness $(2, 2)$, because $x - 1 \ge x/2$ for $x \ge 2$. At $x = 10$ the partial sum with $m = 3$ is $0.111$, the function is $0.1111\ldots$ and the difference is $1.1 \cdot 10^{-4}$, which is $x^{-3}/(x-1) = 1/9000$.

**Example P5.2.6.** The function $f(x) = \sqrt{x^2 + 1} - x$ has the expansion $\frac{1}{2x} - \frac{1}{8x^3} + \frac{1}{16 x^5} - \cdots$ in the scale $x^{-2k-1}$. At $x = 3$ the exact value is $0.16227766$, and the partial sums are $0.16667$, $0.16204$ and $0.16229$ for one, two and three terms. The error after one term is $-0.00439$, and the next term is $-1/(8 \cdot 27) = -0.00463$, close to the error; the first omitted term estimates what is left.

If a function could have two expansions in one scale, the coefficients would mean nothing. It cannot.

**Theorem P5.2.7 (uniqueness of the coefficients).** If $(\varphi_k)$ is a scale and $f \sim \sum a_k \varphi_k$ and $f \sim \sum b_k \varphi_k$, then $a_k = b_k$ for all $k$. In a given scale a function has at most one expansion, but a given expansion belongs to many functions.

The next two examples show the two halves of the statement.

**Example P5.2.8.** For $f(x) = 1/(x-1)$ and the scale $x^{-k}$ the coefficients are $a_0 = 0$ and $a_k = 1$ for $k \ge 1$, and no other choice is possible. For $f(x) = 1/x$ only $a_1 = 1$ is not $0$.

**Example P5.2.9.** The function $e^{-x}$ is $o(x^{-m})$ for every $m$, so it has the expansion $0 + 0 \cdot x^{-1} + 0 \cdot x^{-2} + \cdots$ in the scale $x^{-k}$. The functions $1/(x-1)$ and $1/(x-1) + e^{-x}$ have the same expansion, and they differ at every $x$. An expansion records a function only up to terms smaller than every power of $1/x$.

A convergent series is the case that needs no new idea.

**Theorem P5.2.10 (convergent series).** Let $\sum_{k \ge 0} a_k z^k$ converge for some $z_0 \ne 0$. Then $f(x) = \sum a_k x^{-k}$ is defined for $x > 1/|z_0|$ and $f(x) \sim \sum a_k x^{-k}$ as $x \to \infty$ in the scale $x^{-k}$.

Lean: `TAOCP.S1_2_11.eq11` states that the sum is $a_0 + \dots + a_m z^m + O(z^{m+1})$ near $z = 0$ for a complex $z$ (proved in tamnd/taocp-lean).

**Example P5.2.11.** The function $\ln(1 + 1/x) = \sum_{k \ge 1} (-1)^{k+1}/(k x^k)$ converges for $x > 1$, so it has the expansion $\frac1x - \frac{1}{2x^2} + \frac{1}{3x^3} - \cdots$. At $x = 10$ the value is $0.0953102$ and the three-term sum is $0.0953333$.

**Example P5.2.12.** The function $e^{1/x} = \sum x^{-k}/k!$ has the expansion $1 + \frac1x + \frac{1}{2x^2} + \frac{1}{6x^3} + \cdots$. This is the best case: at a fixed $x$ the error of the partial sum goes to zero as $m \to \infty$, which does not happen for a divergent expansion.

Divergence is the reason for the definition, since a convergent series would not need it. The first divergent expansion, of the integral $E(x)$, comes with a remainder that can be written exactly. Its proof is a finite geometric sum.

**Theorem P5.2.13 (a divergent expansion).** Let $E(x) = e^x \int_x^\infty e^{-t}\,\frac{dt}{t}$ for $x > 0$. Then for $m \ge 0$
$$E(x) = \sum_{k=0}^{m-1} (-1)^k \frac{k!}{x^{k+1}} + R_m(x), \qquad R_m(x) = (-1)^m \int_0^\infty \frac{u^m e^{-u}}{x^m (x + u)}\,du,$$
and $0 < (-1)^m R_m(x) < m!/x^{m+1}$. So $E(x) \sim \sum_{k \ge 0} (-1)^k k!\,x^{-k-1}$, the remainder has the sign of the first omitted term, and its size is less than the first omitted term. The series diverges for every $x$.

**Example P5.2.14.** At $x = 10$ the function is $E(10) = 0.0915633339$. The partial sums with $m = 1, 2, 3, 4, 5$ terms are $0.1$, $0.09$, $0.092$, $0.0914$ and $0.09164$, with errors $-8.4 \cdot 10^{-3}$, $+1.6 \cdot 10^{-3}$, $-4.4 \cdot 10^{-4}$, $+1.6 \cdot 10^{-4}$ and $-7.7 \cdot 10^{-5}$. The signs alternate and each error is less than the next term in absolute value.

The terms $k!/10^{k+1}$ cannot keep falling, since their ratio is $(k+1)/10$.

**Example P5.2.15.** The numbers $m!/10^{m+1}$ for $m = 0, 1, \dots, 12$ fall from $0.1$ to $3.6288 \cdot 10^{-5}$ at $m = 9$ and $m = 10$ and then rise: the term at $m = 12$ is $4.79 \cdot 10^{-5}$ and the term at $m = 15$ is $1.3 \cdot 10^{-4}$. The best partial sums stop near the smallest term. The sum of ten terms ($m = 10$, the last term $k = 9$) has the error $+1.77 \cdot 10^{-5}$, and the sum of nine terms has the error $-1.86 \cdot 10^{-5}$.

The method is not special to $E$; a rational kernel gives a series in odd powers of $1/x$.

**Theorem P5.2.16 (a second divergent expansion).** For $x > 0$ let $g(x) = \int_0^\infty \frac{e^{-xt}}{1 + t^2}\,dt$. Then $g(x) \sim \sum_{k \ge 0} (-1)^k (2k)!\,x^{-2k-1}$, and the remainder after $m$ terms has absolute value less than $(2m)!/x^{2m+1}$.

**Example P5.2.17.** At $x = 10$ the function is $g(10) = 0.0981910350$. The sums for $m = 1, 2, 3$ terms are $0.1$, $0.098$ and $0.09824$, with errors $-1.8 \cdot 10^{-3}$, $+1.9 \cdot 10^{-4}$ and $-4.9 \cdot 10^{-5}$. The bound for $m = 3$ is $6!/10^7 = 7.2 \cdot 10^{-5}$.

**Example P5.2.18.** At $x = 20$ the first three terms give $0.0497575$ and the function is $0.0497570027$, so the error is $-4.97 \cdot 10^{-7}$ and the bound is $5.6 \cdot 10^{-7}$. A doubling of $x$ makes the error $98$ times smaller, and the bound is $128$ times smaller, the factor $2^7$ of the power $x^{-7}$.

With the number of terms fixed, the accuracy improves like a power of $x$. At a fixed $x$, by contrast, a divergent series has a limited accuracy, and the next theorem measures it.

**Theorem P5.2.19 (the limit of accuracy).** Let $N \ge 1$ be an integer. In the series for $E(N)$, the terms $N!/N^{N+1}$ at $k = N - 1$ and $k = N$ are the smallest in absolute value, and the series truncated before one of these terms has an error less than $N!/N^{N+1} \le e\,N^{-1/2} e^{-N}$.

**Example P5.2.20.** For $N = 10$ the smallest term is $10!/10^{11} = 3.6288 \cdot 10^{-5}$, and the bound $e N^{-1/2} e^{-N}$ is $3.90 \cdot 10^{-5}$, less than 8 percent more. Stirling's formula, proved in Chapter 4, gives the finer estimate $\sqrt{2\pi/N}\,e^{-N} = 3.60 \cdot 10^{-5}$.

**Example P5.2.21.** For $g$ at $x = 10$ the terms $(2k)!/10^{2k+1}$ have the ratio $(2k+2)(2k+1)/100$, which is below $1$ for $k \le 4$ and above $1$ for $k \ge 5$. So the smallest term is the term $k = 5$, with the size $10!/10^{11} = 3.6288 \cdot 10^{-5}$ again, and the error after the terms $k = 0, \dots, 4$ is $-1.7 \cdot 10^{-5}$.

### Proof

The uniqueness theorem is proved by looking at the first place where two expansions could differ.

*Proof of the uniqueness.* Suppose that $a_k \ne b_k$ for some $k$, and let $j$ be the least such index. The differences $f - \sum_{k < j} a_k \varphi_k$ and $f - \sum_{k < j} b_k \varphi_k$ are the same function, call it $h$. The first expansion gives $h = a_j \varphi_j + o(\varphi_j)$, and the second gives $h = b_j \varphi_j + o(\varphi_j)$. Subtract: $(a_j - b_j)\varphi_j = o(\varphi_j)$. Divide by $\varphi_j$: the constant $a_j - b_j$ is $o(1)$, so it is $0$. This contradicts the choice of $j$. $\square$

For a convergent series the idea is that the tail is dominated by a geometric series.

*Proof of the theorem on convergent series.* The statement is eq. 1.2.11.1(11) in the variable $z = 1/x$. Put $r_0 = |z_0|$. The terms $a_k z_0^k$ tend to $0$, so $|a_k| \le C r_0^{-k}$ for a constant $C$. For $|z| \le r_0/2$, $\bigl|\sum_{k > m} a_k z^k\bigr| \le C \sum_{k > m} (|z|/r_0)^k = C (|z|/r_0)^{m+1}/(1 - |z|/r_0) \le 2C r_0^{-m-1} |z|^{m+1}$. This is $O(x^{-m-1})$, which is the form $O(\varphi_{m+1})$ of the definition. $\square$

For $E$, a finite geometric sum gives the terms and the remainder together.

*Proof of the theorem on $E$.* Put $t = x + u$ in the integral. Then $E(x) = \int_0^\infty e^{-u}/(x + u)\,du$. For $u \ge 0$ and $m \ge 0$ the finite geometric sum gives
$$\frac{1}{x + u} = \sum_{k=0}^{m-1} \frac{(-u)^k}{x^{k+1}} + \frac{(-u)^m}{x^m (x + u)}.$$
Multiply by $e^{-u}$ and integrate over $u \ge 0$. Since $\int_0^\infty u^k e^{-u}\,du = k!$, the sum gives $\sum_{k < m} (-1)^k k!/x^{k+1}$ and the last term gives $R_m(x)$ as stated. The integrand of $(-1)^m R_m$ is positive. Since $x + u > x$, $(-1)^m R_m < \frac{1}{x^{m+1}} \int_0^\infty u^m e^{-u}\,du = m!/x^{m+1}$. The right side is the absolute value of the term $k = m$. So $R_m = O(x^{-m-1})$ for each $m$, which is the definition. The terms do not tend to $0$ as $k \to \infty$ since the ratio of consecutive terms is $(k+1)/x$, so the series diverges for each $x$. $\square$

*Proof of the theorem on $g$.* The same geometric sum works, now in the variable $-t^2$. For $t \ge 0$ it gives $\frac{1}{1 + t^2} = \sum_{k=0}^{m-1} (-t^2)^k + \frac{(-t^2)^m}{1 + t^2}$. Multiply by $e^{-xt}$, integrate, and use $\int_0^\infty t^j e^{-xt}\,dt = j!/x^{j+1}$. The remainder is $(-1)^m \int_0^\infty t^{2m} e^{-xt}/(1 + t^2)\,dt$, and its absolute value is below $\int_0^\infty t^{2m} e^{-xt}\,dt = (2m)!/x^{2m+1}$. $\square$

The limit of accuracy needs the place where the terms stop falling, which the ratio of consecutive terms gives, and a bound for $N!$, which comes from the concavity of the logarithm.

*Proof of the limit of accuracy.* The ratio of the terms $k + 1$ and $k$ in the series for $E(N)$ is $(k+1)/N$. It is less than $1$ for $k < N - 1$, equal to $1$ for $k = N - 1$ and larger than $1$ for $k > N - 1$. So the terms fall until $k = N - 1$, they are equal at $k = N - 1$ and $k = N$, and then they rise. Hence $N!/N^{N+1}$ is the smallest. By the theorem on $E$, truncation before the term $k = N$ or the term $k = N - 1$ has an error less than that term. For the bound, use $N! \le e \sqrt{N} (N/e)^N$ for $N \ge 1$. The function $\ln$ is concave, so on each interval $[k, k+1]$ its graph is above the chord, and $\int_k^{k+1} \ln t\,dt \ge \frac12(\ln k + \ln(k+1))$. Add these for $k = 1, \dots, N-1$: $\int_1^N \ln t\,dt \ge \ln N! - \frac12 \ln N$. With $\int_1^N \ln t\,dt = N \ln N - N + 1$ this gives $\ln N! \le N \ln N - N + \frac12 \ln N + 1$, which is the claim. With this, $N!/N^{N+1} \le e\sqrt{N} N^N e^{-N}/N^{N+1} = e N^{-1/2} e^{-N}$. $\square$

### Examples

**Example P5.2.22 (the size of the best answer).** At $x = 10$ the best partial sum for $E(x)$ has an error of $1.8 \cdot 10^{-5}$, and no truncation does better. A convergent series in $1/x$ would reach any accuracy. A reader who needs $E(10)$ to $10^{-8}$ must use another method: a continued fraction, or an integral computed by a numerical rule. At $x = 50$ the smallest term is about $e^{-50}\sqrt{2\pi/50}\approx 6.8 \cdot 10^{-23}$, and this is usually enough.

**Example P5.2.23 (an expansion with logarithms).** The scale $\varphi_k(x) = x (\ln x)^{-k-1}$ is the natural one for the logarithmic integral $\mathrm{li}(x) \sim \sum_k k!\,x/(\ln x)^{k+1}$, but the coefficients $k!$ grow fast and the series diverges for every $x$. In algorithm analysis the scale $n^{-k}$ with a few logarithms in the first terms is the usual one, as in $H_n = \ln n + \gamma + \frac{1}{2n} - \frac{1}{12 n^2} + \cdots$ of Chapter 3.

**Example P5.2.24 (what an expansion cannot say).** The expansion of $f(x) = 1/x$ does not tell that $f$ is positive, and the expansion $0$ is the expansion of $e^{-x}$ and of $e^{-x}\sin(e^x)$. In the scale $x^{-k}$, two functions with the same expansion differ by a function smaller than every power of $1/x$.

### Exercises

Exercises 1, 3 and 4 test the definitions and the uniqueness theorem; Exercise 3 removes the hypothesis of a scale and asks which form of the definition survives. Exercises 2 and 7 try the method of Theorem P5.2.16 on new integrals, Exercise 5 returns to the limit of accuracy for $g$, and Exercises 6 and 8 prove facts that the examples used.

1. [M10] Decide which of these are scales as $n \to \infty$: (a) $\varphi_k = n^{1-k}$, (b) $\varphi_k = (k+1)^{-n}$, (c) $\varphi_k = 1/n$ for all $k$, (d) $\varphi_k = n^{-k}(2 + (-1)^n)$.
2. [M20] Show that $\int_0^\infty e^{-xt}/(1 + t^3)\,dt \sim \sum_{k \ge 0} (-1)^k (3k)!\,x^{-3k-1}$, with the bound $(3m)!/x^{3m+1}$ for the remainder after $m$ terms, and test it at $x = 10$ with $m = 3$.
3. [M22] Let $\varphi_k = 1/x$ for every $k \ge 0$, which is not a scale. Show that the $O$-form of the definition holds for $f(x) = 1/x$ with every coefficient sequence, so that it fixes nothing, and that the $o$-form fixes the coefficients $1, 0, 0, \dots$.
4. [M15] Give a function that is positive for all $x$ and has the same expansion in $x^{-k}$ as $1/(x-1)$ but takes a different value at every $x$.
5. [M25] Find the index $k$ of the smallest term of the series for $g(x)$ at $x = 10$, and the least error that a truncation can have, using the exact value $g(10) = 0.0981910350$ and the partial sums.
6. [M24] Show for an integer $N \ge 1$ that $N!/N^{N+1} \le e N^{-1/2} e^{-N}$, using $N! \le e\sqrt{N}(N/e)^N$, and check the bound for $N = 1, 2, 5, 10$.
7. [M24] Let $F(x) = e^{x^2} \int_x^\infty e^{-t^2}\,dt$. Show $F(x) = \int_0^\infty e^{-2xu - u^2}\,du$ and $F(x) \sim \sum_{j \ge 0} (-1)^j \frac{(2j)!}{j!\,(2x)^{2j+1}}$. Test at $x = 5$ with $m = 3$ terms.
8. [M22] For $x \ge 1$ let $h(x) = \sqrt{x^2 + 1} - x$. Show that the series $\sum_{k \ge 1} \binom{1/2}{k} x^{1-2k}$ has terms that fall in absolute value and alternate in sign, so the error is less than the first omitted term and has its sign. Test at $x = 3$.

### Lean

Without a definition of a scale or an expansion, a Lean statement writes the conditions out as little-o relations of Mathlib. What is proved is the convergent case: near $z = 0$ the sum of a power series is its first terms plus $O(z^{m+1})$. The estimates for $E$ and $g$, which are the heart of the section, have no Lean statement.

### Notes and history

Poincaré defined an asymptotic expansion for a divergent series in 1886, in a paper on the irregular integrals of linear differential equations, and Stieltjes treated the same problem for the series of $E$ in his thesis of the same year. The word "scale" and the proofs by the remainder of a geometric sum follow dBr81 Chapter 2, and the choice of $E$ and $g$ as examples agrees in idea with GKP94 Section 9.3 and GrKn90 Section 2.1. TAOCP Section 1.2.11.1 uses $O$ in the scale $n^{-k}$ and gives the same basic rules as the first part of this chapter.
