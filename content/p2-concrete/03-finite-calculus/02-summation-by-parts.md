---
title: Summation by parts and the harmonic numbers
sources: [GKP94, Knu97]
reads_with: [GKP94:2.6]
requires: [P1, P2.1, P2.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Summation by parts and the harmonic numbers

### Statement

The method of Section 3.1 says nothing about a product such as $k\,2^k$, whose factors are each easy and whose product is not on the list. Calculus overcomes the same difficulty with integration by parts, which trades the integral of $u\,v'$ for that of $v\,u'$. The discrete version needs a rule for the difference of a product first, and that rule has a shift where the derivative rule has none.

Section 3.1 also left a gap: the sum of falling powers fails for $m = -1$, where the division by $m + 1$ breaks down. The harmonic numbers fill it, and with summation by parts they give the sums of $k x^k$, $H_k$, $k H_k$ and $\binom{k}{m} H_k$ that TAOCP needs.

As in Section 3.1, $E$ is the shift: $E v(x) = v(x+1)$.

**Theorem P2.3.29 (difference of a product).** Let $u$ and $v$ be functions. Then

$$\Delta(uv) = u \, \Delta v + E v \, \Delta u = v \, \Delta u + E u \, \Delta v = u \, \Delta v + v \, \Delta u + \Delta u \, \Delta v.$$

Lean: Mathlib `fwdDiff_smul` (the third form, proved in Mathlib).

*Proof.* The idea is to change one factor at a time: from $u'v' - uv$, pass first to $uv'$ and then to $uv$. Write $u = u(x)$, $v = v(x)$, $u' = u(x+1)$ and $v' = v(x+1)$. Then $\Delta(uv)(x) = u'v' - uv$. Add and subtract $uv'$: $u'v' - uv = u(v' - v) + v'(u' - u) = u \Delta v + E v \Delta u$. The second form is the first with $u$ and $v$ exchanged. For the third form, write $E v = v + \Delta v$ in the first. $\square$

**Example P2.3.30.** A product of a polynomial and an exponential shows the rule at work, and how the shift enters. Let $u(x) = x$ and $v(x) = 2^x$. Then $\Delta u = 1$ and $\Delta v = 2^x$, so the theorem gives $\Delta(x 2^x) = x 2^x + 2^{x+1} = (x+2) 2^x$. Directly: $(x+1)2^{x+1} - x 2^x = 2^x (2x + 2 - x) = (x+2) 2^x$.

The derivative of a product is $u v' + v u'$ with no shift. The shift in $E v$ is the price of a finite step: the term $\Delta u \Delta v$ of the third form is the discrete version of $du \, dv$, which calculus neglects.

**Theorem P2.3.31 (summation by parts).** Let $u$ and $v$ be functions on $\mathbb{Z}$ and let $a \le b$ be integers. Then

$$\sum_{a \le k < b} u(k) \, \Delta v(k) = u(b) v(b) - u(a) v(a) - \sum_{a \le k < b} v(k+1) \, \Delta u(k).$$

In the notation of definite sums, $\sum_a^b u \, \Delta v \, \delta x = uv \big|_a^b - \sum_a^b E v \, \Delta u \, \delta x$.

Lean: Mathlib `Finset.sum_range_by_parts` and `Finset.sum_Ico_by_parts` (proved in Mathlib), in the form with partial sums of the second factor.

*Proof.* Sum the first form of the product rule, $u \Delta v = \Delta(uv) - E v \Delta u$, over $a \le k < b$. The fundamental theorem of finite calculus (Section 3.1) gives $\sum_{a \le k < b} \Delta(uv)(k) = u(b)v(b) - u(a)v(a)$. $\square$

The rule pays when the term splits as $u \, \Delta v$ with an indefinite sum $v$ that is known, and when $E v \, \Delta u$ is simpler than $u \, \Delta v$. The usual choice makes $u$ a polynomial or a harmonic number, whose difference is simpler, and $\Delta v$ a power $c^k$ or a falling power, whose indefinite sum is known.

The harmonic numbers answer the question left open in Section 3.1, the sum of $x^{\underline{-1}} = 1/(x+1)$.

**Definition P2.3.32 (harmonic numbers).** For an integer $n \ge 0$ the $n$th *harmonic number* is

$$H_n = \sum_{1 \le k \le n} \frac{1}{k} = 1 + \frac{1}{2} + \cdots + \frac{1}{n}.$$

So $H_0 = 0$ (the empty sum) and $H_{n+1} = H_n + \frac{1}{n+1}$. Chapter 9 studies these numbers in depth; this section uses only the definition.

Lean: Mathlib `harmonic n`, a rational number, with `harmonic_zero` and `harmonic_succ` (proved in Mathlib); TAOCP/Notation (tamnd/taocp-lean main) has `TAOCP.harmonicPow r n` for $H_n^{(r)}$ and the bridge `TAOCP.harmonicPow_one` to `harmonic`.

**Example P2.3.33.** The first values are $H_1 = 1$, $H_2 = \frac{3}{2}$, $H_3 = \frac{11}{6}$, $H_4 = \frac{25}{12}$, $H_5 = \frac{137}{60}$ and $H_6 = \frac{49}{20}$. For $n \ge 2$ the number $H_n$ is never an integer: the largest power of $2$ up to $n$ divides the denominator of exactly one term, so it divides the denominator of the sum. The denominators grow fast.

**Example P2.3.34.** The harmonic numbers grow without bound, but slowly. Group the terms in blocks $\frac{1}{2^j + 1} + \cdots + \frac{1}{2^{j+1}}$. A block has $2^j$ terms, each at least $2^{-j-1}$, so its sum is at least $\frac{1}{2}$. So $H_{2^n} \ge 1 + \frac{n}{2}$. In the same way, the block $\frac{1}{2^j} + \cdots + \frac{1}{2^{j+1} - 1}$ has sum at most $1$, so $H_{2^n - 1} \le n$. So $H_n$ grows like a logarithm. Chapter 9 proves that $H_n - \ln n$ tends to a constant. The next theorem explains the resemblance: among sums, $H_x$ has the role that $\ln x$ has among integrals.

**Theorem P2.3.35 (harmonic numbers as the discrete logarithm).** For each integer $x \ge 0$, $\Delta H_x = \frac{1}{x+1} = x^{\underline{-1}}$. So for integers $0 \le a \le b$,

$$\sum_{a \le k < b} k^{\underline{-1}} = \sum_{a \le k < b} \frac{1}{k+1} = H_b - H_a.$$

With the corollary on sums of falling powers of Section 3.1, this gives, for every integer $m$ and every $n \ge 0$,

$$\sum_{0 \le k < n} k^{\underline{m}} = \begin{cases} \dfrac{n^{\underline{m+1}}}{m+1}, & m \ne -1, \\ H_n, & m = -1. \end{cases}$$

Lean: Mathlib `harmonic_succ` gives the difference (proved in Mathlib); the case $m = -1$ of the sum is `harmonic` itself, by `harmonic_eq_sum_Icc`.

*Proof.* The harmonic numbers are an indefinite sum of $x^{\underline{-1}}$ by their very definition. Indeed $\Delta H_x = H_{x+1} - H_x = \frac{1}{x+1}$ by the definition, and $\frac{1}{x+1} = x^{\underline{-1}}$ by the definition of negative falling powers. The fundamental theorem gives the sum from $a$ to $b$. For $m = -1$ and $a = 0$ it gives $H_n - H_0 = H_n$. $\square$

In calculus, $\int_1^x t^{m} \, dt$ is $\frac{x^{m+1} - 1}{m+1}$ for $m \ne -1$ and $\ln x$ for $m = -1$. The theorem is the discrete twin, and this is the sense in which $H_x$ is the discrete logarithm. Note that $x^{\underline{-1}}$ is $\frac{1}{x+1}$ and not $\frac{1}{x}$; the shift is why the sum of $\frac{1}{k}$ for $1 \le k \le n$ appears as a sum over $0 \le k < n$.

Now the products. The first target is $k x^k$, the model of a polynomial times an exponential, which the method of Section 3.1 could not touch.

**Theorem P2.3.36 (the sum of $k x^k$).** Let $x \ne 1$ be a number and $n \ge 0$ an integer. Then

$$\sum_{0 \le k < n} k x^k = \frac{x - n x^n + (n-1) x^{n+1}}{(1-x)^2}.$$

If $|x| < 1$, then $\sum_{k \ge 0} k x^k = \frac{x}{(1-x)^2}$.

Lean: not yet stated; the geometric sum is Mathlib `geom_sum_eq` (proved in Mathlib).

*Proof.* Differencing the factor $k$ removes it, and what is left is a geometric sum. So use summation by parts with $u(k) = k$ and $\Delta v(k) = x^k$. Section 3.1 gives $v(k) = \frac{x^k}{x - 1}$, and $\Delta u = 1$. So

$$\sum_{0 \le k < n} k x^k = \frac{n x^n}{x-1} - 0 - \sum_{0 \le k < n} \frac{x^{k+1}}{x-1} = \frac{n x^n}{x-1} - \frac{x(x^n - 1)}{(x-1)^2}.$$

Bring the two terms to the denominator $(x-1)^2 = (1-x)^2$. The numerator is $n x^{n+1} - n x^n - x^{n+1} + x = x - n x^n + (n-1) x^{n+1}$. For $|x| < 1$ the terms $n x^n$ and $(n-1)x^{n+1}$ tend to $0$ as $n \to \infty$ (P5 proves that $n x^n \to 0$; it also follows from the ratio $\frac{(n+1)|x|^{n+1}}{n |x|^n} \to |x| < 1$), so the sum tends to $\frac{x}{(1-x)^2}$. $\square$

**Theorem P2.3.37 (the sum of harmonic numbers).** For each integer $n \ge 0$,

$$\sum_{0 \le k < n} H_k = n H_n - n, \qquad \sum_{1 \le k \le n} H_k = (n+1) H_n - n.$$

The second form is equation 1.2.7(8).

Lean: not yet stated.

*Proof.* The term $H_k$ has no obvious indefinite sum, but it is $H_k \cdot 1$, and the difference of $H_k$ is a simple fraction that the factor $k + 1$ will cancel. Use summation by parts with $u(k) = H_k$ and $\Delta v(k) = 1$, so $v(k) = k$ and $\Delta u(k) = \frac{1}{k+1}$. Then $\sum_{0 \le k < n} H_k = n H_n - 0 - \sum_{0 \le k < n} (k+1) \cdot \frac{1}{k+1} = n H_n - n$. For the second form, $H_0 = 0$, so $\sum_{1 \le k \le n} H_k = \sum_{0 \le k < n+1} H_k = (n+1) H_{n+1} - (n+1)$. Now $(n+1) H_{n+1} = (n+1) H_n + 1$, which gives $(n+1) H_n - n$. $\square$

**Theorem P2.3.38 (the sum of $\binom{k}{m} H_k$).** For integers $m \ge 0$ and $n \ge 0$,

$$\sum_{0 \le k < n} \binom{k}{m} H_k = \binom{n}{m+1} \Bigl(H_n - \frac{1}{m+1}\Bigr).$$

Equivalently, $\sum_{0 \le k \le n} \binom{k}{m} H_k = \binom{n+1}{m+1} \bigl(H_{n+1} - \frac{1}{m+1}\bigr)$, which is equation 1.2.7(9).

Lean: not yet stated.

*Proof.* The idea is again to difference $H_k$ and sum the binomial coefficient. Use summation by parts with $u(k) = H_k$ and $\Delta v(k) = \binom{k}{m}$. By the corollary on the difference of a binomial coefficient (Section 3.1), $v(k) = \binom{k}{m+1}$. Then $v(0) = 0$ and

$$\sum_{0 \le k < n} \binom{k}{m} H_k = \binom{n}{m+1} H_n - \sum_{0 \le k < n} \binom{k+1}{m+1} \frac{1}{k+1}.$$

For each integer $k \ge 0$, $\binom{k+1}{m+1} \frac{1}{k+1} = \frac{(k+1) k^{\underline{m}}}{(m+1)! \, (k+1)} = \frac{1}{m+1} \binom{k}{m}$. So the last sum is $\frac{1}{m+1} \sum_{0 \le k < n} \binom{k}{m} = \frac{1}{m+1} \binom{n}{m+1}$, by the corollary on sums over the upper index. This proves the first form. The second form is the first with $n + 1$ in place of $n$. $\square$

For $m = 0$ the theorem gives back $\sum_{0 \le k < n} H_k = n (H_n - 1)$.

**Corollary P2.3.39 (the sum of $k H_k$).** For each integer $n \ge 0$,

$$\sum_{0 \le k < n} k H_k = \frac{n(n-1)}{2} \Bigl(H_n - \frac{1}{2}\Bigr).$$

Lean: not yet stated.

*Proof.* Put $m = 1$ in the theorem: $\binom{k}{1} = k$ and $\binom{n}{2} = \frac{n(n-1)}{2}$. $\square$

### Proof

Summation by parts is the product rule summed with the fundamental theorem, and every result of the section is one application of it with a good choice of $u$ and $\Delta v$. The rule moves a difference from one factor to the other, at the cost of a shift. The choice is right when the new sum $\sum E v \, \Delta u$ is one that Section 3.1 can do directly.

For $k x^k$ the factor $k$ is differenced to $1$, and the new sum is geometric. For $H_k$ times a polynomial, the harmonic number is differenced to $\frac{1}{k+1}$, and this cancels one factor of the indefinite sum of the polynomial. The cancellation $\binom{k+1}{m+1} \frac{1}{k+1} = \frac{1}{m+1}\binom{k}{m}$ is the heart of the proof of equation 1.2.7(9). It works because the indefinite sum of $\binom{k}{m}$ is $\binom{k}{m+1}$, and the shift $E$ turns this into $\binom{k+1}{m+1}$, which contains the factor $k + 1$. That is why the sum is taken for $\binom{k}{m} H_k$ and not for $k^m H_k$: binomial coefficients are the functions for which the method closes.

### Examples

**Example P2.3.40.** Find $\sum_{0 \le k < n} k^2 2^k$. Take $u(k) = k^2$ and $\Delta v(k) = 2^k$, so $v(k) = 2^k$ and $\Delta u(k) = 2k + 1$. Then

$$\sum_{0 \le k < n} k^2 2^k = n^2 2^n - \sum_{0 \le k < n} (2k + 1) 2^{k+1} = n^2 2^n - 4 \sum_{0 \le k < n} k 2^k - 2(2^n - 1).$$

The theorem on $k x^k$ with $x = 2$ gives $\sum_{0 \le k < n} k 2^k = 2 - n 2^n + (n-1)2^{n+1} = (n - 2) 2^n + 2$. So the sum is $n^2 2^n - 4(n-2) 2^n - 8 - 2^{n+1} + 2 = (n^2 - 4n + 6) 2^n - 6$. Check $n = 4$: $0 + 2 + 16 + 72 = 90$, and $(16 - 16 + 6) \cdot 16 - 6 = 90$.

**Example P2.3.41.** A negative base is an edge case: the answer depends on the parity of $n$. Find $\sum_{0 \le k < n} (-1)^k k$. Take $u(k) = k$ and $\Delta v(k) = (-1)^k$. Since $\Delta (-1)^k = -2 (-1)^k$, the function $v(k) = -\frac{1}{2}(-1)^k$ works. Then

$$\sum_{0 \le k < n} (-1)^k k = -\frac{n (-1)^n}{2} + \frac{1}{2} \sum_{0 \le k < n} (-1)^{k+1} = \frac{(-1)^{n+1} n}{2} - \frac{1 - (-1)^n}{4},$$

since $\sum_{0 \le k < n} (-1)^k = \frac{1 - (-1)^n}{2}$. For $n = 5$: $0 - 1 + 2 - 3 + 4 = 2$, and $\frac{5}{2} - \frac{2}{4} = 2$. For even $n$ the value is $-\frac{n}{2}$.

**Example P2.3.42.** Find $\sum_{0 \le k < n} k H_k$ without the general theorem. Take $u(k) = H_k$ and $\Delta v(k) = k = k^{\underline{1}}$, so $v(k) = \frac{k^{\underline{2}}}{2}$. Then

$$\sum_{0 \le k < n} k H_k = \frac{n^{\underline{2}}}{2} H_n - \sum_{0 \le k < n} \frac{(k+1)^{\underline{2}}}{2} \cdot \frac{1}{k+1} = \frac{n^{\underline{2}}}{2} H_n - \frac{1}{2} \sum_{0 \le k < n} k = \frac{n^{\underline{2}}}{2} \Bigl(H_n - \frac{1}{2}\Bigr),$$

because $(k+1)^{\underline{2}} = (k+1) k$. For $n = 3$: $0 + 1 \cdot 1 + 2 \cdot \frac{3}{2} = 4$, and $3 \cdot (\frac{11}{6} - \frac{1}{2}) = 3 \cdot \frac{4}{3} = 4$.

**Example P2.3.43.** The choice of parts matters, and a bad choice makes the sum worse. In $\sum k 2^k$, take $u(k) = 2^k$ and $\Delta v(k) = k$. Then $v(k) = \frac{k^{\underline{2}}}{2}$, $\Delta u(k) = 2^k$, and the new sum is $\sum \frac{(k+1)k}{2} 2^k$, which has a polynomial of higher degree. The rule of thumb is to difference the factor that becomes simpler.

**Example P2.3.44.** A numerical check of Theorem P2.3.38 in its second form, equation 1.2.7(9), with $m = 2$ and $n = 4$: $\sum_{0 \le k \le 4} \binom{k}{2} H_k = H_2 + 3 H_3 + 6 H_4 = \frac{3}{2} + \frac{11}{2} + \frac{25}{2} = \frac{39}{2}$. The formula gives $\binom{5}{3} (H_5 - \frac{1}{3}) = 10 \bigl(\frac{137}{60} - \frac{20}{60}\bigr) = 10 \cdot \frac{117}{60} = \frac{39}{2}$.

### Exercises

Exercises 1 and 2 drill the product rule and its quotient version. Exercises 3, 4 and 5 are sums of an exponential or alternating term times a polynomial, solved as in Examples P2.3.40 and P2.3.41; Exercise 4 adds a limit. Exercises 6 to 9 involve harmonic numbers; Exercise 7 is the hardest, since the difference of $H_k^2$ brings back the sum of $H_k$ and the sum of $\frac{1}{k}$. Exercise 10 sums $k\binom{k}{m}$, which needs the choice of parts but no harmonic number. Exercise 11 uses the rule in a different way, as a bound, which is how Abel used it in analysis.

1. [10] Use the rule for the difference of a product to find $\Delta(x^2 2^x)$.
2. [M15] Prove the rule for the difference of a quotient: $\Delta \frac{u}{v} = \frac{v \, \Delta u - u \, \Delta v}{v \, E v}$, where $v(x) v(x+1) \ne 0$.
3. [M18] Find a closed form for $\sum_{0 \le k < n} k \, 3^k$.
4. [M20] Find a closed form for $\sum_{0 \le k < n} k / 2^k$ and its limit as $n \to \infty$.
5. [M20] Find a closed form for $\sum_{0 \le k < n} (-1)^k k^2$.
6. [M22] Let $H_n^{(2)} = \sum_{1 \le k \le n} 1/k^2$. Show that $\sum_{0 \le k < n} \frac{H_k}{k+1} = \frac{1}{2}\bigl(H_n^2 - H_n^{(2)}\bigr)$.
7. [M25] Show that $\sum_{1 \le k \le n} H_k^2 = (n+1) H_n^2 - (2n+1) H_n + 2n$.
8. [M20] Find a closed form for $\sum_{0 \le k < n} k(k-1) H_k$.
9. [M22] With $H_n^{(2)}$ as in Exercise 6, show that $\sum_{1 \le k \le n} \frac{H_k}{k(k+1)} = H_n^{(2)} - \frac{H_n}{n+1}$. Given that $H_n^{(2)} \to \pi^2/6$ and $H_n/(n+1) \to 0$, find $\sum_{k \ge 1} \frac{H_k}{k(k+1)}$.
10. [M20] Let $m \ge 0$. Use summation by parts to show that $\sum_{0 \le k < n} k \binom{k}{m} = n \binom{n}{m+1} - \binom{n+1}{m+2}$.
11. [M22] (Abel's inequality.) Let $a_0 \ge a_1 \ge \cdots \ge a_{n-1} \ge 0$ and let $b_0, \dots, b_{n-1}$ be real numbers whose partial sums $B_k = \sum_{0 \le j < k} b_j$ satisfy $|B_k| \le M$ for $1 \le k \le n$. Show that $\bigl|\sum_{0 \le k < n} a_k b_k\bigr| \le M a_0$.

### Lean

Mathlib proves the product rule in its third form and proves summation by parts. Its version differences the first factor and uses the partial sums of the second, which is the theorem of this section with $v(k) = \sum_{0 \le j < k} g(j)$. Mathlib also defines the harmonic numbers as rational numbers, with their recurrence, their sum formula and the bounds by the logarithm that Example P2.3.34 proves by grouping. All of this is proved. The project library tamnd/taocp-lean adds the harmonic number of order $r$, with a bridge to the Mathlib definition at order $1$.

The sums of this section, those of $k x^k$, of $H_k$ and of $\binom{k}{m} H_k$, which include equations 1.2.7(8) and 1.2.7(9), have no Lean statement yet.

### Notes and history

Summation by parts is due to Abel, who used it in 1826 to prove the continuity of a power series on the boundary of its disk of convergence; Exercise 11 is his inequality. The harmonic numbers take their name from the harmonic series of music, where strings of lengths $1, \frac{1}{2}, \frac{1}{3}, \dots$ give the overtones. Oresme proved in the fourteenth century that the series diverges, with the grouping of Example P2.3.34.

The analogy between $H_x$ and $\ln x$ is the theme of GKP94, Section 2.6. TAOCP 1.2.7 derives equation (9), and an exercise there gives the general rule of summation by parts. Chapter 9 of this volume returns to harmonic numbers: their growth, their sums with binomial weights and the numbers $H_n^{(r)}$ of higher order.
