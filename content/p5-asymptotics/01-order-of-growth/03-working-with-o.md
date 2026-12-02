---
title: Working with the O-notation
follows: "1.2.11.1"
sources: [Knu97, GKP94, dBr81, GrKn90]
reads_with: [GKP94:9.2, GKP94:9.3, dBr81:1, GrKn90:1.1]
requires: [P2, P5.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Working with the $O$-notation

### Statement

The notation is easy to misuse in a calculation, because it hides constants and a hidden constant can quietly depend on something it should not. A writer who uses $O$ in a sum, in an exponent or in a quotient must know which constants may depend on which quantities, and which rules hold with no change. The definition below makes the dependence explicit, and the rest of the section applies it: three small estimates make most calculations work, and they are enough to expand $(1 + 1/n)^n$ and $\sqrt{n^2 + n}$ to a stated order.

**Definition P5.1.54 (uniform $O$).** Let $f(n, k)$ and $g(n, k)$ be functions of an integer $n$ and of a parameter $k$ that runs through a set $K_n$ for each $n$. Write $f(n, k) = O(g(n, k))$ *uniformly* for $k \in K_n$ when there are constants $M$ and $n_0$, which do not depend on $k$, such that $|f(n, k)| \le M\,|g(n, k)|$ for all $n \ge n_0$ and all $k \in K_n$.

Lean: the project has no definition for the uniform $O$. A statement writes the quantifiers out: `∃ M n₀, ∀ n ≥ n₀, ∀ k ∈ K n, |f n k| ≤ M * |g n k|`.

**Example P5.1.55.** For $1 \le k \le n$, $k/n \le 1$, so $k/n = O(1)$ uniformly for $1 \le k \le n$, with the witness $(1, 1)$. For $1 \le k \le n$ the product $k(n - k)$ is $O(n^2)$ uniformly with the witness $(\frac14, 1)$, because $k(n - k) \le n^2/4$.

**Example P5.1.56.** A bound that holds for each fixed $k$ need not hold uniformly. The bound $k n = O(n)$ is true for each fixed $k$, with the witness $(k, 1)$. It is not true uniformly for $1 \le k \le n$: a uniform witness $(M, n_0)$ would give $k n \le M n$, that is $k \le M$, for all $k \le n$, which fails at $k = n > M$. The constant $M = k$ depends on $k$.

A uniform $O$ is what makes a sum of $O$-terms an $O$ of the sum.

**Proposition P5.1.57 (a sum of $O$-terms).** Let $g(n, k) \ge 0$. If $f(n, k) = O(g(n, k))$ uniformly for $1 \le k \le n$ with the witness $(M, n_0)$, then for $n \ge n_0$
$$\Bigl|\sum_{k=1}^{n} f(n, k)\Bigr| \le M \sum_{k=1}^{n} g(n, k).$$
So $\sum_{k=1}^{n} O(g(n, k)) = O\bigl(\sum_{k=1}^{n} g(n, k)\bigr)$ when the $O$-terms are uniform.

*Proof.* The only point is that one constant serves all $n$ terms. The triangle inequality gives $|\sum_k f(n, k)| \le \sum_k |f(n, k)| \le \sum_k M g(n, k)$, since $M$ is the same for every $k$. $\square$

**Example P5.1.58.** For $1 \le k \le n$, $k^2 + k \le 2k^2$, so $k^2 + k = O(k^2)$ uniformly with the witness $(2, 1)$. The proposition gives $\sum_{k=1}^{n} (k^2 + k) = O(\sum_{k \le n} k^2) = O(n^3)$. The exact value is $n(n+1)(n+2)/3$, which is $\frac13 n^3 + n^2 + \frac23 n$; at $n = 10$ it is $440$.

**Example P5.1.59.** Bounded errors add up linearly. Let $f(n, k) = k + \theta_k$ with $|\theta_k| \le 1$. Then $\sum_{k=1}^{n} (k + \theta_k) = \frac12 n^2 + \frac12 n + \sum \theta_k$ and $|\sum \theta_k| \le n$. So the sum is $\frac12 n^2 + O(n)$ with the witness $(\frac32, 1)$: $\frac12 n + n \le \frac32 n$.

**Example P5.1.60 (a false proof).** A frequent misuse of $O$ is an induction whose hypothesis forgets the constant. Claim: $n = O(1)$. "Proof by induction: $1 = O(1)$, and if $n = O(1)$ then $n + 1 = O(1) + 1 = O(1)$." The conclusion is false, since $n \le M$ fails for $n > M$. The error is in the induction step: each step uses the rule $O(1) + 1 = O(1)$, and each use hides a new witness, the new $M$ being the old $M$ plus $1$. After $n$ steps the constant is $n$. An induction proof of a statement with $O$ must carry the constant in the hypothesis, as in "$f(n) \le M\,g(n)$ with the same $M$ for all $n$", and the step must reproduce that $M$.

**Example P5.1.61 (the same error in a recurrence).** Let $T(1) = 0$ and $T(n) = 2T(\lfloor n/2 \rfloor) + n$. The "proof" of $T(n) \le c\,n$ by induction runs $T(n) \le 2c \lfloor n/2 \rfloor + n \le c n + n = O(n)$. The step ends with $(c + 1) n$, and not with $c n$, so the hypothesis is not reproduced. For $n = 2^j$ the recurrence gives $T(2^j) = j\, 2^j$: for $j = 1, 2, 3, 4, 5$ the values are $2, 8, 24, 64, 160$, and $T(n)/n = \lg n$ is unbounded. So $T(n) \ne O(n)$. For $n = 1000$, $T(1000) = 8608$.

With the pitfalls in view, the calculations can start. Three estimates with explicit constants replace a Taylor expansion with a remainder.

**Lemma P5.1.62 (three small estimates).** For all real $x$ with $|x| \le \frac12$:

1. $|e^x - 1 - x| \le x^2$ (this holds for $|x| \le 1$);
2. $|\ln(1 + x) - x| \le x^2$;
3. $\bigl|\frac{1}{1 + x} - 1 + x\bigr| \le 2 x^2$.

Also $|e^x - 1| \le 2|x|$ for $|x| \le 1$. The same inequalities hold for complex $x$ with $|x| \le \frac12$.

Lean: not yet stated; Mathlib has `Real.add_one_le_exp` and `Real.log_le_sub_one_of_pos` for the first-order bounds (proved in Mathlib), and the project states the series form as `TAOCP.S1_2_11.eq12` and `eq13`.

*Proof.* Each claim bounds the tail of a series by a geometric series. Claim 1: $|e^x - 1 - x| = |\sum_{k \ge 2} x^k/k!| \le x^2 \sum_{k \ge 2} |x|^{k-2}/k! \le x^2 \sum_{k \ge 2} 1/k! = x^2 (e - 2) \le x^2$ for $|x| \le 1$. For the last claim, $|e^x - 1| \le |x| \sum_{k \ge 1} |x|^{k-1}/k! \le |x| (e - 1) \le 2|x|$. Claim 2: $|\ln(1 + x) - x| = |\sum_{k \ge 2} (-1)^{k+1} x^k/k| \le \frac{x^2}{2} \sum_{j \ge 0} |x|^j = \frac{x^2}{2(1 - |x|)} \le x^2$ for $|x| \le \frac12$. Claim 3: $\frac{1}{1 + x} - 1 + x = \frac{x^2}{1 + x}$, and $|1 + x| \ge \frac12$. $\square$

**Example P5.1.63.** At $x = 0.1$: $e^{0.1} - 1.1 = 0.0051709$, below $x^2 = 0.01$; $\ln 1.1 - 0.1 = -0.0046898$, in absolute value below $0.01$; and $1/1.1 - 0.9 = 0.0090909 \le 0.02$. On the grid of step $0.005$, the three ratios $|\cdot|/x^2$ have the maxima $0.72$ (over $0 < |x| \le 1$), $0.77$ and $2$ (over $0 < |x| \le \frac12$), the last one reached at $x = -\frac12$.

**Example P5.1.64.** With $x = 3/n$ the third estimate applies only for $n \ge 6$, where $|x| \le \frac12$. An exact identity covers every $n \ge 1$: $\frac{1}{n + 3} = \frac1n - \frac{3}{n^2} + \frac{9}{n^2 (n + 3)}$, so $\frac{1}{n+3} = \frac1n - \frac{3}{n^2} + O(n^{-3})$ with the witness $(9, 1)$. At $n = 10$ the numbers are $0.0769231$ and $0.07$, with difference $0.00692 \le 9/1000$.

The lemma has consequences for the two situations that occur most often, a power with a growing exponent and a quotient.

**Proposition P5.1.65 (the exponent and the quotient).** Let $x_n$ be a sequence with $|x_n| \le M/n$ for $n \ge n_0$.

1. $e^{x_n} = 1 + O(1/n)$ and $\ln(1 + x_n) = O(1/n)$ for $n \ge \max(n_0, 2M)$.
2. $(1 + x_n)^n = O(1)$.
3. If $x_n = a/n + O(1/n^2)$ then $(1 + x_n)^n = e^{a}\bigl(1 + O(1/n)\bigr)$.
4. $\dfrac{1}{1 + x_n} = 1 - x_n + O(1/n^2)$.

*Proof.* Taking the logarithm turns the power into a product that the lemma controls. Take $n$ so large that $M/n \le \frac12$ and $M/n \le 1$. Claim 1 is the lemma: $|e^{x_n} - 1| \le 2|x_n| \le 2M/n$ and $|\ln(1 + x_n)| \le |x_n| + x_n^2 \le \frac32 |x_n|$. Claim 2: $(1 + x_n)^n = \exp(n \ln(1 + x_n))$ and $|n \ln(1 + x_n)| \le \frac32 M$, so $|(1 + x_n)^n| \le e^{3M/2}$. Claim 3: write $x_n = a/n + y_n$ with $|y_n| \le K/n^2$. Then $n \ln(1 + x_n) = n x_n + n\,O(x_n^2) = a + n y_n + O(1/n) = a + O(1/n)$, so the power is $e^{a + O(1/n)} = e^a (1 + O(1/n))$ by the last claim of the lemma. Claim 4 is the third estimate. $\square$

**Example P5.1.66.** Claim 3 with $a = 1$ and $x_n = 1/n$ gives the first correction to the limit of $(1 + 1/n)^n$. Then $(1 + 1/n)^n = e\,(1 + O(1/n))$. At $n = 100$ the exact value is $2.704814$ and $e = 2.718282$: the relative difference is $0.00495$, and $1/(2n) = 0.005$.

**Example P5.1.67.** Claim 2 shows only that $(1 + x_n)^n$ is bounded. It is not $1 + O(1/n)$, and it need not have a limit: with $x_n = (-1)^n/n$ the powers tend to $e$ for even $n$ and to $e^{-1}$ for odd $n$.

**Proposition P5.1.68 (the main term).** If $f = g + O(h)$ and $h = o(g)$, then $f \sim g$. The converse fails in this form: $f \sim g$ does not give $f = g + O(1)$.

*Proof.* The difference $f - g$ is $O(h)$, and $O(h)$ is $o(g)$ when $h = o(g)$, so $f - g = o(g)$. For the converse, take $f(n) = n + \sqrt{n}$ and $g(n) = n$. Then $f - g = \sqrt{n} = o(g)$, so $f \sim g$, and $f - g = O(1)$ is false. $\square$

**Example P5.1.69.** The proposition recovers two earlier equivalences. From $H_n = \ln n + O(1)$ (Section 1.2) and $1 = o(\ln n)$ it follows that $H_n \sim \ln n$. From $n^2 + O(n) \sim n^2$, $\binom{n}{2} \sim n^2/2$ again.

**Example P5.1.70.** The statement $f \sim g$ says nothing about the difference. Here $n + \sqrt{n} \sim n$, but the difference $\sqrt{n}$ is unbounded, so $n + \sqrt n = n + O(1)$ is false. At $n = 10^4$ the value of $n + \sqrt{n}$ is $10100$ and the relative difference from $n$ is $1\%$.

**Theorem P5.1.71 (two expansions).** For $n \ge 2$:

1. $\displaystyle \Bigl(1 + \frac1n\Bigr)^n = e - \frac{e}{2n} + O\!\left(\frac1{n^2}\right)$, and more exactly $\displaystyle \Bigl(1 + \frac1n\Bigr)^n = e\Bigl(1 - \frac1{2n} + \frac{11}{24 n^2} + O\!\left(\frac1{n^3}\right)\Bigr)$.
2. $\displaystyle \sqrt{n^2 + n} = n + \frac12 - \frac1{8n} + O\!\left(\frac1{n^2}\right)$.

*Proof.* The idea of item 1 is to expand the logarithm first and exponentiate afterwards; item 2 is the binomial series. Item 1. The series of the logarithm gives $n \ln(1 + 1/n) = 1 - \frac{1}{2n} + \frac{1}{3n^2} - \frac{1}{4n^3} + \cdots$. Write $n \ln(1 + 1/n) = 1 - \frac1{2n} + r_n$ with $r_n = \sum_{k \ge 3} (-1)^{k+1}/(k n^{k-1})$. Then $|r_n| \le \frac{1}{3n^2} \sum_{j \ge 0} n^{-j} \le \frac{2}{3n^2}$ for $n \ge 2$. So $(1 + 1/n)^n = e \cdot e^{u}$ with $u = -\frac1{2n} + r_n$. For $n \ge 2$, $|u| \le \frac{1}{2n} + \frac{1}{3n} = \frac{5}{6n} \le \frac{5}{12}$, so the first estimate of the lemma gives $e^u = 1 + u + O(u^2)$ with $u^2 \le \frac{25}{36 n^2}$. Hence $e^u = 1 - \frac1{2n} + r_n + O(n^{-2}) = 1 - \frac{1}{2n} + O(n^{-2})$, which is the first form with the witness $\bigl(e(\frac23 + \frac{25}{36}), 2\bigr)$. For the second form, expand more: $r_n = \frac1{3n^2} + O(n^{-3})$, and $u = -\frac1{2n} + \frac1{3n^2} + O(n^{-3})$. The exponential series gives $e^u = 1 + u + \frac{u^2}{2} + O(|u|^3)$ for $|u| \le 1$, in the same way as the first estimate of the lemma, and so $e^u = 1 - \frac{1}{2n} + \frac{1}{3n^2} + \frac{1}{8n^2} + O(n^{-3})$, where $\frac13 + \frac18 = \frac{11}{24}$.

Item 2. $\sqrt{n^2 + n} = n \sqrt{1 + x}$ with $x = 1/n \le \frac12$. The binomial series gives $\sqrt{1 + x} = 1 + \frac{x}{2} - \frac{x^2}{8} + \rho(x)$ with $|\rho(x)| \le \frac{x^3}{16} \cdot \frac{1}{1 - x}\le \frac{x^3}{8}$, because the later coefficients $\binom{1/2}{k}$ have absolute value at most $\binom{1/2}{3} = \frac1{16}$ for $k \ge 3$. Multiply by $n$: $\sqrt{n^2 + n} = n + \frac12 - \frac{1}{8n} + n \rho(1/n)$, and $|n \rho(1/n)| \le \frac{1}{8 n^2}$. $\square$

Lean: not yet stated.

**Example P5.1.72.** The table gives $v_n = (1 + 1/n)^n$ and the two remainders of Theorem P5.1.71 scaled by the next power of $n$, computed to $40$ digits:

| $n$ | $v_n$ | $(v_n - e + \frac{e}{2n})\,n^2/e$ | $(v_n - e(1 - \frac1{2n} + \frac{11}{24n^2}))\,n^3/e$ |
|---|---|---|---|
| 10 | 2.5937425 | 0.41845 | $-0.39881$ |
| 100 | 2.7048138 | 0.45400 | $-0.43329$ |
| 1000 | 2.7169239 | 0.45790 | $-0.43708$ |

The third column tends to $\frac{11}{24} = 0.45833$ and the fourth to $-\frac{7}{16} = -0.4375$, so each scaled remainder settles at the next coefficient. The coefficient of $n^{-3}$ in the expansion of $(1 + 1/n)^n$ is $-\frac{7e}{16}$.

**Example P5.1.73.** The same check for $v_n = \sqrt{n^2 + n}$: at $n = 10$ the value is $10.48808848$ and $n + \frac12 - \frac1{8n} = 10.4875$, and $(v_n - 10.4875) n^2 = 0.0588$. At $n = 100$ the same quantity is $0.06211$. It tends to $\frac1{16} = 0.0625$, which is the next coefficient of the series, and it stays under the bound $\frac18$.

**Example P5.1.74 (a substitution with a floor).** Let $m = \lfloor \sqrt{n} \rfloor$ and let $S(n) = \sum_{k=1}^{m} k^2 = \frac13 m^3 + \frac12 m^2 + \frac16 m$. Replacing $m$ by $\sqrt n$ gives $\frac13 n^{3/2}$ with an error $O(n)$; this is right, but the proof needs care: $\sqrt{n} - 1 < m \le \sqrt{n}$ gives $m^3 = n^{3/2} + O(n)$ with a constant that comes from $(\sqrt{n} - 1)^3 \ge n^{3/2} - 3n$. So $S(n) = \frac13 n^{3/2} + O(n)$. For $n = 1000$, $m = 31$, $S = 10416$ and $\frac13 n^{3/2} = 10540.93$, so the difference is $-124.9$, which is about $n/8$.

### Proof

Uniformity is a condition on the witness: it must not depend on the index of the sum, and a proof by induction must reproduce it at each step. The estimates $|e^x - 1 - x| \le x^2$ and $|\ln(1 + x) - x| \le x^2$ replace a Taylor expansion with a remainder, and they turn an expansion of $(1 + 1/n)^n$ into the series of $n \ln(1 + 1/n)$ followed by one exponential. Chapter 2 builds the full calculus of expansions on this plan.

### Examples

**Example P5.1.75 (further coefficients).** The method of the theorem, the series of the logarithm followed by the exponential series, continues to higher orders. In the variable $x = 1/n$, $(1 + x)^{1/x} = e - \frac{e x}{2} + \frac{11 e x^2}{24} - \frac{7 e x^3}{16} + \cdots$ and $(1 - x)^{1/x} = e^{-1}\bigl(1 - \frac{x}{2} - \frac{5x^2}{24} - \frac{5x^3}{48} - \cdots\bigr)$. The text proves only the first terms of the first series; the coefficients above follow in the same way.

**Example P5.1.76 (relative and absolute error).** An error that looks large in absolute terms can be small in relative terms. The statement $\sum_{k=1}^{n} k^2 = \frac13 n^3 + O(n^2)$ has a relative error $O(1/n)$. For $n = 10^3$ the exact sum is $333833500$ and $\frac13 n^3 = 333333333.3$, and the difference $500166.7$ is $0.15\%$ of the sum.

### Exercises

Exercises 1 and 2 ask for explicit constants, for the first small estimate and for an exact identity like that of Example P5.1.64. Exercises 3, 5 and 7 are expansions in the manner of Theorem P5.1.71, Exercise 6 asks for uniformity in a parameter, and Exercise 4 asks where an induction with $O$ goes wrong, as in Example P5.1.60. Exercise 8 returns to $\sim$ and exponentials; Exercises 9 and 10 sum terms with care about constants.

1. [M15] Prove $|e^x - 1| \le (e - 1)|x|$ for $|x| \le 1$, and use it to find a witness for $e^{1/n} = 1 + O(1/n)$.
2. [M20] Find a witness $(M, n_0)$ for $\frac{1}{n + 3} = \frac1n - \frac3{n^2} + \frac9{n^3} + O(n^{-4})$, and check it for $n = 1, \dots, 5000$ by computer.
3. [M22] Prove the expansion $\sqrt{n^2 + n} = n + \frac12 - \frac1{8n} + \frac{1}{16 n^2} + O(n^{-3})$ and test it at $n = 10$ and $n = 100$.
4. [M22] Find the error in the induction that proves $\sum_{k=1}^{n} k = O(n)$ by "$\sum_{k=1}^{n} k = \sum_{k=1}^{n-1} k + n = O(n - 1) + n = O(n)$".
5. [M24] Expand $(1 - 1/n)^n$ to the term $O(n^{-3})$ and find the three coefficients.
6. [M25] Show that $(1 + x/n)^n = e^x\bigl(1 - \frac{x^2}{2n} + O(n^{-2})\bigr)$ uniformly for $|x| \le X$, for each fixed $X$, and state how the witness depends on $X$.
7. [M25] Show that $n^{1/n} = 1 + \frac{\ln n}{n} + O\!\left(\frac{(\ln n)^2}{n^2}\right)$ and test it at $n = 1000$.
8. [M24] Show that $e^{n + \sqrt{n}} \ne O(e^n)$ although $n + \sqrt{n} \sim n$, and that $e^{n + O(1)} = \Theta(e^n)$.
9. [M26] Let $S(n) = \sum_{k=1}^{n} \bigl(k^2 + (-1)^k k\bigr)$. Show $S(n) = \frac13 n^3 + \frac12 n^2 + O(n)$ with a witness, and show that the $O(n)$ term is not $o(n)$.
10. [M28] Let $a_n = \sum_{k=1}^{n} \frac{1}{k(k+1)}$. Show $a_n = 1 - \frac{1}{n+1}$ and $a_n = 1 + O(1/n)$; then show that $\sum_{k=1}^{n} \frac{1}{k^2} = \frac{\pi^2}{6} + O(1/n)$, using the exact value $\zeta(2) = \pi^2/6$ and the bound $\sum_{k > n} 1/k^2 \le 1/n$.

### Lean

The uniform $O$ of this section has no definition in the project, and a statement in Lean writes the quantifiers out. The one-variable rules are proved. The three small estimates follow from the Taylor series of the exponential and the logarithm, which the project proves without explicit constants; the forms with the constant $1$ are not stated. The expansions of $(1 + 1/n)^n$ and $\sqrt{n^2 + n}$ are not stated either. A reader who wants to prove them can start from the first-order bounds for the exponential and the logarithm in Mathlib and from its rules for sums and products of $O$-terms.

### Notes and history

The warnings of this section are in TAOCP Section 1.2.11.1 next to eqs. 1.2.11.1(5) to (10), where the text explains that the $O$ of a formula is one-way and that a bound for a sum needs the constant to be the same for each term. The texts GKP94 Chapter 9 and dBr81 Chapter 1 warn against the same mistakes, and the false induction for $n = O(1)$ is the standard lesson on hidden constants. The recurrence $T(n) = 2T(\lfloor n/2 \rfloor) + n$ is the standard cost of a divide and conquer method, and the false proof of $T(n) = O(n)$ is a common error in the analysis of algorithms; Chapter 11 of this volume returns to the exact solution of such recurrences, which has a periodic term of the type that Mellin transforms explain.

The limit of $(1 + 1/n)^n$ is the classical definition of $e$, which Euler used in his *Introductio* of 1748, and the coefficients $\frac{11}{24}$ and $-\frac{7}{16}$ are a standard exercise. The method of this section, the logarithm first and the exponential next, is the one that dBr81 recommends for the expansion of a power with a variable exponent.
