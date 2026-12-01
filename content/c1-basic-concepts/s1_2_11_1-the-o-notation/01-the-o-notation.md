---
title: The O-notation
follows: "1.2.11.1"
nodes: [TAEGH4HAH4, TAHEVEXMDH, TA543H17GK, TA5DHAEJHJ, TAM5S69K8G, TAPPCTBPSY, TASP3P3WPA, TAZEJMRFX0, TAQD01BT8E, TAEMBJPWG8, TAXVEXFG67, TAXX69HR0S, TAJ9YJDR17, TA92HN8ZFR, TA9RPN3V4M, TAC9CS23R1, TAY1623TM5, TAGS7CH2PT, TAC0KQZM1W, TAMV62YZHH, TAKKBTFWYX, TAP9PXM23T, TAE0Z4VBP3]
sources: []
reads_with: []
requires: [P1, P2, C1.1.2.5, C1.1.2.6, C1.1.2.7, C1.1.2.9]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The O-notation

### Overview

Section 1.2.11.1 of TAOCP introduces the symbol $O(f(n))$. It stands for an unnamed quantity whose size is at most a fixed multiple of $|f(n)|$ once $n$ is large. With it, an approximation carries its own error bound: the formula $H_n = \ln n + \gamma + O(1/n)$ replaces the sign $\approx$ by the sign $=$ and says how good the approximation is. The section fixes the meaning of the symbol and states the rules for sums, products and nested uses. It uses $O$ for functions of a complex variable $z$ near $0$ and lists the main power series with their error terms. It shows that an asymptotic formula can be right even when the series behind it diverges (the factorial powers $n^{\overline{r}}$ and $n^{\underline{r}}$ for real $r$, expanded in powers of $n$). A worked case, the quantity $n(\sqrt[n]{n} - 1)$, ties the rules together. The section ends with the symbols $\Omega$ and $\Theta$.

### The ideas

**$O$ names a set of functions.** The symbol $O(f(n))$ is the set of all functions $g$ with $|g(n)| \le M|f(n)|$ for some constant $M$ and all $n \ge n_0$. An equation $A = B$ says $A \subseteq B$. This is why the equation is a one-way equation: $\frac12 n^2 + n = O(n^2)$ is true and $O(n^2) = \frac12 n^2 + n$ is false.

**The constants are hidden, and they are fixed.** The constants $M$ and $n_0$ may differ at each use of the symbol. They may not depend on $n$. This is the source of most errors. A sum of $n$ terms that are each $O(n)$ is not $O(n^2)$ by this argument, since the constants of the $n$ terms need not stay bounded (exercise 1.2.11.1-6).

**The rules are the rules of set algebra.** Eqs. (5) to (10) say that a function lies in its own set, that constants, sums, products and nested sets stay in the set. Each proof takes one line.

**A convergent power series gives its error term free.** If $\sum a_k z^k$ converges at one point $z_0 \ne 0$, then the tail after $z^m$ is $O(z^{m+1})$ near $0$ (eqs. (11) to (15)).

**An asymptotic series need not converge.** For real $r$ the factorial powers $n^{\overline{r}}$ and $n^{\underline{r}}$ have expansions in powers of $n$, with Stirling numbers of a real argument as coefficients. Each truncation is correct with an error of the next order, yet the full series can diverge, for example for $r = 1/2$. The notation $O$ speaks of one truncation at a time, so it fits.

**$\Omega$ and $\Theta$ close the gap.** People read $g = O(f)$ as "$g$ has the order of $f$", but $g$ may be much smaller. $\Omega(f)$ is the lower bound, and $\Theta(f)$ gives both bounds.

C1 follows the order of the section. It proves each of the 21 equations and the two definitions. It adds the small facts that the proofs need: a polynomial is $O$ of its top power, the Stirling numbers have polynomial extensions, and the ratio of two gamma values has an expansion in powers of $1/x$. Each result has a number check.

### Definitions, results and proofs

**Definition C1.1.2.11.1.1 (the symbol $O(f(n))$, TAOCP Section 1.2.11.1).** Let $f$ be a real or complex function on the positive integers. A function $g$ belongs to the set $O(f(n))$ when two positive numbers $M$ and $n_0$ exist such that

$$|g(n)| \le M\,|f(n)| \qquad \text{whenever } n \ge n_0.$$

A formula that contains $O$ symbols and ordinary functions stands for a set of functions, formed by the operations of the formula (see the next definition). An equation $A = B$ between two such formulas means that each function of the set $A$ is also in the set $B$. If $A$ is one ordinary function $a(n)$, then $a(n) = B$ means $a \in B$.

Node: TAEGH4HAH4 · Lean: `TAOCP.BigOWith`

*Explanation.* The definition has three parts. The constant $n_0$ says that the bound is about large $n$ only, so the first few values of $g$ do not matter. The constant $M$ says that the ratio $|g|/|f|$ stays below a number. The formula $\ln n + \gamma + O(1/n)$ is the set of all functions $\ln n + \gamma + u(n)$ with $u \in O(1/n)$. The sign $=$ is read as $\subseteq$, since the symbol hides a different function at each use. Both sides of $O(n) = O(n^2)$ are sets, and the left set is inside the right set. The sets are not equal, so the reverse equation is false. The convention keeps the familiar chain $a = b + O(f) = c + O(g)$ from left to right, and each step is true by itself.

In Lean the definition is `TAOCP.BigOWith M n₀ f g`, which says $|f(n)| \le M|g(n)|$ for $n \ge n_0$, with the constants written out. The bridge `TAOCP.BigOWith.isBigO` gives the statement `f =O[atTop] g` of Mathlib.

*Example.* Let $g(n) = 3n + 5$ and $f(n) = n$. For $n \ge 5$ it holds that $5 \le n$, so $|g(n)| = 3n + 5 \le 4n$. Hence $g \in O(n)$ with $M = 4$ and $n_0 = 5$. The constants are not unique: $M = 8$ and $n_0 = 1$ also work, since $3n + 5 \le 8n$ for $n \ge 1$. Each $M > 3$ works with a large enough $n_0$, but $M = 3$ fails for every $n_0$, since $3n + 5 > 3n$. So the good constants are the numbers above the limit $3$ of $|g(n)/f(n)|$, and the limit itself is not one of them. For $n_0 = 1$ the smallest $M$ is $8$, the value at $n = 1$. A function that is not in $O(n)$ is $n \ln n$: for each $M$ the bound $n \ln n \le M n$ fails when $\ln n > M$.

*Proof that the definition is consistent.* A formula is built from sets by sums, products and similar operations, so each formula is a set. The sign $=$ between two formulas is then the relation $\subseteq$, which is reflexive and transitive. So a chain $A = B = C$ gives $A \subseteq C$, which is the statement that one expects from a chain. If $A$ has no $O$ symbol, then $A$ is a set with one element, and $A = B$ is the membership of this element. $\square$

**Definition C1.1.2.11.1.1 (operations on sets of functions, TAOCP Section 1.2.11.1).** Let $S$ and $T$ be sets of functions of $n$, and let $c$ be a constant and $a(n)$ a function. A single function $a$ stands for the set $\{a\}$, and $S - T$, $\ln S$, $e^S$ and every other operation are formed in the same way. Then

$$S + T = \{g + h : g \in S,\ h \in T\}, \qquad S \cdot T = \{g\,h : g \in S,\ h \in T\},$$

$$c + S = \{c + g : g \in S\}, \qquad a \cdot S = \{a\,g : g \in S\}.$$

Node: none

*Explanation.* This is the dictionary that turns a formula with $O$ into a set. The formula $a(n) + O(f(n))$ means $\{a\} + O(f)$, the set of all $a + u$ with $u \in O(f)$. The formula $O(f)\,O(g)$ is the set of all products $u\,v$ with $u \in O(f)$ and $v \in O(g)$.

*Example.* Let $S = O(n)$ and $T = O(n^2)$. The function $2n$ is in $S$ and $n^2 - 7$ is in $T$. So the function $n^2 + 2n - 7$ is in $S + T$, and $(2n)(n^2 - 7) = 2n^3 - 14n$ is in $S \cdot T$.

**Theorem C1.1.2.11.1.2 (the harmonic numbers, TAOCP eq. 1.2.11.1(1)).** Let $\gamma = \lim_{n \to \infty} (H_n - \ln n)$ be the constant of Euler. Then for all $n \ge 1$

$$0 < H_n - \ln n - \gamma < \frac{1}{n}, \qquad\text{so}\qquad H_n = \ln n + \gamma + O\!\left(\frac{1}{n}\right).$$

Node: TAHEVEXMDH · Lean: `TAOCP.S1_2_11.eq1` (partial)

*Explanation.* The sum $H_n = 1 + 1/2 + \cdots + 1/n$ grows like $\ln n$, and the difference tends to a constant. The statement says how fast the difference approaches its limit: the error is positive and it is less than $1/n$. The true size of the error is close to $1/(2n)$, but the bound with $1/n$ is easy to prove and it is enough for the form $O(1/n)$ with $M = 1$ and $n_0 = 1$.

*Example.* The next table has $H_n$ from Section 1.2.7 and the error $e_n = H_n - \ln n - \gamma$ with $\gamma = 0.5772156649$.

| $n$ | $H_n$ | $\ln n + \gamma$ | $e_n$ | $n\,e_n$ |
|---|---|---|---|---|
| 1 | 1 | 0.5772157 | 0.4227843 | 0.4228 |
| 5 | 2.2833333 | 2.1866536 | 0.0966798 | 0.4834 |
| 10 | 2.9289683 | 2.8798008 | 0.0491675 | 0.4917 |
| 1000 | 7.4854709 | 7.4849709 | 0.0004999 | 0.4999 |

The product $n\,e_n$ stays below $1$, as the theorem says, and it tends to $1/2$.

*Proof.* Let $d_n = H_n - \ln n$. Then $d_n - d_{n+1} = \ln(1 + 1/n) - 1/(n+1)$. Two facts about the logarithm are used. First, $\ln(1 + x) \le x$ for $x > -1$, so $\ln(1 + 1/n) \le 1/n$. Second, $\ln(1 + 1/n) = \int_n^{n+1} dt/t > 1/(n+1)$, since the integrand is larger than $1/(n+1)$ on the interval. So

$$0 < d_n - d_{n+1} \le \frac{1}{n} - \frac{1}{n+1} = \frac{1}{n(n+1)}.$$

The sequence $d_n$ decreases, and it is bounded below, since the sum of the differences from $n$ to $N - 1$ is at most $\sum_{k=n}^{N-1} 1/(k(k+1)) = 1/n - 1/N < 1/n$. So $d_n$ has a limit $\gamma$, and $d_n - \gamma = \sum_{k \ge n} (d_k - d_{k+1})$. This sum has positive terms, so it is positive, and it is at most $\sum_{k \ge n} 1/(k(k+1)) = 1/n$. The inequality is strict because the first inequality $\ln(1+x) \le x$ is strict for $x \ne 0$. $\square$

**Theorem C1.1.2.11.1.3 (a polynomial is $O$ of its top power, TAOCP Section 1.2.11.1).** If $P(n) = a_0 + a_1 n + \cdots + a_m n^m$ is a polynomial of degree at most $m$, then $P(n) = O(n^m)$. In detail, $|P(n)| \le (|a_0| + \cdots + |a_m|)\, n^m$ for all $n \ge 1$.

Node: none · Lean: `TAOCP.S1_2_11.poly_isBigO`

*Explanation.* The top power of $n$ dominates all lower powers, once $n \ge 1$. The constant $M$ is the sum of the sizes of the coefficients, and $n_0 = 1$.

*Example.* Take $P(n) = 4 - 7n + 3n^2$ and $m = 2$. Then $M = 4 + 7 + 3 = 14$. At $n = 3$ it holds that $P(3) = 4 - 21 + 27 = 10$, and the bound is $14 \cdot 9 = 126$. The bound is far from tight, but it holds.

*Proof.* For $n \ge 1$ and $0 \le k \le m$ it holds that $n^k \le n^m$. So $|P(n)| \le \sum_k |a_k| n^k \le \sum_k |a_k| n^m$. $\square$

**Example C1.1.2.11.1.4 (a true bound that is weak, TAOCP eq. 1.2.11.1(2)).** For the sum of squares,

$$1^2 + 2^2 + \cdots + n^2 = O(n^4).$$

Node: TA543H17GK · Lean: `TAOCP.S1_2_11.eq2`

*Explanation.* The sum of squares is $S(n) = \frac13 n (n + \frac12)(n + 1) = \frac13 n^3 + \frac12 n^2 + \frac16 n$ (Section 1.2.3). It is a polynomial of degree $3$, so it is $O(n^3)$ by Theorem C1.1.2.11.1.3, and it is also $O(n^4)$, since $n^3 \le n^4$. The statement is true, but it is weak: it gives an upper bound that is larger than the truth by a factor of $n$. An $O$ bound never says that the bound is close to the truth.

*Example.* For $n = 10$ the sum is $385$ and $n^4 = 10000$. For $n = 100$ the sum is $338350$ and $n^4 = 10^8$. The ratio $S(n)/n^4$ is $0.0385$ and $0.0034$ at these two points and it tends to $0$. So the constant $M = 1$ is far larger than needed for large $n$.

*Proof.* By Theorem C1.1.2.11.1.3 with $m = 4$ and the coefficients $0, 1/6, 1/2, 1/3, 0$, it holds that $S(n) \le (1/6 + 1/2 + 1/3) n^4 = n^4$ for $n \ge 1$. So $M = 1$ and $n_0 = 1$. $\square$

**Example C1.1.2.11.1.5 (a stronger bound, TAOCP eq. 1.2.11.1(3)).** For the same sum,

$$1^2 + 2^2 + \cdots + n^2 = O(n^3).$$

Node: TA5DHAEJHJ · Lean: `TAOCP.S1_2_11.eq3`

*Explanation.* This is the sharp order of growth. The sum is a polynomial of degree $3$, so the exponent $3$ cannot be lowered.

*Example.* At $n = 10$ the ratio $S(n)/n^3$ is $0.385$. At $n = 100$ it is $0.33835$. It tends to $1/3$. A constant that works is $M = 1$, and it is tight at $n = 1$ where $S(1) = 1 = 1^3$.

*Proof.* The proof needs $\frac13(n + \frac12)(n+1) \le n^2$ for $n \ge 1$. The left side is $\frac13 n^2 + \frac12 n + \frac16$, and $n^2 - (\frac13 n^2 + \frac12 n + \frac16) = \frac23 n^2 - \frac12 n - \frac16 = \frac16(4n^2 - 3n - 1) = \frac16(4n+1)(n-1) \ge 0$ for $n \ge 1$. Hence $S(n) \le n^3$ with $M = 1$ and $n_0 = 1$. $\square$

**Example C1.1.2.11.1.6 (the leading term and an error, TAOCP eq. 1.2.11.1(4)).** For the same sum,

$$1^2 + 2^2 + \cdots + n^2 = \frac13 n^3 + O(n^2).$$

Node: TAM5S69K8G · Lean: `TAOCP.S1_2_11.eq4`

*Explanation.* This is the strongest of the three statements. It gives the main term $\frac13 n^3$ exactly and bounds the rest. The rest is $\frac12 n^2 + \frac16 n$, which is $O(n^2)$ by Theorem C1.1.2.11.1.3.

*Example.* At $n = 10$ the difference $S(n) - n^3/3$ is $385 - 333.33 = 51.67$, and $n^2 = 100$, so the ratio is $0.5167$. At $n = 100$ the ratio is $5016.67/10000 = 0.5017$. It tends to $1/2$, so the best constant for large $n$ is a little over $1/2$.

*Proof.* It holds that $S(n) - \frac13 n^3 = \frac12 n^2 + \frac16 n \le (\frac12 + \frac16) n^2 = \frac23 n^2$ for $n \ge 1$. So $M = 2/3$ and $n_0 = 1$. $\square$

**Theorem C1.1.2.11.1.7 (a function is $O$ of itself, TAOCP eq. 1.2.11.1(5)).** For each function $f$,

$$f(n) = O(f(n)).$$

Node: TAPPCTBPSY · Lean: `TAOCP.S1_2_11.eq5`

*Explanation.* This is the equation that lets a plain function enter a formula with $O$.

*Example.* Let $f(n) = n^2 - 3$. Then $|f(n)| \le 1 \cdot |f(n)|$ for all $n$. So $M = 1$ and $n_0 = 1$, and the bound is an equality.

*Proof.* The bound $|f(n)| \le 1 \cdot |f(n)|$ is true for each $n$. $\square$

**Theorem C1.1.2.11.1.8 (a constant factor, TAOCP eq. 1.2.11.1(6)).** If $c$ is a constant, then

$$c \cdot O(f(n)) = O(f(n)).$$

Node: TASP3P3WPA · Lean: `TAOCP.S1_2_11.eq6`

*Explanation.* A constant factor is absorbed into the hidden constant $M$. The statement holds also for $c = 0$. For $c \ne 0$ the reverse inclusion is true too, since $g = c \cdot (g/c)$.

*Example.* Let $u(n) = 2n + 1$, which lies in $O(n)$ with $M = 3$ and $n_0 = 1$. Then $-5u(n) = -10n - 5$ has $|{-10n - 5}| \le 15 n$. So it lies in $O(n)$ with $M = 15$.

*Proof.* Let $g \in O(f)$ with constants $M$ and $n_0$. Then $|c\,g(n)| = |c|\,|g(n)| \le |c|\,M\,|f(n)|$ for $n \ge n_0$. The constant $|c| M$ is positive if $c \ne 0$ (use any positive constant if $c = 0$). So $c\,g \in O(f)$. $\square$

**Theorem C1.1.2.11.1.9 (the sum of two terms of the same order, TAOCP eq. 1.2.11.1(7)).**

$$O(f(n)) + O(f(n)) = O(f(n)).$$

Node: TAZEJMRFX0 · Lean: `TAOCP.S1_2_11.eq7`

*Explanation.* The two hidden functions may differ and they have different constants. The sum has the larger $n_0$ and the sum of the two constants $M$.

*Example.* Let $u(n) = 3n - 2$ and $v(n) = -7n + 4$, both in $O(n)$. The first has $|3n - 2| \le 3n + 2 \le 5n$, so $M_u = 5$. The second has $|-7n + 4| \le 7n + 4 \le 11n$, so $M_v = 11$. The sum is $-4n + 2$, and $|-4n + 2| \le 4n + 2 \le 6n$ for $n \ge 1$. So the sum lies in $O(n)$ with $M = 6$. The proof below gives the larger constant $M_u + M_v = 16$, which is valid but not the best.

*Proof.* Let $u$ have the constants $(M_1, n_1)$ and $v$ the constants $(M_2, n_2)$. For $n \ge \max(n_1, n_2)$ it holds that $|u + v| \le |u| + |v| \le (M_1 + M_2)|f|$. $\square$

**Theorem C1.1.2.11.1.10 (an $O$ of an $O$, TAOCP eq. 1.2.11.1(8)).**

$$O(O(f(n))) = O(f(n)).$$

Node: TAQD01BT8E · Lean: `TAOCP.S1_2_11.eq8`

*Explanation.* The left side is the set of all $g$ for which some $h \in O(f)$ has $g \in O(h)$. A chain of two bounds is a bound by the product of the two constants.

*Example.* Let $h(n) = 2n^2 + 1$, which lies in $O(n^2)$ with $M = 3$ and $n_0 = 1$. Let $g(n) = 5(-1)^n(2n^2 + 1)$. Then $|g| = 5|h|$, so $g \in O(h)$ with $M = 5$. Also $|h| \le 3n^2$, so $|g| \le 15 n^2$, and $g \in O(n^2)$ with the product of the constants, $5 \cdot 3 = 15$.

*Proof.* Let $h \in O(f)$ with the constants $(M_1, n_1)$, and let $g \in O(h)$ with the constants $(M_2, n_2)$. For $n \ge \max(n_1, n_2)$ it holds that $|g(n)| \le M_2 |h(n)| \le M_2 M_1 |f(n)|$. So $g \in O(f)$. $\square$

**Theorem C1.1.2.11.1.11 (a product, TAOCP eq. 1.2.11.1(9)).**

$$O(f(n))\,O(g(n)) = O(f(n)\,g(n)).$$

Node: TAEMBJPWG8 · Lean: `TAOCP.S1_2_11.eq9`

*Explanation.* The product of two bounded errors is bounded by the product of the bounds. This is the tool for the product of two formulas with errors.

*Example.* Let $u(n) = 3n + 1 \in O(n)$ with $M = 4$ and $n_0 = 1$, and let $v(n) = 2n^2 - 5 \in O(n^2)$ with $M = 7$ and $n_0 = 1$. The product $uv = 6n^3 + 2n^2 - 15n - 5$ satisfies $|uv| \le 28 n^3$. At $n = 2$: $uv = 7 \cdot 3 = 21$ and $28 \cdot 8 = 224$.

*Proof.* Let $u \in O(f)$ with $(M_1, n_1)$ and $v \in O(g)$ with $(M_2, n_2)$. For $n \ge \max(n_1, n_2)$ it holds that $|uv| = |u||v| \le M_1 |f| \, M_2 |g| = M_1 M_2 |fg|$. $\square$

**Theorem C1.1.2.11.1.12 (a factor comes out, TAOCP eq. 1.2.11.1(10)).**

$$O(f(n)\,g(n)) = f(n)\,O(g(n)).$$

Node: TAXVEXFG67 · Lean: `TAOCP.S1_2_11.eq10`, `TAOCP.S1_2_11.eq10_rev`

*Explanation.* Here $f(n)$ is a fixed function, not an $O$ symbol, and both inclusions hold. The proof needs a convention for the places where $f(n) = 0$: there every element of the left set is $0$ for $n \ge n_0$.

*Example.* Let $f(n) = n$ and $g(n) = \ln n$. A function in $O(n \ln n)$ is $h(n) = 2n \ln n + n$ for $n \ge 3$ (since $\ln n \ge 1$ then, $|h| \le 3 n \ln n$). Write $h = n \cdot u$ with $u(n) = 2 \ln n + 1$, and $|u| \le 3 \ln n$. So $u \in O(\ln n)$, and $h \in n \cdot O(\ln n)$. In the other direction $n \cdot (\ln n \cdot (-1)^n)$ lies in $O(n \ln n)$ with $M = 1$.

*Proof.* The inclusion from right to left: let $u \in O(g)$ with $(M, n_0)$. For $n \ge n_0$, $|f(n)u(n)| \le M |f(n) g(n)|$. So $fu \in O(fg)$. The inclusion from left to right: let $h \in O(fg)$ with $(M, n_0)$. Define $u(n) = h(n)/f(n)$ if $f(n) \ne 0$ and $u(n) = 0$ if $f(n) = 0$. For $n \ge n_0$, if $f(n) \ne 0$ then $|u(n)| = |h(n)|/|f(n)| \le M|g(n)|$. If $f(n) = 0$ then $|h(n)| \le M \cdot 0 = 0$, so $h(n) = 0 = f(n) u(n)$, and $|u(n)| = 0 \le M|g(n)|$. So $u \in O(g)$ and $h = fu \in f \cdot O(g)$. $\square$

**Definition C1.1.2.11.1.13 (the symbol $O$ for a complex variable near zero, TAOCP Section 1.2.11.1).** Let $f$ be a function of a complex variable $z$. Sums, products and equations with the symbol $O(f(z))$ are read as in Definition C1.1.2.11.1.1. Here a function $g$ belongs to $O(f(z))$ when two positive numbers $M$ and $r$ exist such that

$$|g(z)| \le M\,|f(z)| \qquad \text{whenever } |z| < r.$$

Node: none

*Explanation.* This is the same idea with a different limit. Now $z$ goes to $0$, and the bound holds inside a disc of radius $r$. All the rules of eqs. (5) to (10) hold in the same form, with the same proofs: replace "$n \ge n_0$" by "$|z| < r$" and take the smaller of two radii where a proof takes the larger of two $n_0$. A third form, with $x \to \infty$ over the real numbers, is used in Lemma C1.1.2.11.1.20.

*Example.* The function $\sin z$ is in $O(z)$. For $|z| < 1$ the series $z - z^3/3! + z^5/5! - \cdots$ gives $|\sin z| \le |z| \sum_{k \ge 0} 1/(2k+1)! = |z| \sinh 1 < 1.18\,|z|$. So $M = 1.18$ and $r = 1$ work.

**Theorem C1.1.2.11.1.14 (a convergent power series, TAOCP eq. 1.2.11.1(11)).** Let $g(z) = \sum_{k \ge 0} a_k z^k$ be a power series that converges at one point $z_0 \ne 0$. Then for each integer $m \ge 0$

$$g(z) = a_0 + a_1 z + \cdots + a_m z^m + O(z^{m+1}).$$

Node: TAXX69HR0S · Lean: `TAOCP.S1_2_11.eq11`

*Explanation.* The tail of the series is small. Convergence at one point $z_0$ makes the terms $a_k z_0^k$ bounded, and the bound controls the tail inside the disc of radius $|z_0|/2$. If the series converges at a point far from $0$, then $r$ can be large.

*Example.* Take $g(z) = e^z$, $m = 2$ and $z_0 = 1$. Then $a_k z_0^k = 1/k! \le 1 = B$. The proof below gives $M = 2B/|z_0|^3 = 2$ and $r = 1/2$. At $z = 0.1$: $e^{0.1} = 1.10517092$, the partial sum $1 + 0.1 + 0.005$ is $1.105$, the tail is $0.00017092$, and the bound is $2 \cdot 0.1^3 = 0.002$.

*Proof.* The terms $a_k z_0^k$ of a convergent series tend to $0$, so there is a number $B$ with $|a_k z_0^k| \le B$ for all $k$. Let $|z| \le |z_0|/2$ and put $q = |z/z_0| \le 1/2$. Then

$$\left|\sum_{k > m} a_k z^k\right| \le \sum_{k > m} |a_k z_0^k|\, q^k \le B \sum_{k > m} q^k = \frac{B\, q^{m+1}}{1 - q} \le 2B\, q^{m+1} = \frac{2B}{|z_0|^{m+1}}\, |z|^{m+1}.$$

(The sum $\sum_{k \ge 0} a_k z^k$ converges at $z$, since the comparison with the geometric series shows that it converges absolutely.) So the tail is in $O(z^{m+1})$ with $M = 2B/|z_0|^{m+1}$ and $r = |z_0|/2$. $\square$

**Theorem C1.1.2.11.1.15 (the exponential, TAOCP eq. 1.2.11.1(12)).** For each $m \ge 0$,

$$e^z = 1 + z + \frac{z^2}{2!} + \cdots + \frac{z^m}{m!} + O(z^{m+1}).$$

Node: TAJ9YJDR17 · Lean: `TAOCP.S1_2_11.eq12`, `TAOCP.S1_2_11.eq12_real`

*Explanation.* The exponential series converges for all $z$, so Theorem C1.1.2.11.1.14 applies with any $z_0$. For real $z \ge 0$ there is a sharper bound: $0 \le e^z - \sum_{k \le m} z^k/k! \le z^{m+1} e^z/(m+1)!$, since $(m+1+j)! \ge (m+1)!\,j!$.

*Example.* Let $m = 3$ and $z = 0.1$. The partial sum is $1 + 0.1 + 0.005 + 0.000166667 = 1.105166667$. The value is $e^{0.1} = 1.105170918$. The error is $4.251 \cdot 10^{-6}$, and the next term of the series $z^4/24 = 4.167 \cdot 10^{-6}$ is close to it, as the sharper bound predicts: the bound is $10^{-4} \cdot 1.1052/24 = 4.60 \cdot 10^{-6}$.

*Proof.* Take $a_k = 1/k!$ and $z_0 = 1$ in Theorem C1.1.2.11.1.14. The series converges by the ratio test, since $a_{k+1}/a_k = 1/(k+1) \to 0$. $\square$

**Theorem C1.1.2.11.1.16 (the logarithm, TAOCP eq. 1.2.11.1(13)).** For each $m \ge 1$,

$$\ln(1 + z) = z - \frac{z^2}{2} + \cdots + \frac{(-1)^{m+1}}{m}\, z^m + O(z^{m+1}).$$

Node: TA92HN8ZFR · Lean: `TAOCP.S1_2_11.eq13`, `TAOCP.S1_2_11.eq13_real`

*Explanation.* The series of $\ln(1 + z)$ converges for $|z| < 1$ and it converges also at $z = 1$. The point $z_0 = 1/2$ is used, where the terms are easy to bound. The statement is about $z$ in a disc around $0$, so $1 + z$ stays near $1$ and the logarithm is the principal one.

*Example.* Let $m = 3$ and $z = 0.1$. The partial sum is $0.1 - 0.005 + 0.000333333 = 0.095333333$ and $\ln 1.1 = 0.0953101798$. The error is $-2.315 \cdot 10^{-5}$, which is close to the next term $-z^4/4 = -2.5 \cdot 10^{-5}$.

*Proof.* It holds that $\ln(1 + z) = \sum_{k \ge 1} (-1)^{k+1} z^k/k$ for $|z| < 1$, as the integral of $1/(1+t) = \sum (-t)^k$ from $0$ to $z$ (Section 1.2.9). The series converges at $z_0 = 1/2$. Theorem C1.1.2.11.1.14 gives the claim. $\square$

**Theorem C1.1.2.11.1.17 (the binomial series, TAOCP eq. 1.2.11.1(14)).** For each real or complex $\alpha$ and each $m \ge 0$,

$$(1 + z)^{\alpha} = 1 + \alpha z + \binom{\alpha}{2} z^2 + \cdots + \binom{\alpha}{m} z^m + O(z^{m+1}).$$

Node: TA9RPN3V4M · Lean: `TAOCP.S1_2_11.eq14` (partial)

*Explanation.* The binomial series is the Taylor series of $(1+z)^\alpha$, and it converges for $|z| < 1$. The coefficients $\binom{\alpha}{k} = \alpha(\alpha - 1) \cdots (\alpha - k + 1)/k!$ are defined for each $\alpha$ (Section 1.2.6). When $\alpha$ is a nonnegative integer, the series stops at $k = \alpha$ and the error is $0$ for $m \ge \alpha$.

*Example.* Take $\alpha = 1/2$, $m = 2$ and $z = 0.1$. The coefficients are $\binom{1/2}{1} = 1/2$ and $\binom{1/2}{2} = -1/8$. The partial sum is $1 + 0.05 - 0.00125 = 1.04875$ and $\sqrt{1.1} = 1.048808848$. The error is $5.885 \cdot 10^{-5}$, close to the next term $\binom{1/2}{3} z^3 = z^3/16 = 6.25 \cdot 10^{-5}$.

*Proof.* The series $\sum \binom{\alpha}{k} z^k$ has the ratio $|\binom{\alpha}{k+1}/\binom{\alpha}{k}| = |\alpha - k|/(k+1) \to 1$ of consecutive coefficients, so it converges for $|z| < 1$ and in particular at $z_0 = 1/2$. Its sum is $(1+z)^\alpha$ for $|z| < 1$ (Section 1.2.9). Theorem C1.1.2.11.1.14 gives the claim. $\square$

**Theorem C1.1.2.11.1.18 (the series of the harmonic numbers, TAOCP eq. 1.2.11.1(15)).** For each $m \ge 1$, with $H_k = 1 + 1/2 + \cdots + 1/k$,

$$\frac{1}{1 - z} \ln \frac{1}{1 - z} = z + H_2 z^2 + \cdots + H_m z^m + O(z^{m+1}).$$

Node: TAC9CS23R1 · Lean: not yet stated

*Explanation.* The left side is the generating function of the harmonic numbers (Section 1.2.9). The statement is that the first $m$ harmonic numbers are the first $m$ coefficients, with an error of the order of the next power. Since $H_1 = 1$, the first term is $z$ and not $H_1 z$ written out.

*Example.* Take $m = 3$ and $z = 0.1$. The partial sum is $0.1 + 1.5 \cdot 0.01 + (11/6) \cdot 0.001 = 0.116833333$. The left side is $\ln(1/0.9)/0.9 = 0.117067240$. The error is $2.339 \cdot 10^{-4}$, and the next term $H_4 z^4 = (25/12) \cdot 10^{-4} = 2.083 \cdot 10^{-4}$ is of the same size.

*Proof.* The product of $1/(1-z) = \sum_{j \ge 0} z^j$ and $\ln(1/(1-z)) = \sum_{k \ge 1} z^k/k$ has the coefficient of $z^n$ equal to $\sum_{k=1}^{n} 1/k = H_n$, since $z^k/k$ pairs with $z^{n-k}$. Both series converge for $|z| < 1$, so the product converges there and equals the left side. At $z_0 = 1/2$ the terms $H_n 2^{-n}$ tend to $0$ because $H_n \le n$. Theorem C1.1.2.11.1.14 gives the claim. $\square$

**Lemma C1.1.2.11.1.19 (the Stirling numbers of a real argument, TAOCP Section 1.2.11.1).** For each integer $k \ge 0$ there are polynomials $\sigma_k(r)$ and $\tau_k(r)$ in $r$, of degree at most $2k$, with $\sigma_k(n) = \left[{n \atop n-k}\right]$ for all integers $n \ge 0$ and $\tau_k(n) = \left\{{n \atop n-k}\right\}$ for all integers $n \ge k$. For real $r$ the book writes $\left[{r \atop r-k}\right]$ and $\left\{{r \atop r-k}\right\}$ for $\sigma_k(r)$ and $\tau_k(r)$. The first ones are

$$\sigma_0 = \tau_0 = 1, \qquad \sigma_1 = \tau_1 = \frac{r(r-1)}{2},$$
$$\sigma_2 = \frac{r(r-1)(r-2)(3r-1)}{24}, \qquad \tau_2 = \frac{r(r-1)(r-2)(3r-5)}{24},$$
$$\sigma_3 = \frac{r^2 (r-1)^2 (r-2)(r-3)}{48}, \qquad \tau_3 = \frac{r(r-1)(r-2)^2 (r-3)^2}{48}.$$

Node: none

*Explanation.* The Stirling numbers are defined for integers. When the lower index is the upper index minus a fixed $k$, the number is a polynomial in the upper index, and this gives the meaning for real $r$. The polynomials are unique, since a polynomial is fixed by its values at infinitely many integers. Note that $\sigma_k(n) = 0$ for integers $0 \le n < k$, and the polynomial takes the value $0$ there too.

*Example.* The values $\sigma_2(4) = 4 \cdot 3 \cdot 2 \cdot 11/24 = 11 = \left[{4 \atop 2}\right]$, $\sigma_3(4) = 16 \cdot 9 \cdot 2 \cdot 1/48 = 6 = \left[{4 \atop 1}\right]$, $\tau_2(4) = 4 \cdot 3 \cdot 2 \cdot 7/24 = 7 = \left\{{4 \atop 2}\right\}$ and $\tau_3(4) = 4 \cdot 3 \cdot 4 \cdot 1/48 = 1 = \left\{{4 \atop 1}\right\}$ agree with Section 1.2.6. At $r = 1/2$ the values are $\sigma_1 = \tau_1 = -1/8$, $\sigma_2 = 1/128$, $\tau_2 = -7/128$, $\sigma_3 = 5/1024$ and $\tau_3 = -75/1024$.

*Proof.* First kind. The product $x(x+1)\cdots(x+n-1) = x^n \prod_{i=0}^{n-1}(1 + i/x)$ has the coefficient of $x^{n-k}$ equal to the elementary symmetric sum $e_k(0, 1, \ldots, n-1)$. By Section 1.2.6 this coefficient is $\left[{n \atop n-k}\right]$. Newton's identities $k\,e_k = \sum_{i=1}^{k} (-1)^{i-1} e_{k-i}\, p_i$ with the power sums $p_i = 0^i + 1^i + \cdots + (n-1)^i$ express $e_k$ as a polynomial in $p_1, \ldots, p_k$, each term of which has the form $\prod p_{i_t}$ with $\sum i_t \le k$. The sum $p_i$ is a polynomial in $n$ of degree $i + 1$ (Section 1.2.11.2 below, or induction on $i$ with the difference of $n^{i+1}$). A product of $t \le k$ of them has degree $\sum (i_t + 1) \le 2k$. So $e_k$ is a polynomial $\sigma_k(n)$ of degree at most $2k$, and the identity holds for all integers $n \ge 0$ (the Newton identities are identities of polynomials in the variables, so they also give $e_k = 0$ when there are fewer than $k$ variables).

Second kind. The recursion $\left\{{n \atop m}\right\} = m \left\{{n-1 \atop m}\right\} + \left\{{n-1 \atop m-1}\right\}$ is also the recursion of the complete symmetric sum $h_{n-m}(1, 2, \ldots, m)$ in the variable $m$ and the degree $n - m$: with $h_k(1..m) = m\,h_{k-1}(1..m) + h_k(1..m-1)$, which splits the monomials by the power of $m$. The start values agree: for $m = 0$ both sides are $0$ unless $n = 0$, and for $k = 0$ both sides are $1$. So $\left\{{n \atop n-k}\right\} = h_k(1, \ldots, n-k)$. Newton's identities for $h$, $k\,h_k = \sum_{i=1}^{k} h_{k-i}\, p_i$, with $p_i = 1^i + \cdots + (n-k)^i$, give a polynomial in $n$ of degree at most $2k$ by the same count. This holds for all integers $n \ge k$.

The table is the result of this computation for $k \le 3$. Each entry was checked against the integer values $n = 0, \ldots, 12$ of the Stirling numbers. $\square$

**Lemma C1.1.2.11.1.20 (the ratio of two gamma values, a tool of C1 for TAOCP eqs. 1.2.11.1(16) and (17)).** Let $s$ be real and $m \ge 0$ an integer. As $x \to \infty$ through the real numbers,

$$\frac{\Gamma(x + s)}{\Gamma(x)} = x^s \left(1 + \sum_{k=1}^{m} \sigma_k(s)\, x^{-k}\right) + O\!\left(x^{s-m-1}\right).$$

Node: none

*Explanation.* This is the form of eq. (16) for real $x$. For the integer $x = n$ the left side is $n^{\overline{s}}$, the rising power of $n$ with a real exponent $s$ (Section 1.2.5 defines $n^{\overline{s}} = \Gamma(n+s)/\Gamma(n)$). The lemma has two steps. The first step uses the series of Stirling to show that an expansion exists, with coefficients $c_k(s)$ that are polynomials in $s$. The second step shows that $c_k = \sigma_k$ by a comparison with integer $s$.

*Example.* Take $s = -1$. Then $\Gamma(x - 1)/\Gamma(x) = 1/(x - 1) = x^{-1}(1 + x^{-1} + x^{-2} + \cdots)$, and the coefficients are $1, 1, 1, \ldots$. The polynomials give $\sigma_1(-1) = (-1)(-2)/2 = 1$ and $\sigma_2(-1) = (-1)(-2)(-3)(-4)/24 = 1$. For $s = 1/2$ the coefficients are $1, -1/8, 1/128, 5/1024$ (Lemma C1.1.2.11.1.19), and a numeric check at $x = 100$ gives $\Gamma(100.5)/\Gamma(100) = 9.98750786126$ against $10 \cdot (1 - 0.00125 + 0.00000078125 + 0.00000000488) = 9.98750786133$.

*Proof.* Step 1. The series of Stirling holds also with a shift. The book proves the case of $n!$ in eqs. 1.2.11.2(18) and (19), and Euler's summation formula of Section 1.2.11.2, used on $\ln(x + s + k)$ for $k \ge 0$, gives the shifted form in the same way. For fixed real $s$,

$$\ln \Gamma(x + s) = \left(x + s - \tfrac12\right)\ln x - x + \tfrac12 \ln 2\pi + \sum_{j=1}^{m} \frac{(-1)^{j+1} B_{j+1}(s)}{j(j+1)}\, x^{-j} + O(x^{-m-1}),$$

where $B_{j+1}(s)$ is the Bernoulli polynomial. Subtract the same formula for $s = 0$. Since $B_{j+1}(0) = B_{j+1}$, the difference is

$$\ln \frac{\Gamma(x+s)}{\Gamma(x)} = s \ln x + u(x), \qquad u(x) = \sum_{j=1}^{m} a_j(s)\, x^{-j} + O(x^{-m-1}), \quad a_j(s) = \frac{(-1)^{j+1}(B_{j+1}(s) - B_{j+1})}{j(j+1)}.$$

Each $a_j$ is a polynomial in $s$ of degree $j + 1$. Since $u(x) = O(1/x) \to 0$, eq. (12) gives $e^{u} = \sum_{l \le m} u^l/l! + O(u^{m+1})$. Expand the powers of the sum in $u$ and drop the terms of order $x^{-m-1}$ and higher. This gives $e^{u(x)} = 1 + \sum_{k=1}^{m} c_k(s)\, x^{-k} + O(x^{-m-1})$. Each $c_k(s)$ is a sum of products $\prod a_{j_t}(s)$ with $\sum j_t = k$, so it is a polynomial in $s$ of degree at most $\sum (j_t + 1) \le 2k$. Multiply by $x^s$.

Step 2. Let $s$ be an integer with $s \ge 0$. Then $\Gamma(x+s)/\Gamma(x) = x(x+1)\cdots(x+s-1) = \sum_{k=0}^{s} \sigma_k(s) x^{s-k}$ exactly, by Lemma C1.1.2.11.1.19. So $x^s \sum_{k \le m} (c_k(s) - \sigma_k(s))\, x^{-k} = O(x^{s-m-1})$, with $\sigma_k(s) = 0$ for $k > s$ (which the lemma gives). A sum $\sum_{k \le m} w_k x^{-k}$ that is $O(x^{-m-1})$ has all $w_k = 0$: if $w_j$ is the first nonzero one, multiply by $x^j$ and let $x \to \infty$ to get $w_j = 0$. Hence $c_k(s) = \sigma_k(s)$ for every integer $s \ge 0$. Two polynomials in $s$ that agree at all nonnegative integers are equal, so $c_k = \sigma_k$. $\square$

**Theorem C1.1.2.11.1.21 (the rising power by powers, TAOCP eq. 1.2.11.1(16)).** Let $n^{\overline{r}} = \Gamma(n+r)/\Gamma(n)$ be the rising power of Section 1.2.5, and let $\left[{r \atop r-k}\right] = \sigma_k(r)$ be the polynomial of Lemma C1.1.2.11.1.19. For each real $r$ and each integer $m \ge 0$, as $n \to \infty$,

$$n^{\overline{r}} = \sum_{k=0}^{m} \left[{r \atop r-k}\right] n^{r-k} + O\!\left(n^{r-m-1}\right).$$

Node: TAY1623TM5 · Lean: not yet stated

*Explanation.* For a nonnegative integer $r$ the rising power $n(n+1)\cdots(n+r-1)$ is a polynomial, and its coefficients are the Stirling numbers of the first kind. The formula says that the same coefficients, extended to real $r$ by Lemma C1.1.2.11.1.19, give the correct expansion of $n^{\overline{r}}$ in powers of $n$, even when $r$ is not an integer. If $r$ is an integer, the sum stops at $k = r$, and the error is $0$ for $m \ge r$. For a negative integer $r$ the full series converges once $n$ exceeds $|r|$. For $r = -1$ it holds that $n^{\overline{-1}} = 1/(n-1) = n^{-1} + n^{-2} + n^{-3} + \cdots$, and $\sigma_k(-1) = 1$ for all $k$.

The sum is not a convergent series in general. For $r = 1/2$ the coefficients $\sigma_k(1/2)$ become large. Exact fractions give the terms $|\sigma_k(1/2)|\,2^{-k}$ at $n = 2$: $0.0625$ for $k = 1$, $0.00061$ for $k = 3$, $2.1 \cdot 10^{-7}$ for $k = 10$ and $9.9 \cdot 10^{-8}$ for $k = 14$, which is the smallest. After that the terms rise: $303$ for $k = 44$ and $47620$ for $k = 48$. So the series diverges, as the book says for each $n$, and exercise 1.2.11.1-12 proves it. Each truncation is still right.

*Example.* Take $r = 3$ and $n = 4$: $4 \cdot 5 \cdot 6 = 120 = 4^3 + 3 \cdot 4^2 + 2 \cdot 4 = 64 + 48 + 8$, with $\sigma_1(3) = 3$ and $\sigma_2(3) = 2$. Take $r = 1/2$ and $n = 100$: the exact value is $\Gamma(100.5)/\Gamma(100) = 9.98750786126$. The partial sums $\sum_{k \le m}$ and their errors are

| $m$ | partial sum | exact minus sum | error $/\ n^{r-m-1}$ |
|---|---|---|---|
| 0 | 10 | $-1.249 \cdot 10^{-2}$ | $-0.1249$ |
| 1 | 9.9875 | $7.861 \cdot 10^{-6}$ | $0.00786$ |
| 2 | 9.9875078125 | $4.876 \cdot 10^{-8}$ | $0.004876$ |
| 3 | 9.98750786132812 | $-6.561 \cdot 10^{-11}$ | $-0.000656$ |

The last column tends to the next coefficient $\sigma_{m+1}(1/2)$, which is $-0.125$, $0.00781$, $0.00488$ and $-0.00064$ for $m = 0, 1, 2, 3$. So the error is the next term, up to a factor that tends to $1$.

*Proof.* Put $s = r$ and $x = n$ in Lemma C1.1.2.11.1.20 and multiply the sum by $n^r$ term by term. The remainder is $O(n^{r-m-1})$ already. $\square$

**Theorem C1.1.2.11.1.22 (the falling power by powers, TAOCP eq. 1.2.11.1(17)).** Let $n^{\underline{r}} = \Gamma(n+1)/\Gamma(n+1-r)$ be the falling power for real $r$ (it is $n(n-1)\cdots(n-r+1)$ for a nonnegative integer $r$), and let $\left[{r \atop r-k}\right] = \sigma_k(r)$ be the polynomial of Lemma C1.1.2.11.1.19. For each real $r$ and each integer $m \ge 0$, as $n \to \infty$,

$$n^{\underline{r}} = \sum_{k=0}^{m} (-1)^k \left[{r \atop r-k}\right] n^{r-k} + O\!\left(n^{r-m-1}\right).$$

Node: TAGS7CH2PT · Lean: not yet stated

*Explanation.* This is the companion of eq. (16) for the falling power. The coefficients are the same polynomials $\sigma_k(r)$, now with the alternating sign $(-1)^k$. For a nonnegative integer $r$ the sum stops at $k = r$, the error is $0$ for $m \ge r$, and the formula is eq. 1.2.6(44), the expansion of $n^{\underline{r}}$ in powers of $n$ with the Stirling numbers of the first kind. For other $r$ the sum is an asymptotic series in the same sense as eq. (16): for $r = 1/2$ its terms are, up to sign, the terms of the divergent series of eq. (16).

*Example.* Take $r = 3$ and $n = 4$: $4 \cdot 3 \cdot 2 = 24 = 4^3 - 3 \cdot 4^2 + 2 \cdot 4 = 64 - 48 + 8$, with $\sigma_1(3) = 3$ and $\sigma_2(3) = 2$. Take $r = 1/2$ and $n = 100$: the exact value is $n^{\underline{1/2}} = \Gamma(101)/\Gamma(100.5) = 10.0125077636093$. The partial sums and their errors are

| $m$ | partial sum | exact minus sum | error $/\ n^{r-m-1}$ |
|---|---|---|---|
| 0 | 10 | $1.251 \cdot 10^{-2}$ | $0.1251$ |
| 1 | 10.0125 | $7.764 \cdot 10^{-6}$ | $0.00776$ |
| 2 | 10.0125078125 | $-4.889 \cdot 10^{-8}$ | $-0.004889$ |
| 3 | 10.0125077636719 | $-6.256 \cdot 10^{-11}$ | $-0.000626$ |

The last column tends to the next coefficient $(-1)^{m+1}\sigma_{m+1}(1/2)$, which is $0.125$, $0.00781$, $-0.00488$ and $-0.00064$ for $m = 0, 1, 2, 3$.

*Proof.* Put $x = n + 1 - r$. Then $n^{\underline{r}} = \Gamma(x + r)/\Gamma(x)$, and Lemma C1.1.2.11.1.20 gives $n^{\underline{r}} = \sum_{k \le m} \sigma_k(r)\, x^{r-k} + O(x^{r-m-1})$. Write $x^{r-k} = n^{r-k}(1 + (1-r)/n)^{r-k}$ and expand by eq. (14): $x^{r-k} = n^{r-k} \sum_{l \le m-k} \binom{r-k}{l}(1-r)^l n^{-l} + O(n^{r-m-1})$. Collect the powers of $n$. This gives $n^{\underline{r}} = \sum_{i \le m} d_i(r)\, n^{r-i} + O(n^{r-m-1})$ with $d_i(r) = \sum_{k+l=i} \sigma_k(r) \binom{r-k}{l}(1-r)^l$, a polynomial in $r$. For an integer $r \ge 0$ the falling power is the polynomial $\sum_i (-1)^i \sigma_i(r)\, n^{r-i}$ by eq. 1.2.6(44), so $d_i(r) = (-1)^i \sigma_i(r)$ at all integers $r \ge 0$ by the uniqueness of the coefficients (see the proof of Lemma C1.1.2.11.1.20). Two polynomials that agree at all nonnegative integers are equal. So $d_i = (-1)^i \sigma_i$ for all real $r$. $\square$

*The inverse expansion.* The same method expands the power $n^r$ in falling powers: for each real $r$ and each integer $m \ge 0$,

$$n^{r} = \sum_{k=0}^{m} \left\{{r \atop r-k}\right\} n^{\underline{r-k}} + O\!\left(n^{r-m-1}\right), \qquad \left\{{r \atop r-k}\right\} = \tau_k(r).$$

For a nonnegative integer $r$ this is eq. 1.2.6(45). A check at $r = 3$ and $n = 4$: $64 = 4 \cdot 3 \cdot 2 + 3 \cdot 4 \cdot 3 + 1 \cdot 4 = 24 + 36 + 4$, with $\tau_1(3) = 3$ and $\tau_2(3) = 1$. A check at $r = 1/2$ and $n = 100$, with $n^{\underline{1/2-k}} = \Gamma(101)/\Gamma(100.5 + k)$: the partial sums are $10.0125078$, $10.0000544$, $10.00000072$ and $10.0000000161$ for $m = 0, 1, 2, 3$. The errors $10 - \text{sum}$ divided by $n^{r-m-1}$ are $-0.1251$, $-0.0544$, $-0.0717$ and $-0.161$. They tend to $\tau_{m+1}(1/2)$, which is $-1/8$, $-7/128 = -0.0547$, $-75/1024 = -0.0732$ and $-5509/32768 = -0.168$.

*Proof of the inverse expansion.* Insert the theorem with $r - k$ in place of $r$ into the right side:

$$\sum_{k \le m} \tau_k(r)\, n^{\underline{r-k}} = \sum_{k \le m} \tau_k(r) \sum_{i \le m-k} (-1)^i \sigma_i(r-k)\, n^{r-k-i} + O(n^{r-m-1}) = \sum_{j \le m} w_j(r)\, n^{r-j} + O(n^{r-m-1}),$$

with $w_j(r) = \sum_{k+i=j} (-1)^i \tau_k(r)\, \sigma_i(r-k)$, a polynomial in $r$. Claim: $w_0 = 1$ and $w_j = 0$ for $j \ge 1$. It holds that $w_0 = \tau_0 \sigma_0 = 1$. Let $r \ge j \ge 1$ be an integer. Then $n^r = \sum_{k=0}^{r} \left\{{r \atop r-k}\right\} n^{\underline{r-k}}$ exactly by eq. 1.2.6(45), and each falling power is the polynomial $\sum_i (-1)^i \left[{r-k \atop r-k-i}\right] n^{r-k-i}$ of eq. 1.2.6(44). The coefficient of $n^{r-j}$ on the right is $w_j(r)$, and on the left it is $0$ for $j \ge 1$. So $w_j$ vanishes at all integers $r \ge j$, and it is the zero polynomial. Therefore the sum is $n^r + O(n^{r-m-1})$. $\square$

**Theorem C1.1.2.11.1.23 (the $n$th root of $n$, TAOCP eq. 1.2.11.1(18)).** For all integers $n \ge 1$, with $x = \ln n / n$,

$$\sqrt[n]{n} = e^{x} = 1 + \frac{\ln n}{n} + O\!\left(\left(\frac{\ln n}{n}\right)^{2}\right), \qquad 0 \le \sqrt[n]{n} - 1 - \frac{\ln n}{n} \le \left(\frac{\ln n}{n}\right)^{2}.$$

Node: TAC0KQZM1W · Lean: `TAOCP.S1_2_11.eq18`

*Explanation.* Taking the $n$th root pushes a number toward $1$, but the number $n$ grows, and it is not clear at first which effect wins. The theorem shows that $\sqrt[n]{n}$ tends to $1$ and tells how fast. Write the root as $e^x$ with $x = \ln n/n$ and use eq. (12) with $m = 1$. The only fact needed about $x$ is that it is small: $x \le 1/e$ for all $n$.

*Example.* The values of $\sqrt[n]{n}$ are

| $n$ | 1 | 2 | 3 | 4 | 5 | 10 | 100 |
|---|---|---|---|---|---|---|---|
| $\sqrt[n]{n}$ | 1 | 1.41421 | 1.44225 | 1.41421 | 1.37973 | 1.25893 | 1.04713 |

The sequence has its maximum at $n = 3$ and decreases to $1$ from there on. At $n = 1000$ it holds that $x = 0.006907755$, $e^x = 1.006931669$, $1 + x = 1.006907755$ and the error is $2.391 \cdot 10^{-5}$, below $x^2 = 4.772 \cdot 10^{-5}$. The ratio of the error to $x^2$ is $0.501$, so the best constant for large $n$ is close to $1/2$.

*Proof.* Let $0 \le x \le 1$. The series gives $e^x - 1 - x = \sum_{k \ge 2} x^k/k! \le x^2 \sum_{k \ge 2} 1/k! = x^2 (e - 2) < x^2$, because $x^k \le x^2$ for $k \ge 2$ and $0 \le x \le 1$. The function $\ln t/t$ has the derivative $(1 - \ln t)/t^2$, so it has its maximum $1/e$ at $t = e$. Hence $0 \le \ln n/n \le 1/e < 1$ for $n \ge 1$, and the bound applies with $x = \ln n / n$. So $M = 1$ and $n_0 = 1$. The same derivative is negative for $t > e$, so $\ln n/n$ decreases for $n \ge 3$, and so does $\sqrt[n]{n} = e^{\ln n/n}$. It tends to $e^0 = 1$ because $\ln n/n \to 0$ (exercise 1.2.11.1-8). $\square$

**Theorem C1.1.2.11.1.24 (the size of $n(\sqrt[n]{n} - 1)$, TAOCP eq. 1.2.11.1(19)).** For all integers $n \ge 1$,

$$n\left(\sqrt[n]{n} - 1\right) = \ln n + O\!\left(\frac{(\ln n)^2}{n}\right), \qquad 0 \le n\left(\sqrt[n]{n} - 1\right) - \ln n \le \frac{(\ln n)^2}{n}.$$

Node: TAMV62YZHH · Lean: `TAOCP.S1_2_11.eq19`

*Explanation.* The quantity $n(\sqrt[n]{n} - 1)$ is the difference quotient of $t \mapsto n^t$ at $t = 0$ with step $1/n$, and the derivative of this function at $t = 0$ is $\ln n$. So $\ln n$ is the natural guess, and the theorem bounds the error of the guess. The proof multiplies eq. (18) by $n$: $n\,\bigl(\ln n/n + O((\ln n/n)^2)\bigr) = \ln n + O((\ln n)^2/n)$ by eqs. (6) and (10).

*Example.* At $n = 10$: $n(\sqrt[n]{n} - 1) = 2.589254$, $\ln 10 = 2.302585$, and the difference is $0.286669$ against the bound $(\ln 10)^2/10 = 0.530190$. At $n = 1000$ the value is $6.931669$, $\ln 1000 = 6.907755$ and the difference is $0.023914$ against the bound $0.047717$. At $n = 10^6$ the ratio of the difference to the bound is $0.500002$.

*Proof.* Multiply the inequality of Theorem C1.1.2.11.1.23 by $n$: $0 \le n(\sqrt[n]{n} - 1) - \ln n \le n (\ln n/n)^2 = (\ln n)^2/n$. $\square$

**Definition C1.1.2.11.1.25 (lower bound and exact order, TAOCP Section 1.2.11.1).** Let $f$ and $g$ be functions of $n$. Write $g(n) = \Omega(f(n))$ when two positive numbers $L$ and $n_0$ exist with the lower bound $L\,|f(n)| \le |g(n)|$ at every $n \ge n_0$. Write $g(n) = \Theta(f(n))$ if both $g(n) = O(f(n))$ and $g(n) = \Omega(f(n))$.

Node: TAKKBTFWYX · Lean: `TAOCP.BigOmegaWith`, `TAOCP.S1_2_11.IsOmega`

*Explanation.* The symbol $O$ gives an upper bound only. A reader who sees $g = O(f)$ may think that $f$ is the true order of $g$, but $g$ can be much smaller, for example $n = O(n^2)$. The symbol $\Omega$ is the lower bound: the function $g$ is at least a fixed multiple of $f$ for large $n$. The symbol $\Theta$ states both bounds at once, so that $g$ and $f$ have the same order of growth up to constant factors. In Lean the three are `TAOCP.BigOWith`, `TAOCP.BigOmegaWith` and `TAOCP.ThetaWith`, each with the constants written out.

*Example.* The function $g(n) = (n^2 + n)/2$ is $\Omega(n^2)$ with $L = 1/2$ and $n_0 = 1$, since $(n^2 + n)/2 \ge n^2/2$. It is also $O(n^2)$ with $M = 1$, since $n \le n^2$. So it is $\Theta(n^2)$. It is not $\Omega(n^3)$, since the ratio $g(n)/n^3$ tends to $0$. For the function $\ln n$ and the harmonic numbers it holds that $H_n = \Theta(\ln n)$ with $L = 1$, $M = 1 + 1/\ln 2 = 2.4427$ and $n_0 = 2$: at $n = 2$ the ratio $H_n/\ln n$ is $1.5/0.6931 = 2.164$, and at $n = 1000$ it is $7.4855/6.9078 = 1.084$.

*Proof that the example is correct.* For $n \ge 2$ it holds that $H_n \ge \ln(n+1) > \ln n$, since $H_n = \sum_{k \le n} 1/k \ge \sum_{k \le n} \int_k^{k+1} dt/t = \ln(n+1)$. Also $H_n \le 1 + \ln n$, since $H_n - 1 = \sum_{k=2}^{n} 1/k \le \sum_{k=2}^{n} \int_{k-1}^{k} dt/t = \ln n$. (Theorem C1.1.2.11.1.2 alone gives only $H_n < \ln n + \gamma + 1/n$, which is larger than $1 + \ln n$ at $n = 2$.) Further $1 \le \ln n/\ln 2$ for $n \ge 2$, so $H_n \le (1/\ln 2 + 1) \ln n$. $\square$

**Theorem C1.1.2.11.1.26 (the lower bound, TAOCP eq. 1.2.11.1(20)).** Let $f$ and $g$ be functions of $n$. The statement below is true exactly when some $L > 0$ and some $n_0$ give $|g(n)| \ge L|f(n)|$ from $n = n_0$ on:

$$g(n) = \Omega(f(n)). \tag{20}$$

Node: TAP9PXM23T · Lean: `TAOCP.BigOmegaWith`, `TAOCP.S1_2_11.IsOmega`

*Explanation.* This is the equation that names the lower bound. The condition has the shape of the definition of $O$ with the inequality turned around. The Lean predicate `TAOCP.BigOmegaWith L n₀ f g` says $L|g(n)| \le |f(n)|$ for $n \ge n_0$, so its first function is the larger one. The condition of eq. (20) is therefore `TAOCP.BigOmegaWith L n₀ g f`, with $g$ first, and for $L > 0$ the bridge `TAOCP.BigOmegaWith.isBigO` turns it into `f =O[atTop] g` of Mathlib.

*Example.* Let $g(n) = n^2 - 10n$. Then $g(n) \ge n^2/2$ when $n \ge 20$, since $n^2/2 \ge 10n$ exactly when $n \ge 20$. So $g = \Omega(n^2)$ with $L = 1/2$ and $n_0 = 20$. For $n < 20$ the bound can fail: at $n = 10$ it holds that $g(10) = 0$, while $n^2/2 = 50$. This is why the definition has $n_0$.

*Proof.* The statement is the definition of $\Omega$ in Definition C1.1.2.11.1.25, so the "if and only if" is immediate. $\square$

**Theorem C1.1.2.11.1.27 (the exact order, TAOCP eq. 1.2.11.1(21)).** For functions $f$ and $g$ the equivalence below holds. Each side of it is true exactly when some $L > 0$, $M > 0$ and $n_0$ give $L|f(n)| \le |g(n)| \le M|f(n)|$ from $n = n_0$ on.

$$g(n) = \Theta(f(n)) \iff g(n) = O(f(n)) \text{ and } g(n) = \Omega(f(n)). \tag{21}$$

Node: TAE0Z4VBP3 · Lean: `TAOCP.ThetaWith`, `TAOCP.S1_2_11.eq21`

*Explanation.* The equivalence is the definition of $\Theta$ as a conjunction. The second form uses one common $n_0$, the larger of the two. In Lean, `TAOCP.ThetaWith L M n₀ g f` is the conjunction of `TAOCP.BigOmegaWith L n₀ g f` and `TAOCP.BigOWith M n₀ g f` with a common $n_0$, and for $L > 0$ the bridge `TAOCP.ThetaWith.isTheta` gives `g =Θ[atTop] f`, which is `Asymptotics.IsTheta` of Mathlib.

*Example.* Take $g(n) = 3n^2 + 5n$ and $f(n) = n^2$. For $n \ge 1$: $3n^2 \le g(n) \le 8n^2$. So $g = \Theta(n^2)$ with $L = 3$, $M = 8$ and $n_0 = 1$. The ratio $g(n)/n^2 = 3 + 5/n$ falls from $8$ at $n = 1$ toward $3$. So $L = 3$ is the best lower constant, and for large $n_0$ the upper constant $M$ can be any number above $3$, but never $3$ itself.

*Proof.* If $g = O(f)$ with $(M, n_1)$ and $g = \Omega(f)$ with $(L, n_2)$, then for $n \ge \max(n_1, n_2)$ both $L|f| \le |g|$ and $|g| \le M|f|$ hold. Conversely the two bounds with a common $n_0$ give the two statements. $\square$

**Theorem C1.1.2.11.1.28 (the lower bound and the upper bound are dual, TAOCP exercise 1.2.11.1-13).** The statements $g = \Omega(f)$ and $f = O(g)$ are equivalent. As a consequence, $g = \Theta(f)$ holds exactly when both $g = O(f)$ and $f = O(g)$ hold.

Node: none · Lean: `TAOCP.S1_2_11.isOmega_iff`

*Explanation.* A lower bound on $g$ by $f$ is the same as an upper bound on $f$ by $g$. The constant changes from $L$ to $1/L$. The proof uses that the constants of the definitions are positive; if $L = 0$ were allowed, then each function would be $\Omega$ of every other function, and the equivalence would fail, for example for $g = n$ and $f = n^2$.

*Example.* For $g = n^2$ and $f = n$: $n^2 \ge 1 \cdot n$ for $n \ge 1$, so $g = \Omega(f)$ with $L = 1$. And $n \le 1 \cdot n^2$, so $f = O(g)$ with $M = 1$. For $g = n^2/4$ the constants are $L = 1/4$ in the first and $M = 4$ in the second.

*Proof.* If $|g(n)| \ge L|f(n)|$ for $n \ge n_0$ with $L > 0$, then $|f(n)| \le L^{-1}|g(n)|$, so $f = O(g)$ with $M = 1/L$. If $|f(n)| \le M|g(n)|$ with $M > 0$, then $|g(n)| \ge M^{-1}|f(n)|$, so $g = \Omega(f)$ with $L = 1/M$. The second sentence follows from the definition of $\Theta$. $\square$

### Algorithms and programs

Section 1.2.11.1 has no algorithm and no program. Each formula of it can be checked by machine with exact fractions for the polynomial parts, and with a 30-digit float for the gamma function and the logarithm. The numbers of this chapter were found in that way: the table of $H_n - \ln n - \gamma$, the partial sums of eqs. (16) and (17), and the values of $\sqrt[n]{n}$.

### The exercises

The table has the exercises of Section 1.2.11.1. The kind is the class of spec 06.3, and the indexer of S0 fixes it in the map.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 1.2.11.1-1 | 01 | HM | K3 | not yet stated | X1, 1.2.11.1-1 |
| 1.2.11.1-2 | 10 | ▶ M | K3 | not yet stated | X1, 1.2.11.1-2 |
| 1.2.11.1-3 | 15 | M | K4 | not yet stated | X1, 1.2.11.1-3 |
| 1.2.11.1-4 | 15 | ▶ M | K4 | not yet stated | X1, 1.2.11.1-4 |
| 1.2.11.1-5 | 20 | M | K2 | not yet stated | X1, 1.2.11.1-5 |
| 1.2.11.1-6 | 20 | ▶ M | K2 | not yet stated | X1, 1.2.11.1-6 |
| 1.2.11.1-7 | 15 | HM | K1 | not yet stated | X1, 1.2.11.1-7 |
| 1.2.11.1-8 | 20 | HM | K1 | not yet stated | X1, 1.2.11.1-8 |
| 1.2.11.1-9 | 20 | HM | K1 | not yet stated | X1, 1.2.11.1-9 |
| 1.2.11.1-10 | 22 | HM | K4 | not yet stated | X1, 1.2.11.1-10 |
| 1.2.11.1-11 | 11 | ▶ M | K1 | not yet stated | X1, 1.2.11.1-11 |
| 1.2.11.1-12 | 25 | HM | K1 | not yet stated | X1, 1.2.11.1-12 |
| 1.2.11.1-13 | 10 | ▶ M | K2 | not yet stated | X1, 1.2.11.1-13 |

The order to do them: start with 1.2.11.1-1 and 2, which test the meaning of $O$ as a set. Then do 1.2.11.1-3 and 4, which apply eqs. (6) to (10) and (12). Exercises 1.2.11.1-5 and 6 ask for a counterexample and for the error in an argument, and the constants of the definition decide both. Exercises 1.2.11.1-7 and 8 are the limits behind eq. (18), and exercise 1.2.11.1-11 is its proof. Exercises 1.2.11.1-9 and 10 extend eqs. (12) and (13) to an error that is itself an $O$. Exercise 1.2.11.1-12 proves the divergence that Theorem C1.1.2.11.1.21 shows by numbers. Exercise 1.2.11.1-13 is Theorem C1.1.2.11.1.28.

Check for exercise 1.2.11.1-4 with $a = 3$: the value of $n(\sqrt[n]{a} - 1)$ at $n = 10, 100, 1000$ agrees with $\ln a + (\ln a)^2/(2n) + (\ln a)^3/(6n^2)$, and the error times $n^3$ is $0.0607$, close to $(\ln a)^4/24$.

### Lean

The Lean code of tamnd/taocp-lean at main has the file `TAOCP/V1/S1_2_11.lean`, in the namespace `TAOCP.S1_2_11`, and the definitions in `TAOCP/Notation/BigO.lean`. The Node lines name the declarations. Where the Lean statement differs from the handbook, the Node line says "partial".

- `TAOCP.BigOWith`, `TAOCP.BigOmegaWith` and `TAOCP.ThetaWith` give the bounds with the constants written out. The bridges `TAOCP.BigOWith.isBigO`, `TAOCP.BigOmegaWith.isBigO` and `TAOCP.ThetaWith.isTheta` connect them to `=O[atTop]` and `=Θ[atTop]` of Mathlib.
- Eqs. (1) to (4) are `TAOCP.S1_2_11.eq1`, `eq2`, `eq3` and `eq4`, with the closed form `TAOCP.S1_2_11.sum_squares`. The polynomial rule is `TAOCP.S1_2_11.poly_isBigO`.
- Eqs. (5) to (10) are `TAOCP.S1_2_11.eq5` to `eq10`, and `TAOCP.S1_2_11.eq10_rev` is the reverse inclusion of eq. (10).
- Eqs. (11) to (14) are `TAOCP.S1_2_11.eq11` to `eq14`. Eqs. (12) and (13) also have the real forms `TAOCP.S1_2_11.eq12_real` and `eq13_real`. Eqs. (18) and (19) are `TAOCP.S1_2_11.eq18` and `eq19`.
- Eq. (20) is `TAOCP.S1_2_11.IsOmega`, the duality of $\Omega$ and $O$ is `TAOCP.S1_2_11.isOmega_iff`, and eq. (21) is `TAOCP.S1_2_11.eq21`.

The Lean statement differs from the handbook in two places. Eq. (1) states $H_n = \ln n + \gamma + O(1/n)$ only. The strict bounds $0 < H_n - \ln n - \gamma < 1/n$ are not stated. Eq. (14) states real $\alpha$ and real $z$ only.

Not yet stated: the Node lines that say "Lean: not yet stated", which include the asymptotic series with the coefficients $\sigma_k$ and $\tau_k$ and the results on the gamma function.

### Notes and history

The symbol $O$ comes from P. Bachmann, in the second volume of his *Analytische Zahlentheorie* (1894). E. Landau made it common in number theory in his *Handbuch der Lehre von der Verteilung der Primzahlen* (1909), where he added the symbol $o$. G. H. Hardy and J. E. Littlewood introduced $\Omega$ in 1914, and in that literature $\Omega$ means "not $o$", a weaker statement than the lower bound of the section. Knuth proposed the present meaning of $\Omega$ and the symbol $\Theta$ for computer science in "Big Omicron and big Omega and big Theta", SIGACT News 8, 2 (1976).

The series of eq. (16) is a case of the asymptotic series of H. Poincaré (1886): a series that need not converge, whose partial sums have the right error order. The coefficients $\sigma_k$ and $\tau_k$ are polynomials in $r$. Graham, Knuth and Patashnik, *Concrete Mathematics* (1989), Section 6.2, write them with the help of the Stirling polynomials, which are not the $\sigma_k$ of this chapter.

Eqs. (16) and (17) both expand a factorial power in ordinary powers, and both use the numbers of the first kind. The inverse expansion of Theorem C1.1.2.11.1.22, with the numbers of the second kind, is not in the section. A reader who mixes the two should note that the sign $(-1)^k$ belongs to the expansion of $n^{\underline{r}}$: for $r = 2$ the form $n^2 = n^{\underline{2}} - \left[{2 \atop 1}\right] n^{\underline{1}}$ would give $n^2 - 2n$ on the right.

The proofs of eqs. (16) and (17) in this chapter use the series of Stirling from Section 1.2.11.2. No result of Section 1.2.11.2 uses eq. (16) or (17), so there is no circle.

The project has no errata of Section 1.2.11.1 to report.
