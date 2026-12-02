---
title: The notation and its rules
follows: "1.2.11.1"
sources: [Knu97, GKP94, dBr81, GrKn90]
reads_with: [GKP94:9.1, GKP94:9.2, dBr81:1, GrKn90:1.1]
requires: [P2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The notation and its rules

### Statement

A cost such as $3n^2 + 5n + 2$ is dominated by $3n^2$ for large $n$, and the factor $3$ is often unimportant too. To say this exactly, with nothing hidden, each notation below is defined by an inequality with explicit constants. The functions have real or complex values and are defined for all integers $n \ge n_1$, for some $n_1$. A statement about "large $n$" means a statement that holds for all $n$ from some point on. The constants $M$, $L$ and $n_0$ are real numbers with $M > 0$, $L > 0$ and $n_0 \ge n_1$.

**Definition P5.1.1 (big oh).** Write $f(n) = O(g(n))$ when there are constants $M$ and $n_0$ such that $|f(n)| \le M\,|g(n)|$ for all $n \ge n_0$. The pair $(M, n_0)$ is a *witness* of the statement. A statement that has a witness has many: a larger $M$ and a larger $n_0$ give another witness.

Lean: Mathlib `Asymptotics.IsBigO`, written `f =O[Filter.atTop] g`, hides the witness. The project defines `TAOCP.BigOWith M n₀ f g` for the statement with an explicit witness, and `TAOCP.BigOWith.isBigO` gives the step to Mathlib (proved in tamnd/taocp-lean).

**Example P5.1.2.** Let $f(n) = 3n^2 + 5n + 2$. For $n \ge 1$, $n \le n^2$ and $1 \le n^2$, so $f(n) \le 3n^2 + 5n^2 + 2n^2 = 10 n^2$, and $f(n) = O(n^2)$ with the witness $(10, 1)$. A sharper witness is $(4, 6)$. The inequality $3n^2 + 5n + 2 \le 4n^2$ is $n^2 - 5n - 2 \ge 0$, which fails at $n = 5$ (the left side is $-2$) and holds at $n = 6$ (the left side is $4$), and it keeps holding for larger $n$ because $n^2 - 5n - 2$ increases for $n \ge 3$.

**Example P5.1.3.** The statement $n^2 = O(n^3)$ has the witness $(1, 1)$. The statement $n^3 = O(n^2)$ is false. A witness $(M, n_0)$ would give $n^3 \le M n^2$, that is $n \le M$, for all $n \ge n_0$, and this fails at $n = \max(n_0, \lceil M \rceil + 1)$.

The symbol $O$ bounds a function from above; a cost also needs a bound from below, and both together.

**Definition P5.1.4 ($\Omega$ and $\Theta$).** Write $f(n) = \Omega(g(n))$ when there are constants $L$ and $n_0$ such that $|f(n)| \ge L\,|g(n)|$ for all $n \ge n_0$. Write $f(n) = \Theta(g(n))$ when both $f(n) = O(g(n))$ and $f(n) = \Omega(g(n))$.

Lean: `TAOCP.BigOmegaWith` and `TAOCP.ThetaWith` carry the constants; `TAOCP.BigOmegaWith.isBigO` and `TAOCP.ThetaWith.isTheta` link them to `g =O[atTop] f` and to Mathlib `Asymptotics.IsTheta`, written `f =Θ[atTop] g` (proved in tamnd/taocp-lean). The equivalence of $\Theta$ with the pair of $O$ and $\Omega$ is `TAOCP.S1_2_11.eq21`.

**Example P5.1.5.** For $f(n) = 3n^2 + 5n + 2$, $f(n) \ge 3 n^2$ for $n \ge 1$, so $f(n) = \Omega(n^2)$ with $(L, n_0) = (3, 1)$. Together with the first example, $f(n) = \Theta(n^2)$.

**Example P5.1.6.** The function $n(2 + (-1)^n)$ is $3n$ for even $n$ and $n$ for odd $n$. So $n \le n(2 + (-1)^n) \le 3n$, and the function is $\Theta(n)$ with $L = 1$, $M = 3$, $n_0 = 1$. The ratio of the function to $n$ alternates between $3$ and $1$ and has no limit, so $\Theta$ is weaker than "the ratio tends to a constant" (Section 1.2).

Sometimes $\Theta$ says too little, because it ignores the constant factor. The next notation is stronger: it says that the ratio of two functions tends to $0$, or to $1$.

**Definition P5.1.7 (little oh and equivalence).** Write $f(n) = o(g(n))$ when for each $\varepsilon > 0$ there is an $n_0$ such that $|f(n)| \le \varepsilon\,|g(n)|$ for all $n \ge n_0$. Write $f(n) \sim g(n)$, read "$f$ is asymptotic to $g$", when $f(n) - g(n) = o(g(n))$.

Lean: Mathlib `Asymptotics.IsLittleO`, written `f =o[atTop] g`, and `Asymptotics.IsEquivalent`, written `f ~[atTop] g` (proved in Mathlib).

**Example P5.1.8.** $n = o(n^2)$: given $\varepsilon > 0$ take $n_0 \ge 1/\varepsilon$, so that $n = n^2/n \le \varepsilon n^2$ for $n \ge n_0$. Also $n^2 + n \sim n^2$, since $(n^2 + n) - n^2 = n = o(n^2)$.

**Example P5.1.9.** The two notations treat constants differently. $\frac{1}{n} \ne o\!\left(\frac{1}{n}\right)$, since $\varepsilon = \frac12$ fails for every $n$. Likewise $3n^2 + 5n + 2 \not\sim n^2$, but $3n^2 + 5n + 2 \sim 3n^2$. The factor $3$ matters for $\sim$ and does not matter for $O$.

The four relations are connected as follows.

**Proposition P5.1.10 (the four relations).** Let $f$ and $g$ be functions as above.

1. If $f = o(g)$ then $f = O(g)$ with a witness $(1, n_0)$.
2. If $f \sim g$ then $f = \Theta(g)$ and $g = \Theta(f)$.
3. If $f = \Theta(g)$ then $g = \Theta(f)$, and $f = \Omega(g)$ is the same as $g = O(f)$ when $f$ is never zero from some point on.

*Proof.* Each claim is the definition with a good choice of constants. Claim 1: take $\varepsilon = 1$ in the definition of $o$. Claim 2: write $f = g + r$ with $r = o(g)$. Take $\varepsilon = \frac12$: for $n \ge n_0$, $|r(n)| \le \frac12 |g(n)|$, so $\frac12 |g(n)| \le |f(n)| \le \frac32 |g(n)|$ by the triangle inequality. Then $f = \Theta(g)$ with $(L, M) = (\frac12, \frac32)$. Inverting the inequalities gives $|g(n)| \le 2|f(n)|$ and $|g(n)| \ge \frac23 |f(n)|$, so $g = \Theta(f)$. Claim 3: the inequalities $L|g| \le |f| \le M|g|$ read $\frac1M |f| \le |g| \le \frac1L |f|$, which is $g = \Theta(f)$. The last statement: $|f| \ge L|g|$ means $|g| \le \frac1L |f|$, and this is the definition of $g = O(f)$ with $M = 1/L$. $\square$

A practical difficulty remains. Writers put $O$ inside formulas, as in $n^2 + O(n)$, and that needs a meaning, because $O(n)$ is not a number.

**Definition P5.1.11 (the equation with $O$).** An expression such as $O(g(n))$ stands for an unnamed function $x(n)$ with $x(n) = O(g(n))$. A formula with $O$-terms on one side of an equation, such as $f(n) = h(n) + O(g(n))$, means: the function $f(n) - h(n)$ is $O(g(n))$. If both sides of an equation have $O$-terms, the meaning is: each function that the left side can stand for is a function that the right side can stand for. The equation is *one-way*. Read it from left to right, and never write it the other way.

**Example P5.1.12.** The equation $O(n) + O(n^2) = O(n^2)$ is true: if $|x(n)| \le M_1 n$ and $|y(n)| \le M_2 n^2$ for $n \ge n_0$, then $|x(n) + y(n)| \le (M_1 + M_2) n^2$ for $n \ge \max(n_0, 1)$. The reverse equation $O(n^2) = O(n) + O(n^2)$ is true in the same sense, but $O(n^2) = O(n)$ is false, while $O(n) = O(n^2)$ is true. So the sign "$=$" is not symmetric here.

**Example P5.1.13.** The equation $\sum_{k=1}^{n} k^2 = \frac13 n^3 + O(n^2)$ is true, and $\frac13 n^3 + O(n^2) = \sum_{k=1}^n k^2$ is not a statement that the convention allows. Two terms $O(n)$ in one formula can stand for two different functions, so $O(n) - O(n)$ is $O(n)$ and not $0$.

Now the rules by which $O$-terms are combined. Each is proved by naming a witness, and the proof is mostly a matter of keeping track of which constants may depend on which.

**Proposition P5.1.14 (the rules for $O$).** Let $f$, $g$ and $h$ be functions and let $c$ be a constant. Then

1. $f = O(f)$;
2. $c\,O(f) = O(f)$;
3. $O(f) + O(f) = O(f)$;
4. $O(f) + O(g) = O(|f| + |g|)$, and $O(f) + O(g) = O(g)$ when $f = O(g)$;
5. $O(O(f)) = O(f)$;
6. $O(f)\,O(g) = O(fg)$;
7. $O(fg) = f\,O(g)$, where the right side stands for the functions $f\,x$ with $x = O(g)$.

Lean: the rules 1, 2, 3, 5, 6 and 7 are `TAOCP.S1_2_11.eq5`, `eq6`, `eq7`, `eq8`, `eq9` and `eq10` (with `eq10_rev` for the other direction), all in tamnd/taocp-lean; Mathlib has `Asymptotics.IsBigO.add` and `Asymptotics.IsBigO.trans`.

*Proof.* The idea is that each rule fixes a witness, built from the witnesses of the parts. Rule 1: $(1, n_1)$. Rule 2: if $|x| \le M|f|$ from $n_0$ on then $|c x| \le |c| M |f|$, the witness $(|c|M, n_0)$ (use $1$ in place of $|c|M$ if $c = 0$). Rule 3: let $|x| \le M_1 |f|$ for $n \ge n_0$ and $|y| \le M_2 |f|$ for $n \ge n_0'$. For $n \ge \max(n_0, n_0')$ the triangle inequality gives $|x + y| \le (M_1 + M_2)|f|$. Rule 4: with $|x| \le M_1|f|$ and $|y| \le M_2 |g|$, $|x + y| \le \max(M_1, M_2)(|f| + |g|)$. If $|f| \le M_3 |g|$ from $n_0''$ on, then $|x + y| \le (M_1 M_3 + M_2)|g|$. Rule 5: let $x = O(y)$ with the witness $(M_1, n_0)$, and let $y$ be a function with $y = O(f)$ with the witness $(M_2, n_0')$. Then $|x| \le M_1 |y| \le M_1 M_2 |f|$ for $n \ge \max(n_0, n_0')$. Rule 6: $|x y| \le M_1 M_2 |f g|$ in the same way. Rule 7 needs a small argument, because it divides by $f$. First let $x = O(g)$. Then $|f x| = |f|\,|x| \le M |f g|$, so $f x = O(fg)$. Now let $z = O(fg)$ with the witness $(M, n_0)$. Define $x(n) = z(n)/f(n)$ when $f(n) \ne 0$ and $x(n) = 0$ when $f(n) = 0$. When $f(n) = 0$ the bound $|z(n)| \le M |f(n) g(n)|$ gives $z(n) = 0$, so $z = f x$ for $n \ge n_0$. When $f(n) \ne 0$, $|x(n)| = |z(n)|/|f(n)| \le M|g(n)|$. So $x = O(g)$ and $z = f x$. $\square$

**Example P5.1.15.** Use the rules to simplify $(n + O(1))(n + O(1))$. By rules 7, 6 and 4, the product is $n^2 + n\,O(1) + n\,O(1) + O(1)\,O(1) = n^2 + O(n) + O(n) + O(1) = n^2 + O(n)$. The last step uses rule 4 and $1 = O(n)$.

**Example P5.1.16.** The sum $\sum_{k=1}^{n} k^2 = \frac13 n^3 + \frac12 n^2 + \frac16 n$. For $n \ge 1$, the last two terms are at most $\frac12 n^2 + \frac16 n^2 = \frac23 n^2$ in size. So $\sum_{k=1}^n k^2 = \frac13 n^3 + O(n^2)$ with the witness $(\frac23, 1)$. At $n = 10$ the exact sum is $385$ and $n^3/3 = 333.33$; the difference $51.67$ is below $\frac23 \cdot 100 = 66.67$, as the witness says it must be.

**Proposition P5.1.17 (a polynomial).** Let $P(n) = a_0 + a_1 n + \cdots + a_m n^m$. Then $P(n) = O(n^m)$ with the witness $(|a_0| + |a_1| + \cdots + |a_m|, 1)$. If $a_m \ne 0$ then $P(n) = \Theta(n^m)$.

Lean: `TAOCP.S1_2_11.poly_isBigO` for the first claim (proved in tamnd/taocp-lean).

*Proof.* For the upper bound, every power is at most the top power once $n \ge 1$. For $n \ge 1$ and $0 \le j \le m$, $n^j \le n^m$. So $|P(n)| \le \sum_j |a_j| n^j \le (\sum_j |a_j|) n^m$. For the lower bound, the top term must beat all the others together, and it does because they are smaller by a power of $n$. Indeed $P(n)/n^m = a_m + a_{m-1}/n + \cdots + a_0/n^m \to a_m \ne 0$, so for large $n$, $|P(n)| \ge \frac12 |a_m| n^m$. More exactly: choose $n_0$ so that $\sum_{j<m} |a_j| n^{j - m} \le \frac12 |a_m|$ for $n \ge n_0$, which is possible because each term tends to $0$. Then $|P(n)| \ge |a_m| n^m - \sum_{j<m} |a_j| n^j \ge \frac12 |a_m| n^m$. $\square$

**Example P5.1.18.** For $P(n) = 3n^2 + 5n + 2$ the first claim gives the witness $(10, 1)$ of the first example. The recipe of the second claim wants the terms $5/n + 2/n^2$ to be at most half of $a_2 = 3$, that is $\frac32$. This holds once $n \ge 4$, since $5/4 + 2/16 = 1.375$. So $P(n) \ge \frac32 n^2$ for $n \ge 4$.

**Example P5.1.19.** The polynomial $P(n) = n^3 - 100 n^2$ is $\Theta(n^3)$, but the first claim gives only the witness $(101, 1)$. A better view: for $n \ge 200$, $100 n^2 \le \frac12 n^3$, so $\frac12 n^3 \le P(n) \le n^3$, the witness $(1, 200)$ for $O$ and $(\frac12, 200)$ for $\Omega$. The numbers show why a statement with $O$ alone says little about small $n$: at $n = 50$ the polynomial is negative.

The notation is also used for a variable that tends to a point and not to infinity, most often $z \to 0$ in a power series. The definition is the same inequality, with a small disc in place of a tail.

**Definition P5.1.20 (a variable near a point).** Let $f$ and $g$ be defined near $z = 0$ with real or complex values. Write $f(z) = O(g(z))$ as $z \to 0$ when there are constants $M$ and $r > 0$ such that $|f(z)| \le M\,|g(z)|$ for all $z$ with $|z| < r$. Write $f(z) = o(g(z))$ when for each $\varepsilon > 0$ there is an $r > 0$ with $|f(z)| \le \varepsilon |g(z)|$ for $|z| < r$.

Lean: `Asymptotics.IsBigO` with the filter `nhds 0`, written `f =O[𝓝 0] g` (proved in Mathlib); the project states eq. 1.2.11.1(11) with it as `TAOCP.S1_2_11.eq11`.

**Example P5.1.21.** $z^3 = O(z^2)$ near $0$ with the witness $(1, 1)$, since $|z|^3 \le |z|^2$ for $|z| < 1$. But $z^2 \ne O(z^3)$. Near $0$ the order of the powers is the reverse of the order at infinity: the larger power is the smaller function.

**Example P5.1.22.** $z^2 = o(z)$ near $0$: for $\varepsilon > 0$ take $r = \min(1, \varepsilon)$. The function $\sin z$ is not $o(z)$, and $\sin z \sim z$ near $0$.

The reason for this definition is the following theorem: a series that converges at a single point is, near $0$, a polynomial plus a remainder of known size, with an explicit constant.

**Theorem P5.1.23 (a series that converges at one point).** Let $\sum_{k \ge 0} a_k z_0^k$ converge for some $z_0 \ne 0$, and let $C$ be an upper bound for $|a_k z_0^k|$. Then for each $m \ge 0$ and each $z$ with $|z| \le |z_0|/2$, the series $g(z) = \sum_{k \ge 0} a_k z^k$ converges and
$$\Bigl| g(z) - \sum_{k=0}^{m} a_k z^k \Bigr| \le \frac{2C}{|z_0|^{m+1}}\,|z|^{m+1}.$$
So $g(z) = a_0 + a_1 z + \cdots + a_m z^m + O(z^{m+1})$ with the witness $\bigl(2C/|z_0|^{m+1},\ |z_0|/2\bigr)$.

Lean: `TAOCP.S1_2_11.eq11` (proved in tamnd/taocp-lean, without explicit constants).

*Proof.* The idea is to compare the tail with a geometric series. The terms of a convergent series tend to $0$, so they are bounded; let $C$ bound them. Put $q = |z|/|z_0| \le \frac12$. Then $|a_k z^k| = |a_k z_0^k| q^k \le C q^k$, so the series converges absolutely, and the tail is at most $C \sum_{k > m} q^k = C q^{m+1}/(1 - q) \le 2C q^{m+1}$. This is the claim, since $q^{m+1} = |z|^{m+1}/|z_0|^{m+1}$. $\square$

**Example P5.1.24.** The exponential series $\sum z^k/k!$ converges at $z_0 = 1$ with $C = 1$. So for $|z| \le \frac12$ the error of the partial sum with $m = 2$ obeys $|e^z - 1 - z - z^2/2| \le 2|z|^3$. In 2000 random complex points with $|z| \le \frac12$, the largest ratio $|e^z - 1 - z - z^2/2|/|z|^3$ is $0.19$, well inside the bound $2$. The ratio at $z = \frac12$ is $(e^{1/2} - \frac{13}{8})/\frac18 = 0.1898$.

**Example P5.1.25.** The series of $\ln(1 + z) = z - z^2/2 + z^3/3 - \cdots$ converges at $z_0 = 1$ with $C = 1$. So for $|z| \le \frac12$, $|\ln(1 + z) - z + z^2/2 - z^3/3| \le 2|z|^4$. In 2000 random points the largest ratio is $0.42$. At $z = 0.1$ the left side is $|0.0953101798 - 0.1 + 0.005 - 0.000333333| = 2.3 \cdot 10^{-5}$, and the bound is $2 \cdot 10^{-4}$.

### Proof

The proofs of this section are one line each once the witness is chosen. The skill is to choose a witness that works for all large $n$ at once, and to see which constants may depend on which quantities. In the rule for sums the witness is $(M_1 + M_2, \max(n_0, n_0'))$, and in the rule for products it is $(M_1 M_2, \max(n_0, n_0'))$. Rule 7 needs more, because the quotient $z/f$ must be defined where $f$ is zero, and the argument shows that a zero of $f$ forces a zero of $z$.

The one-way convention exists because $O(g)$ names a class of functions and not one function. A formula such as $f = O(g)$ reads "$f$ belongs to the class". The rules say that the classes are closed under sum, scaling, product and substitution, and the sign "$=$" between two classes means "is contained in".

### Examples

**Example P5.1.26 (the test of a witness by computer).** In exact integer arithmetic, $3n^2 + 5n + 2 \le 4n^2$ holds for every $n$ with $6 \le n < 10^6$ and fails for $1 \le n \le 5$, and the witness $(10, 1)$ works for every $n$ with $1 \le n < 10^6$. Only the algebra above proves the statements for all $n$.

**Example P5.1.27 (a cost formula).** A program does $f(n) = n(n+1)/2 + 4n + 7$ steps. Then $f(n) = \frac12 n^2 + \frac92 n + 7$. For $n \ge 1$, $7 \le 7n$, so $\frac92 n + 7 \le \frac{23}{2} n$. So $f(n) = \frac12 n^2 + O(n)$ with the witness $(\frac{23}{2}, 1)$. At $n = 100$ the exact value is $f(100) = 5050 + 407 = 5457$, and $\frac12 n^2 = 5000$, with a difference of $457 \le \frac{23}{2} \cdot 100 = 1150$.

### Exercises

Exercises 1 to 3 ask for witnesses and for transitivity, and test the definitions. Exercises 4 to 6 test the rules and the one-way convention, and Exercises 7 and 8 apply the notation to a sum and to a series. Exercise 9 asks whether $\sim$ survives exponentiation, a question that Section 1.2 takes up.

1. [10] Find a witness $(M, n_0)$ for $n^2 + 10 n = O(n^2)$ with $M = 2$, and for $n^2 + 10n = \Omega(n^2)$.
2. [M15] Show that $n \ln n = O(n^2)$ and that $n^2 \ne O(n \ln n)$. Use $\ln n \le n$.
3. [M18] Show that $f = O(g)$ and $g = O(h)$ give $f = O(h)$, and that $f = o(g)$ and $g = O(h)$ give $f = o(h)$.
4. [M20] Prove that $o(f) + o(f) = o(f)$ and that $o(f)\,O(g) = o(fg)$.
5. [M20] A reader writes $n^2 + O(n) = n^2 + O(n^2)$ and then $O(n^2) = O(n)$. Decide which step is correct.
6. [M22] Prove that $\sim$ is symmetric and transitive, and that $f \sim g$ and $f = O(h)$ give $g = O(h)$.
7. [M20] Find the witness $(M, n_0)$ in $\sum_{k=1}^n k^3 = \frac14 n^4 + O(n^3)$, with $\sum k^3 = n^2(n+1)^2/4$.
8. [HM25] Let $a_k = (-1)^k/(k+1)$. The series $\sum a_k z^k$ converges at $z_0 = 1$. Find $C$ and the witness for $m = 3$ in the theorem on a series that converges at one point, and test the bound at $z = 0.3$.
9. [M25] Show that $f(n) = n^2 + n$ and $g(n) = n^2$ satisfy $e^{f(n)} \ne O(e^{g(n)})$ although $f \sim g$. (Section 1.2 returns to this.)

### Lean

Lean states the definition of $O$ with explicit constants, for real sequences, and proves that a witness gives Mathlib's $O$ at infinity; the same holds for $\Omega$ and $\Theta$. The rules for sums, products and compositions are proved, and so are the polynomial bound and the expansion of a convergent series near $0$.

One fact of this section is not stated with its constants in Lean: the explicit constant $2C/|z_0|^{m+1}$ of the theorem on a series. The Lean statement gives only the existence of a constant. The handbook proves the explicit form above by hand; a reader who wants it in Lean can state it from the sum of a geometric series.

### Notes and history

The symbol $O$ comes from Paul Bachmann, who used it in his book on analytic number theory in 1894, and Edmund Landau made it common in the early twentieth century, together with $o$. This is why the name Landau symbols is also in use. TAOCP Section 1.2.11.1 introduces the notation for the sequence $n$ with the definition of eq. 1.2.11.1(1) to (4), the rules of eqs. 1.2.11.1(5) to (10), and the series bound of eq. 1.2.11.1(11). The Section also has the notation $\Omega$ and $\Theta$, which Knuth proposed in a note of 1976 to repair the habit of writing $O$ when one means a bound from both sides.

The one-way convention is the one that GKP94 and TAOCP use. The set-of-functions reading, with $O(g)$ as a set, is the reading of dBr81, and Chapter 1 of that book explains why a formula with $O$ on the left of an equation must be read from the weaker side to the stronger.
