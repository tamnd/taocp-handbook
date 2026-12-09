---
title: Bernoulli polynomials and the periodic Bernoulli functions
follows: "1.2.11.2"
sources: [Knu97, GKP94, dBr81, GrKn90]
reads_with: [GKP94:9.5, dBr81:3.6, GrKn90:2.2]
requires: [P2, P3, P5.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Bernoulli polynomials and the periodic Bernoulli functions

### Statement

Integration by parts, applied again and again as in Section 3.2, needs functions of which each is, up to a factor, the derivative of the next. The Bernoulli polynomials are such a family. The series in $t$ are formal power series of P3; by Theorem P5.3.16 they converge for $|t| < 2\pi$.

**Definition P5.3.1 (Bernoulli polynomial).** The *Bernoulli polynomials* $B_m(x)$, $m \ge 0$, are the polynomials that satisfy
$$\frac{t\,e^{xt}}{e^t - 1} = \sum_{m \ge 0} B_m(x)\,\frac{t^m}{m!}.$$
The *Bernoulli numbers* are $B_m = B_m(0)$, so that $\dfrac{t}{e^t - 1} = \sum_{m \ge 0} B_m t^m/m!$.

Lean: the project proves `TAOCP.S1_2_11.eq4_bernoulli`, the series of $B_m/m!$ times $e^z - 1$ is $z$, for the numbers $B_m$ of Mathlib (`bernoulli`, with $B_1 = -\frac12$). Mathlib defines the polynomial as `Polynomial.bernoulli`.

**Example P5.3.2.** From $t/(e^t - 1) = 1 - \frac t2 + \frac{t^2}{12} - \frac{t^4}{720} + \cdots$: $B_0 = 1$, $B_1 = -\frac12$, $B_2 = \frac16$, $B_3 = 0$, $B_4 = -\frac1{30}$, $B_6 = \frac1{42}$, $B_8 = -\frac1{30}$, $B_{10} = \frac{5}{66}$, $B_{12} = -\frac{691}{2730}$. The odd numbers $B_3, B_5, \dots$ are all $0$ (Theorem P5.3.4 below).

**Example P5.3.3.** The first are $B_0(x) = 1$, $B_1(x) = x - \frac12$, $B_2(x) = x^2 - x + \frac16$, $B_3(x) = x^3 - \frac32 x^2 + \frac12 x$ and $B_4(x) = x^4 - 2x^3 + x^2 - \frac1{30}$. Also $B_5(x) = x^5 - \frac52 x^4 + \frac53 x^3 - \frac16 x$.

Of the six rules below, item 2 lets integration by parts go on, and item 5 makes the boundary terms of Section 3.2 collapse.

**Theorem P5.3.4 (rules of the Bernoulli polynomials).** For $m \ge 0$:

1. $B_m(x) = \sum_{k=0}^{m} \binom{m}{k} B_k\,x^{m-k}$.
2. $B_m'(x) = m\,B_{m-1}(x)$ for $m \ge 1$.
3. $B_m(x+1) - B_m(x) = m\,x^{m-1}$ for $m \ge 1$.
4. $B_m(1-x) = (-1)^m B_m(x)$.
5. $B_m(1) = B_m(0) = B_m$ for $m \ge 2$, and $B_m = 0$ for odd $m \ge 3$.
6. $\int_0^1 B_m(x)\,dx = 0$ for $m \ge 1$.

Lean: item 2 is `TAOCP.S1_2_11.eq9_bernoulli`, and item 5 for $m \ge 2$ is `TAOCP.S1_2_11.bernoulli_poly_zero_one`.

**Example P5.3.5.** Item 3 with $m = 3$ and $x = 4$ predicts $3 \cdot 16 = 48$, and indeed $B_3(5) - B_3(4) = (125 - 37.5 + 2.5) - (64 - 24 + 2) = 90 - 42 = 48$.

**Example P5.3.6.** Item 4 with $m = 2$ and $x = \frac14$ says that $B_2(\frac34) = B_2(\frac14)$, and indeed $B_2(\frac34) = \frac9{16} - \frac34 + \frac16 = -\frac{1}{48}$ and $B_2(\frac14) = \frac1{16} - \frac14 + \frac16 = -\frac1{48}$.

Item 3 is a difference equation, so adding it over consecutive $x$ telescopes.

**Theorem P5.3.7 (sums of powers).** For integers $n \ge 0$ and $m \ge 1$, $\sum_{k=0}^{n-1} k^{m-1} = \dfrac{B_m(n) - B_m}{m}$, where $0^0 = 1$.

**Example P5.3.8.** For $m = 3$: $\sum_{k=0}^{n-1} k^2 = (B_3(n) - B_3)/3 = (n^3 - \frac32 n^2 + \frac12 n)/3 = \frac{n(n-1)(2n-1)}{6}$. For $n = 10$ this is $285$.

**Example P5.3.9.** For $m = 5$ and $n = 10$: $B_5 = 0$ and $B_5(10) = 100000 - 25000 + \frac{5000}{3} - \frac{10}{6} = 76665$, so $\sum_{k=0}^{9} k^4 = 76665/5 = 15333$.

Section 3.2 integrates over many unit intervals in a row, so the values of $B_m$ on $[0,1)$ are repeated with period $1$.

**Definition P5.3.10 (periodic Bernoulli function).** For $m \ge 1$ the function $\bar B_m(x) = B_m(x - \lfloor x \rfloor)$ is the *periodic Bernoulli function*. It has period $1$ and agrees with $B_m(x)$ on $[0, 1)$.

**Example P5.3.11.** $\bar B_1(x) = \{x\} - \frac12$ is the sawtooth with the jump $1$ at each integer: $\bar B_1(0.3) = -0.2$ and $\bar B_1(2.8) = 0.3$. It is not continuous.

**Example P5.3.12.** $\bar B_2(x) = \{x\}^2 - \{x\} + \frac16$ is continuous since $B_2(1) = B_2(0)$, with the values $\frac16$ at the integers and $-\frac1{12}$ at the half integers, for example $\bar B_2(2.5) = 0.25 - 0.5 + 0.1667 = -\frac{1}{12}$.

A periodic function has a Fourier series, and the derivative rule makes the one of $\bar B_m$ simple.

**Theorem P5.3.13 (Fourier series).** For $m \ge 2$ and all real $x$,
$$\bar B_m(x) = -\frac{m!}{(2\pi i)^m} \sum_{k \ne 0} \frac{e^{2\pi i k x}}{k^m}.$$
Hence, for $r \ge 1$,
$$\bar B_{2r}(x) = (-1)^{r+1}\,\frac{2\,(2r)!}{(2\pi)^{2r}} \sum_{k \ge 1} \frac{\cos 2\pi k x}{k^{2r}}, \qquad B_{2r} = (-1)^{r+1}\,\frac{2\,(2r)!}{(2\pi)^{2r}}\,\zeta(2r).$$

The condition $m \ge 2$ is needed: at the jump of $\bar B_1$ the symmetric sum of the series is $0$, the mean of the one-sided limits $\pm\frac12$, not $\bar B_1(0) = -\frac12$.

**Example P5.3.14.** For $r = 1$ and $x = 0.3$: $\bar B_2(0.3) = 0.09 - 0.3 + \frac16 = -0.04333$, and $\frac{1}{\pi^2} \sum_{k \ge 1} \cos(0.6\pi k)/k^2 = -0.04333$ after $10^5$ terms, with an error below $10^{-11}$.

**Example P5.3.15.** For $r = 2$ the formula for $B_4$ gives $-\frac{1}{30} = -\frac{2 \cdot 24}{(2\pi)^4}\zeta(4)$, so $\zeta(4) = \frac{(2\pi)^4}{30 \cdot 48} = \frac{\pi^4}{90}$. For $r = 3$, $\frac1{42} = \frac{2 \cdot 720}{(2\pi)^6}\zeta(6)$ gives $\zeta(6) = \frac{\pi^6}{945}$.

Every remainder in Section 3.2 is an integral against some $\bar B_m$, so its size, and the sign of $\bar B_{2r} - B_{2r}$, decide how good the formula is.

**Theorem P5.3.16 (bounds).** For $r \ge 1$ and all real $x$:

1. $\dfrac{2\,(2r)!}{(2\pi)^{2r}} \le |B_{2r}| \le \dfrac{4\,(2r)!}{(2\pi)^{2r}}$, and $|B_{2r}|\,(2\pi)^{2r}/(2\,(2r)!) \to 1$.
2. $|\bar B_{2r}(x)| \le |B_{2r}|$.
3. $(-1)^r\,(\bar B_{2r}(x) - B_{2r}) \ge 0$, and $0 \le (-1)^r\,(\bar B_{2r}(x) - B_{2r}) \le (2 - 2^{1-2r})\,|B_{2r}|$.
4. For $m \ge 2$, $|\bar B_m(x)| \le 2\,m!\,\zeta(m)/(2\pi)^m$.

**Example P5.3.17.** For $r = 5$, $|B_{10}| = 0.0757576$ is above the lower bound $2 \cdot 10!/(2\pi)^{10} = 0.0756823$ and far below the upper bound $0.1514$. The ratio to the lower bound is $1.00099$, and for $r = 10$ it is $1.00000095$.

**Example P5.3.18.** For $r = 2$ the polynomial $B_4(x) - B_4 = x^2(1-x)^2$ is at least $0$ on $[0, 1]$, as item 3 requires with $(-1)^2 = 1$. Its largest value is $\frac1{16}$ at $x = \frac12$, and $(2 - 2^{-3})|B_4| = \frac1{16}$, so the upper bound of item 3 is attained.

### Proof

Items 1 to 4 each come from one operation on the defining series and a comparison of coefficients, and items 5 and 6 follow from them.

*Proof of Theorem P5.3.4.* Item 1: the series $t e^{xt}/(e^t-1)$ is the product of $t/(e^t-1) = \sum B_k t^k/k!$ and $e^{xt} = \sum x^j t^j/j!$. The coefficient of $t^m/m!$ in the product is $\sum_{k+j=m} \binom{m}{k} B_k x^j$. So $B_m(x)$ is a polynomial of degree $m$ with leading coefficient $1$.

Item 2: differentiate the defining series in $x$. The left side gives $t$ times the series, so $\sum B_m'(x) t^m/m! = \sum B_{m-1}(x) t^m/(m-1)!$. The coefficients of $t^m$ give $B_m'(x) = m B_{m-1}(x)$.

Item 3: replace $x$ by $x+1$ and subtract. The left side is $t e^{xt}(e^t - 1)/(e^t - 1) = t e^{xt} = \sum_{j \ge 0} x^j t^{j+1}/j!$. The coefficient of $t^m/m!$ is $m x^{m-1}$.

Item 4: replace $x$ by $1-x$ and $t$ by $-t$ in the defining series. The left side becomes $\dfrac{-t\,e^{-(1-x)t}}{e^{-t} - 1}$. Multiply the numerator and the denominator by $e^{t}$ to get $\dfrac{-t\,e^{xt}}{1 - e^{t}} = \dfrac{t\,e^{xt}}{e^t - 1}$. So $\sum B_m(1-x)(-t)^m/m! = \sum B_m(x) t^m/m!$, and the coefficients of $t^m$ give item 4.

Item 5: item 3 with $x = 0$ and $m \ge 2$ gives $B_m(1) - B_m(0) = m \cdot 0^{m-1} = 0$. Item 4 with $x = 0$ gives $B_m(1) = (-1)^m B_m(0)$. For odd $m \ge 3$ the two results give $B_m = -B_m$, so $B_m = 0$.

Item 6: by item 2 and item 5, $\int_0^1 B_m(x)\,dx = (B_{m+1}(1) - B_{m+1}(0))/(m+1) = 0$ for $m \ge 1$, since $m + 1 \ge 2$. $\square$

*Proof of Theorem P5.3.7.* Item 3 of Theorem P5.3.4 with $x = 0, 1, \dots, n-1$ gives $B_m(k+1) - B_m(k) = m k^{m-1}$ for $k = 0, \dots, n-1$. Add these equations. The left sides cancel in pairs and leave $B_m(n) - B_m(0)$. $\square$

Each integration by parts lowers $m$ by one and brings a factor $m/(2\pi i k)$, so the coefficients follow by induction on $m$, and their decay gives convergence.

*Proof of Theorem P5.3.13.* Let $c_k^{(m)} = \int_0^1 B_m(x) e^{-2\pi i k x}\,dx$ be the Fourier coefficient of $\bar B_m$. For $m = 1$ and $k \ne 0$ integration by parts gives $\int_0^1 x e^{-2\pi i k x}\,dx = -1/(2\pi i k)$, because $\int_0^1 e^{-2\pi i k x}\,dx = 0$, so $c_k^{(1)} = -1/(2\pi i k)$. For $m \ge 2$ and $k \ne 0$ integrate by parts with $B_m' = m B_{m-1}$:
$$c_k^{(m)} = \left[\frac{B_m(x) e^{-2\pi i k x}}{-2\pi i k}\right]_0^1 + \frac{m}{2\pi i k}\,c_k^{(m-1)} = \frac{m}{2\pi i k}\,c_k^{(m-1)}.$$
The bracket is $0$ since $B_m(1) = B_m(0)$ (Theorem P5.3.4 item 5) and $e^{-2\pi i k} = 1$. By induction $c_k^{(m)} = -m!/(2\pi i k)^m$. For $k = 0$ the coefficient is $0$ by item 6 of Theorem P5.3.4.

For $m \ge 2$ the function $\bar B_m$ is continuous (Theorem P5.3.4 item 5) and has period $1$, and $\sum_k |c_k^{(m)}| < \infty$ since $\sum 1/k^m < \infty$. A continuous periodic function whose Fourier coefficients are absolutely summable is the uniform limit of its Fourier series. This gives the first formula. For the second, pair the terms $k$ and $-k$: $e^{2\pi i k x} + e^{-2\pi i k x} = 2\cos 2\pi k x$, and $(2\pi i)^{2r} = (-1)^r (2\pi)^{2r}$. Put $x = 0$ for $B_{2r}$. $\square$

Items 1, 2 and 4 bound the series of Theorem P5.3.13 term by term. Item 3 needs the minimum of the cosine sum $S$, and an induction on the odd power of $k$ in a sine series puts it at $x = \frac12$.

*Proof of Theorem P5.3.16.* Write $c_r = 2\,(2r)!/(2\pi)^{2r}$ and $S(x) = \sum_{k \ge 1} \cos(2\pi k x)/k^{2r}$.

Item 1: $|B_{2r}| = c_r\,\zeta(2r)$ by Theorem P5.3.13, and $1 \le \zeta(2r) \le \zeta(2) = \pi^2/6 < 2$, with $\zeta(2r) \to 1$.

Item 2: $|\bar B_{2r}(x)| \le c_r \sum_k |\cos 2\pi k x|/k^{2r} \le c_r \zeta(2r) = |B_{2r}|$.

Item 3, reduction. By Theorem P5.3.13, $(-1)^r(\bar B_{2r}(x) - B_{2r}) = c_r\,(\zeta(2r) - S(x)) \ge 0$, and the upper bound follows from $S(x) \ge S(\frac12) = -(1 - 2^{1-2r})\zeta(2r)$. Since $S(1-x) = S(x)$, it remains to show that $S$ decreases on $[0, \frac12]$.

For $r = 1$, $S = \pi^2 \bar B_2$ is a parabola on $[0,1]$ with its minimum at $\frac12$. For $r \ge 2$ let $g_s(\theta) = \sum_{k \ge 1} \sin(k\theta)/k^s$ for odd $s \ge 3$. Then $S'(x) = -2\pi\,g_{2r-1}(2\pi x)$, and $S$ decreases on $[0, \frac12]$ if $g_{2r-1} \ge 0$ on $[0, \pi]$. For $s = 3$, Theorem P5.3.13 with $m = 3$ gives $g_3(2\pi x) = \frac{2\pi^3}{3} B_3(x) = \frac{2\pi^3}{3}\,x(x - \tfrac12)(x - 1) \ge 0$ on $[0, \frac12]$. For the step from $s$ to $s+2$, termwise differentiation gives $g_{s+2}'' = -g_s$, so if $g_s \ge 0$ on $[0, \pi]$ then $g_{s+2}$ is concave there with $g_{s+2}(0) = g_{s+2}(\pi) = 0$, hence $g_{s+2} \ge 0$.

Item 4: the same estimate as item 2, applied to the first formula of Theorem P5.3.13. $\square$

### Examples

**Example P5.3.19 (the recurrence for the Bernoulli numbers).** Item 1 of Theorem P5.3.4 with $x = 1$ and item 5 give $B_m = \sum_{k=0}^{m} \binom{m}{k} B_k$ for $m \ge 2$, hence $\sum_{k=0}^{m-1} \binom{m}{k} B_k = 0$. For $m = 11$ the terms with $k = 0, 1, 2, 4, 6, 8$ are $1$, $-\frac{11}{2}$, $\frac{55}{6}$, $-11$, $11$, $-\frac{11}{2}$, and the terms with odd $k \ge 3$ are $0$. The sum of these terms is $-\frac56$, so the equation $-\frac56 + 11 B_{10} = 0$ gives $B_{10} = \frac{5}{66}$.

**Example P5.3.20 (a sum by Theorem P5.3.7).** For $m = 4$ and $n = 21$, $\sum_{k=1}^{20} k^3 = (B_4(21) - B_4)/4 = (21^4 - 2 \cdot 21^3 + 21^2)/4 = \frac{21^2 \cdot 20^2}{4} = 44100$, which is $210^2$.

### Exercises

Exercises 1, 3, 5 and 8 compute with the rules and formulas of the section, 2 and 4 prove facts about $x = \frac12$, and 6 and 7 test the proofs of Theorems P5.3.13 and P5.3.16.

1. [M20] Find $B_6(x)$ from item 1 of Theorem P5.3.4 and check that $B_6(\frac12) = -\frac{31}{1344}$.
2. [M22] Prove that $B_m(\frac12) = -(1 - 2^{1-m}) B_m$ for $m \ge 0$, by comparing the series of $B_m(x)$ and $B_m(x + \frac12)$ with the series of $B_m(2x)$. Check $m = 4$.
3. [M21] Find the sum $\sum_{k=1}^{n} k^4$ as a polynomial in $n$ by Theorem P5.3.7, and check it for $n = 10$.
4. [M24] Show that $B_{2r+1}(0) = B_{2r+1}(\frac12) = B_{2r+1}(1) = 0$ for $r \ge 1$.
5. [M23] Find $\zeta(8)$ from $B_8$ and check it numerically.
6. [M24] Use Theorem P5.3.13 to show that $B_{2r+2}/B_{2r} \sim -(2r+1)(2r+2)/(4\pi^2)$ as $r \to \infty$, and compare the two sides for $r = 5$.
7. [M25] Factor $B_6(x) - B_6$ and prove that $(-1)^3(B_6(x) - B_6) > 0$ for $0 < x < 1$, as item 3 of Theorem P5.3.16 says.
8. [M27] Use the recurrence of the example in this section to find $B_{12}$ from $B_0, \dots, B_{10}$.

### Lean

The Lean file uses the Bernoulli numbers of Mathlib, with $B_1 = -\frac12$ as here. It proves the generating-function identity, the derivative rule and $B_m(1) = B_m(0)$ for $m \ge 2$; the Fourier series and the bounds have no Lean statement.

### Notes and history

The numbers $B_m$ come from the work of Jacob Bernoulli on sums of powers, printed in his Ars Conjectandi in 1713, after his death. Euler linked them to $\zeta(2r)$ after 1735.
