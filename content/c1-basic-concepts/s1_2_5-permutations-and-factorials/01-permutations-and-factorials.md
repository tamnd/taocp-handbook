---
title: Permutations and factorials
follows: "1.2.5"
nodes: [1.2.5-def-permutation, TADVJN5M00, TA5084B8HM, TA2BNR00CJ, TAE960YGFQ, TA2HWE9VM8, TA2MWKDW86, TAX5X8WQPJ, TABMAWKDEM, TAV952E1A7, TA3MNK0ZC3, TATD2K1CQE, TAKJDAFN4G, TAXD28BRRQ, TAT6P5YAK2, TAN3FDZEVK, TAAPFX3WDA, TAZDRQAGCW, TAYMSEK4R4, TAHQZSJ0KG, TAEYMGYQSX, TA2Z3K9STM]
sources: []
reads_with: []
requires: [P1, P2, C1.1.2.1, C1.1.2.3, C1.1.2.4]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Permutations and factorials

### Overview

Section 1.2.5 of TAOCP counts the ways to put $n$ distinct objects in a row, and it names the answer $n!$. It builds the permutations of $n$ objects from those of $n - 1$ objects in two ways, and it states the first facts about $n!$: how large it is (Stirling's formula), which primes divide it and how often (Legendre's rule), and what $n!$ could mean when $n$ is not an integer. It uses the sum $1 + 2 + \cdots + n$ as a model of a function that has an easy extension. It then looks at two series of Stirling that fail or may succeed as definitions of $n!$, and at the limit of Euler that succeeds. From Euler's limit it takes the gamma function, the reflection formula and the contour integral of Hankel. It ends with the falling and rising powers $x^{\underline{k}}$ and $x^{\overline{k}}$, which the rest of the book uses all the time. The section uses the product and sum notation of Section 1.2.3 and the floor function of Section 1.2.4. It uses the exponential function and the number $e$ of Section 1.2.2. Its proofs of Stirling's formula and of the series (11) and (12) need the binomial coefficients of Section 1.2.6, and this chapter says where.

### The ideas

**To count orders, choose the places one at a time.** There are $n$ choices for the first place, $n - 1$ for the second, and so on. The count does not depend on which objects stand in the earlier places, only on how many are left. This is why the count is a product $n(n-1)(n-2)\cdots$, and why it is $0$ when you try to fill more places than you have objects.

**A construction by induction is a proof of a count.** If each order of $n - 1$ objects gives exactly $n$ orders of $n$ objects, and each order of $n$ objects comes from exactly one order of $n - 1$ objects, then the count of $n$ objects is $n$ times the count of $n - 1$. The section gives two such constructions: insert the largest object in one of $n$ places, or add a new last element and rename. They give the same count but different lists, and different programs use different lists.

**Rapid growth is the main property of $n!$.** The number $10! = 3\,628\,800$ is about where a search over all orders stops being practical. Stirling's formula says how fast the growth is: $n!$ is close to $\sqrt{2\pi n}\,(n/e)^n$, and the relative error is about $1/(12n)$.

**The prime factors of $n!$ come from counting multiples.** A prime $p$ divides $n!$ once for each multiple of $p$ in $\{1, \ldots, n\}$, one more time for each multiple of $p^2$, and so on. This is Legendre's rule, eq. (8).

**An easy rule can fail to extend.** The value $(1/2)!$ has no meaning from the product (4). The sum $n? = 1 + 2 + \cdots + n$ shows the problem on a small case: the formula $n(n+1)/2$ extends the sum to every real $n$, but the extension is a choice, because many functions agree with a sum on the integers. For $n!$ the choice must keep the rule $n! = n \cdot (n-1)!$ and must be smooth in a sense that the section makes precise only by examples. The extension that works is Euler's limit (13), which defines the gamma function.

**Falling and rising powers are the products that counting gives.** The count $n(n-1)\cdots(n-k+1)$ of eq. (2) is a falling power, and it is a polynomial in $n$ for each fixed $k$. Its twin with plus signs is the rising power. Section 1.2.6 and later sections write sums and series in these powers, because they behave under differences as ordinary powers behave under derivatives.

C1 does some things in a different order from the book. It proves the count of $k$-permutations first by the product rule, then by induction, and it proves Stirling's formula in full with two monotone sequences and Wallis's product, a route that differs from the proof of Section 1.2.11.2. It proves Stirling's series (11) by counting permutations that move exactly $k$ elements, which the book defers to Section 1.2.6. It proves the reflection formula (16) and Hankel's integral (17) from the product (15), so that the reader sees one thread from (13) to (17).

### Definitions, results and proofs

**Definition C1.1.2.5.1 (a permutation and a $k$-permutation, TAOCP Section 1.2.5).** Put $n$ distinct objects in a row, each of them once: the row is a *permutation* of the $n$ objects. For $0 \le k \le n$, a *$k$-permutation* of the $n$ objects is an arrangement in a row of $k$ of them, chosen from the $n$. A permutation of $n$ objects is an $n$-permutation.

Node: 1.2.5-def-permutation · Lean: `Equiv.Perm`, from Mathlib

*Explanation.* Order matters and no object is used twice. The objects can be letters, numbers or anything else, and only their number counts. Two arrangements are the same if each place holds the same object. In Lean, a permutation of a type `α` is an element of `Equiv.Perm α`, a bijection of `α` with itself, and a list of the objects in a row corresponds to the values of this bijection on $1, \ldots, n$. A $k$-permutation corresponds to an injective function from $\{1, \ldots, k\}$ to the set of objects, a term of `Fin k ↪ α`, from Mathlib. The two views are the same, since the row $a_1 a_2 \cdots a_n$ is the function $i \mapsto a_i$.

*Example.* The set $\{a, b, c, d\}$ has $24$ permutations. Its $2$-permutations are $ab, ac, ad, ba, bc, bd, ca, cb, cd, da, db, dc$, which are $12$ in all. The set $\{1, 2, 3\}$ has one $0$-permutation, the empty row. The set $\{a, b\}$ has no $3$-permutation, since a row of three distinct objects needs three objects.

**Example C1.1.2.5.2 (the six orders of three letters, TAOCP eq. 1.2.5(1)).** The permutations of $\{a, b, c\}$ are $abc, acb, bac, bca, cab, cba$.

Node: TADVJN5M00 · Lean: `TAOCP.S1_2_5.eq1`

*Explanation.* The list is the whole set, in the order of the alphabet. It has six terms. A reader can see why: $a$, $b$ or $c$ leads, and the other two letters can follow in two orders. The list is the smallest case where the structure of the count shows. For $n = 2$ the two orders $ab$ and $ba$ do not tell much, and for $n = 4$ the list has $24$ terms and it is easy to lose one.

*Example.* The six rows, sorted as in the alphabet, are the six outputs of the Python call `itertools.permutations('abc')`. The same call on four letters gives $24$ rows, of which six start with $a$, six with $b$, six with $c$ and six with $d$. This is the first sign of the count $n \cdot (n-1)!$.

**Theorem C1.1.2.5.3 (the number of $k$-permutations, TAOCP eq. 1.2.5(2)).** Let $p_{nk}$ be the number of $k$-permutations of $n$ objects. For each $k \ge 0$ the count is the product below. For $k = n$ it counts the permutations of $n$ objects, and for $k > n$ the product is $0$, which is also the right count:
$$p_{nk} = n(n-1)\cdots(n-k+1) = \prod_{j=0}^{k-1}(n - j).$$

Node: TA5084B8HM · Lean: `TAOCP.S1_2_5.eq2`, `TAOCP.S1_2_5.card_perm`

*Explanation.* A $k$-permutation is made place by place. The first place gets any of the $n$ objects. The second place gets any object that is not in the first, so $n - 1$ are left. After $j$ places are full, $n - j$ objects are left for the next place. The count of the choices is the product of these numbers. The formula is a polynomial of degree $k$ in $n$, and Section 1.2.5 gives this polynomial a name in eq. (18). In Lean, `Nat.descFactorial n k` is this product, and for `k > n` it is $0$ since a factor $n - j$ is $0$ for $j = n$. Mathlib states the count of injective functions as `Fintype.card_embedding_eq`, and the count of permutations as `Fintype.card_perm`.

*Example.* A club has $5$ members and wants a chair, a secretary and a treasurer, all different. The number of ways is $p_{5,3} = 5 \cdot 4 \cdot 3 = 60$. A computer check with `math.perm(5, 3)` gives $60$. For all five members in a row, $p_{5,5} = 120$. For $k = 7 > n = 5$ the product has the factor $5 - 5 = 0$ and the count is $0$.

*Proof.* The proof is by induction on $k$, for fixed $n$. For $k = 0$ there is exactly one $0$-permutation, the empty row, and the product with no factor is $1$. Suppose that $p_{n,k} = \prod_{j=0}^{k-1}(n - j)$ for some $k$ with $k < n$. Each $(k+1)$-permutation is a $k$-permutation (its first $k$ places) followed by one more object that is not among those $k$. For each $k$-permutation there are exactly $n - k$ such objects. So the map that cuts off the last place sends the set of $(k+1)$-permutations onto the set of $k$-permutations, and each $k$-permutation has exactly $n - k$ preimages. Then $p_{n,k+1} = (n - k)\,p_{n,k} = \prod_{j=0}^{k}(n - j)$. For $k \ge n$ the same argument holds if the number of objects that are left is read as $\max(n - k, 0)$, and the product has the factor $0$ from $j = n$ on. $\square$

**Example C1.1.2.5.4 (the six orders of three numbers, and two ways to go up one size, TAOCP eq. 1.2.5(3)).** The permutations of $\{1, 2, 3\}$ are $123, 132, 213, 231, 312, 321$. There are two methods that build the permutations of $\{1, \ldots, n\}$ from those of $\{1, \ldots, n-1\}$.

Node: TA2BNR00CJ · Lean: `TAOCP.S1_2_5.eq3`, `TAOCP.S1_2_5.card_perm_succ`

*Explanation.* The relabeling to numbers is only to make the constructions work with order. The two methods make $n$ new permutations from each old one.

*Method 1 (insert the largest).* From $a_1 \cdots a_{n-1}$, insert the number $n$ in each of the $n$ places: before $a_1$, between two neighbors, or after $a_{n-1}$. *Method 2 (add a last element and rename).* From $a_1 \cdots a_{n-1}$ and a number $k$ with $1 \le k \le n$, add $1$ to each $a_j$ that is at least $k$, and put $k$ at the right end. The first step makes a permutation of $\{1, \ldots, n\} \setminus \{k\}$ and the last step fills the gap. The pseudocode of the two methods is as follows.

```text
Method1(a, n):                          -- a is a permutation of 1..n-1
  for i := 0 to n-1:
    yield a[1..i] ++ [n] ++ a[i+1..n-1]

Method2(a, n):
  for k := 1 to n:
    b := [ (x >= k ? x+1 : x) for x in a ]
    yield b ++ [k]
```

*A worked run.* Take $a = 3\,1\,2$ and $n = 4$.

| $i$ or $k$ | Method 1 result | Method 2 result |
|---|---|---|
| 0 or 1 | $4\,3\,1\,2$ | $4\,2\,3\,1$ |
| 1 or 2 | $3\,4\,1\,2$ | $4\,1\,3\,2$ |
| 2 or 3 | $3\,1\,4\,2$ | $4\,1\,2\,3$ |
| 3 or 4 | $3\,1\,2\,4$ | $3\,1\,2\,4$ |

Each method gives four permutations of $\{1, 2, 3, 4\}$. The list of Method 2 for $k = 2$: the numbers $3, 1, 2$ with $x \ge 2$ raised by $1$ become $4, 1, 3$, and then $2$ is added at the end: $4\,1\,3\,2$.

*Why each method gives every permutation once.* Take a permutation $b$ of $\{1, \ldots, n\}$. In Method 1, $b$ comes from the permutation that is $b$ with the entry $n$ removed, and from no other. The place of $n$ in $b$ tells which of the $n$ insertions made it. In Method 2, $b$ comes from the permutation made of $b_1 \cdots b_{n-1}$ with each entry larger than $b_n$ lowered by $1$, together with $k = b_n$. Both inverse maps are well defined, so each method is a bijection from {permutations of $n - 1$} $\times$ {$n$ choices} onto {permutations of $n$}. Hence the count satisfies $p_n = n\,p_{n-1}$. $\square$

*Example.* With $n = 3$ and the single permutation $1\,2$ of two numbers, Method 1 gives $3\,1\,2,\ 1\,3\,2,\ 1\,2\,3$ and Method 2 gives $2\,3\,1,\ 1\,3\,2,\ 1\,2\,3$. Do the same for $2\,1$ and the six rows of the list above appear, with no repetition.

**Definition C1.1.2.5.5 (the factorial, TAOCP eq. 1.2.5(4)).** For a positive integer $n$,
$$n! = 1 \cdot 2 \cdots n = \prod_{k=1}^{n} k.$$

Node: TAE960YGFQ · Lean: `TAOCP.S1_2_5.eq4`

*Explanation.* The number $n!$, read "$n$ factorial", counts the orders of $n$ objects, so it equals $p_{nn}$. The two products $n(n-1)\cdots 1$ and $1 \cdot 2 \cdots n$ are the same by the commutative law of multiplication. In Lean, `Nat.factorial n`, written `n !`, is defined by `0! = 1` and `(n+1)! = (n+1) * n!`. The product form of eq. (4) is a theorem there (`Finset.prod_range_add_one_eq_factorial`).

*Example.* The first values are $1! = 1$, $2! = 2$, $3! = 6$, $4! = 24$, $5! = 120$, $6! = 720$, $7! = 5040$, $8! = 40320$, $9! = 362880$, $10! = 3\,628\,800$. The number $100!$ has $158$ decimal digits and begins with the digits $9332$.

*Proof of the digit count.* The number of decimal digits of $N \ge 1$ is $\lfloor \log_{10} N \rfloor + 1$. A sum of logarithms gives $\log_{10} 100! = \sum_{k=1}^{100}\log_{10} k = 157.9700\ldots$, so the number $100!$ has $157 + 1 = 158$ digits. The leading digits come from the fractional part: $10^{0.9700\ldots} = 9.3326\ldots$. $\square$

**Definition C1.1.2.5.6 (the factorial of zero, TAOCP eq. 1.2.5(5)).** $0! = 1$.

Node: TA2HWE9VM8 · Lean: `TAOCP.S1_2_5.eq5`

*Explanation.* The product of zero factors is $1$ by the convention for empty products (Section 1.2.3). The convention is also the right count: a set with no objects has exactly one arrangement, the empty row. The value $0! = 1$ keeps the formula $n! = (n-1)!\,n$ true for $n = 1$, and the formula of eq. (21), $x^{\underline{k}} = x!/(x-k)!$, true for $k = x$. The same convention gives $\binom{n}{0} = 1$ in Section 1.2.6.

*Example.* For $n = 3$ and $k = 3$, $p_{3,3} = 3!/(3 - 3)! = 6/0! = 6$. If $0!$ were $0$ the formula would break, and if it were any number other than $1$ the count would be wrong.

**Theorem C1.1.2.5.7 (the recursion of the factorial, TAOCP eq. 1.2.5(6)).** For each positive integer $n$,
$$n! = (n-1)!\,n.$$

Node: TA2MWKDW86 · Lean: `TAOCP.S1_2_5.eq6`

*Explanation.* This is the rule behind both methods of building permutations: each permutation of $n - 1$ objects makes $n$ permutations of $n$ objects. It is also the single rule that, with $0! = 1$, fixes the factorials of all nonnegative integers. Later in the section the same rule, $\Gamma(x+1) = x\,\Gamma(x)$ of eq. (14), is the one that the extension to real numbers must keep. In Lean it is `Nat.factorial_succ n : (n + 1)! = (n + 1) * n !`, with the index shifted by one.

*Example.* $6! = 5! \cdot 6 = 120 \cdot 6 = 720$ and $10! = 9! \cdot 10 = 362\,880 \cdot 10 = 3\,628\,800$.

*Proof.* For $n = 1$ the claim is $1! = 0! \cdot 1$, which is $1 = 1$ by eq. (5). For $n \ge 2$, split off the last factor of the product (4): $n! = \left(\prod_{k=1}^{n-1} k\right) \cdot n = (n-1)!\,n$. $\square$

**Theorem C1.1.2.5.8 (Stirling's approximation, TAOCP eq. 1.2.5(7)).** For each $n \ge 1$,
$$1 < \frac{n!}{\sqrt{2\pi n}\,(n/e)^n} < e^{1/(12n)}.$$

Node: TAX5X8WQPJ · Lean: `TAOCP.S1_2_5.eq7` (partial)

*Explanation.* The bound says that the ratio of $n!$ to $\sqrt{2\pi n}\,(n/e)^n$ tends to $1$ as $n \to \infty$. This limit is the meaning of the sign $\approx$ in the formula $n! \approx \sqrt{2\pi n}\,(n/e)^n$ of eq. (7). The formula says that $n!$ is about $\sqrt{2\pi n}$ times $(n/e)^n$. The factor $(n/e)^n$ is the main growth. The factor $\sqrt{2\pi n}$ is a correction of lower order. The sharper bound shows that the ratio exceeds $1$ by less than $e^{1/(12n)} - 1$, which is a little more than $1/(12n)$: the bound is $8.7\%$ for $n = 1$ and $0.42\%$ for $n = 20$, and the true excess is $8.4\%$ and $0.42\%$. In practice the formula is used in the form $\ln n! = n \ln n - n + \tfrac12 \ln(2\pi n) + O(1/n)$, which turns a product into a sum that can be added. The book proves (7) in Section 1.2.11.2 and gives a cruder bound in exercise 24. In Lean, Mathlib has the statement as a limit: `Stirling.stirlingSeq n` is $n!/(\sqrt{2n}\,(n/e)^n)$ and `Stirling.tendsto_stirlingSeq_sqrt_pi` says that it tends to $\sqrt\pi$, which is the same claim, since $\sqrt{2n}\sqrt\pi = \sqrt{2\pi n}$.

*Example.* The table compares $n!$ with the formula.

| $n$ | $n!$ | $\sqrt{2\pi n}(n/e)^n$ | ratio $n!/\text{formula}$ | $1 + 1/(12n)$ |
|---|---|---|---|---|
| 5 | 120 | 118.019 | 1.01678 | 1.01667 |
| 6 | 720 | 710.078 | 1.01397 | 1.01389 |
| 10 | 3628800 | 3598695.619 | 1.00837 | 1.00833 |
| 20 | 2432902008176640000 | $2.42279 \times 10^{18}$ | 1.00418 | 1.00417 |

For $n = 6$ the formula gives $710.08$ against $6! = 720$, so it is low by about $1.4\%$. The last two columns show that the ratio is close to $1 + 1/(12n)$, and the proof below gives the bound.

*Proof.* The plan has three parts: the sequence $s_n = n!\,e^n / n^{n+1/2}$ has a limit $C > 0$ with $C < s_n < C\,e^{1/(12n)}$, and $C = \sqrt{2\pi}$ by Wallis's product. This proof is not the proof of Section 1.2.11.2.

*Part 1: the sequence decreases.* From $s_n = n!\,e^n/n^{n+1/2}$,
$$\frac{s_n}{s_{n+1}} = \frac{n!\,e^n (n+1)^{n+3/2}}{(n+1)!\,e^{n+1}\,n^{n+1/2}} = \frac{1}{e}\left(\frac{n+1}{n}\right)^{n+1/2}.$$
So $\ln(s_n/s_{n+1}) = (n + \tfrac12)\ln\frac{n+1}{n} - 1$. Put $t = 1/(2n+1)$. Then $\frac{n+1}{n} = \frac{1+t}{1-t}$ and $n + \tfrac12 = \frac{1}{2t}$. The series $\ln\frac{1+t}{1-t} = 2\left(t + \frac{t^3}{3} + \frac{t^5}{5} + \cdots\right)$ holds for $|t| < 1$, so
$$\ln\frac{s_n}{s_{n+1}} = \frac{t^2}{3} + \frac{t^4}{5} + \frac{t^6}{7} + \cdots.$$
All terms are positive, so $s_n > s_{n+1}$. Also each term is at most the term of $\frac13(t^2 + t^4 + \cdots)$, so
$$0 < \ln\frac{s_n}{s_{n+1}} < \frac{t^2}{3(1 - t^2)} = \frac{1}{3((2n+1)^2 - 1)} = \frac{1}{12\,n(n+1)} = \frac{1}{12}\left(\frac1n - \frac1{n+1}\right).$$

*Part 2: the limit exists.* The sequence $s_n$ decreases. The sequence $u_n = s_n e^{-1/(12n)}$ increases, since $\ln(u_{n+1}/u_n) = \ln(s_{n+1}/s_n) + \frac1{12n} - \frac1{12(n+1)} > 0$ by the bound of Part 1. Then $u_1 \le u_n \le s_n \le s_1 = e$, so $s_n$ is bounded below by $u_1 = e^{11/12} > 0$. A decreasing sequence that is bounded below has a limit $C \ge e^{11/12} > 0$. The limit of $u_n$ is also $C$, because $e^{-1/(12n)} \to 1$. Since $s_n$ decreases strictly to $C$, each $s_n > C$. Since $u_n$ increases strictly to $C$, each $u_n < C$, that is $s_n < C\,e^{1/(12n)}$.

*Part 3: the value of $C$.* Let $I_m = \int_0^{\pi/2} \sin^m x\,dx$. Integration by parts gives $I_{m+2} = \frac{m+1}{m+2} I_m$, with $I_0 = \pi/2$ and $I_1 = 1$. So $I_{2n} = \frac{\pi}{2}\cdot\frac{(2n-1)(2n-3)\cdots 1}{2n(2n-2)\cdots 2} = \frac{\pi}{2}\binom{2n}{n}4^{-n}$ and $I_{2n+1} = \frac{2n(2n-2)\cdots 2}{(2n+1)(2n-1)\cdots 3} = \frac{4^n}{(2n+1)\binom{2n}{n}}$. Since $0 \le \sin x \le 1$, the sequence $I_m$ decreases, so $I_{2n+1} \le I_{2n} \le I_{2n-1} = \frac{2n+1}{2n} I_{2n+1}$. Thus $I_{2n}/I_{2n+1} \to 1$, which says
$$\frac{\pi}{2}\,\frac{(2n+1)\binom{2n}{n}^2}{16^n} \to 1, \qquad\text{so}\qquad \binom{2n}{n} \sim \frac{4^n}{\sqrt{\pi n}}.$$
Now $\binom{2n}{n} = \frac{(2n)!}{(n!)^2}$, and in terms of $s_n$ this is $\frac{s_{2n}}{s_n^2}\cdot\frac{2^{2n+1/2}}{\sqrt n}$ (because $(2n)^{2n+1/2} = 2^{2n+1/2} n^{2n+1/2}$ and $(n^{n+1/2})^2 = n^{2n+1}$, and the powers of $e$ cancel). Let $n \to \infty$: $s_{2n}/s_n^2 \to 1/C$, so $\binom{2n}{n}\sqrt n/4^n \to \sqrt2/C$. Comparing with the first limit, $\sqrt2/C = 1/\sqrt\pi$, so $C = \sqrt{2\pi}$. $\square$

*The strict form.* With $C = \sqrt{2\pi}$, the bound $C < s_n < Ce^{1/(12n)}$ is the claim $1 < n!/(\sqrt{2\pi n}(n/e)^n) < e^{1/(12n)}$. The ratio to the formula is always greater than $1$, as the table shows.

**Theorem C1.1.2.5.9 (the exponent of a prime in $n!$, Legendre's rule, TAOCP eq. 1.2.5(8)).** Let $p$ be a prime and $n \ge 0$. The largest $\mu$ with $p^\mu \mid n!$ is
$$\mu = \left\lfloor \frac{n}{p} \right\rfloor + \left\lfloor \frac{n}{p^2} \right\rfloor + \left\lfloor \frac{n}{p^3} \right\rfloor + \cdots = \sum_{k \ge 1}\left\lfloor \frac{n}{p^k} \right\rfloor.$$

Node: TABMAWKDEM · Lean: `TAOCP.S1_2_5.eq8`, `TAOCP.S1_2_5.eq8_padic`

*Explanation.* The sum is written as an infinite sum, but it has finitely many nonzero terms, since $\lfloor n/p^k \rfloor = 0$ as soon as $p^k > n$. Each term can come from the one before it by an integer division, since $\lfloor n/p^{k+1} \rfloor = \lfloor \lfloor n/p^k \rfloor / p \rfloor$ (Section 1.2.4). This gives a fast way to find $\mu$: divide $n$ by $p$, throw away the remainder, add the quotient to a sum, and repeat with the quotient. Mathlib states the rule as `Nat.Prime.emultiplicity_factorial`, with the sum on a finite range `Finset.Ico 1 b` for any $b$ larger than $\log_p n$.

*Example.* For $n = 100$ and $p = 5$: $\lfloor 100/5 \rfloor = 20$, $\lfloor 20/5 \rfloor = 4$, and $\lfloor 4/5 \rfloor = 0$, so $\mu = 24$. That is why $100!$ ends in exactly $24$ zeros: $\mu_2 = 50 + 25 + 12 + 6 + 3 + 1 = 97 \ge 24$, so there are $24$ pairs $2 \cdot 5$. For $n = 25$ all the exponents are

| $p$ | 2 | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 |
|---|---|---|---|---|---|---|---|---|---|
| $\mu$ | 22 | 10 | 6 | 3 | 2 | 1 | 1 | 1 | 1 |

so $25! = 2^{22}\,3^{10}\,5^6\,7^3\,11^2\,13\cdot 17\cdot 19\cdot 23$. A run of a short program confirms the product.

*Proof.* Fix $k \ge 1$. The number of $m \in \{1, \ldots, n\}$ that are multiples of $p^k$ is $\lfloor n/p^k \rfloor$. Let $v(m)$ be the exponent of $p$ in $m$, that is the largest $j$ with $p^j \mid m$. Then $m$ is a multiple of $p^k$ exactly when $k \le v(m)$, so $m$ is counted in the term $k$ of the sum for each $k$ from $1$ to $v(m)$, and in no other term. Hence $m$ is counted $v(m)$ times in all, and
$$\sum_{k \ge 1}\left\lfloor \frac{n}{p^k}\right\rfloor = \sum_{m=1}^{n} v(m).$$
The exponent of $p$ in the product $n! = \prod_{m=1}^n m$ is the sum of the exponents of $p$ in the factors, which is $\sum_{m=1}^n v(m)$. For the shortcut, let $x = n/p^k$. For an integer $r$, $r \le x/p$ is equivalent to $rp \le x$, and since $rp$ is an integer this is equivalent to $rp \le \lfloor x \rfloor$, that is $r \le \lfloor x \rfloor/p$. So $\lfloor x/p \rfloor = \lfloor \lfloor x \rfloor / p \rfloor$, which is the claim. $\square$

*A closed form with the digits of $n$.* If $n = a_k p^k + \cdots + a_1 p + a_0$ with $0 \le a_i < p$, then $\lfloor n/p^j \rfloor = \sum_{i \ge j} a_i p^{i-j}$, and summing over $j \ge 1$ gives $\mu = \sum_i a_i\,(p^i - 1)/(p - 1) = (n - s)/(p - 1)$, where $s = a_0 + \cdots + a_k$ is the sum of the digits. For $n = 100$ and $p = 5$ the digits are $4, 0, 0$ and $\mu = (100 - 4)/4 = 24$, as before.

**Definition C1.1.2.5.10 (the termial, TAOCP eq. 1.2.5(9)).** For a positive integer $n$ the *termial* of $n$ is
$$n? = 1 + 2 + \cdots + n = \sum_{k=1}^{n} k.$$

Node: TAV952E1A7 · Lean: `TAOCP.S1_2_5.termial`

*Explanation.* The name is the book's own, and it is a game: the termial is to the sum what the factorial is to the product. It is useful as a laboratory. The sum has a closed form, which extends to all real $n$ at once, and the question of what $n!$ should mean for non-integers is easier to see with this model first. Mathlib does not name the termial, but `Finset.sum_range_id_mul_two n : (∑ i ∈ range n, i) * 2 = n * (n - 1)` is its closed form, with the sum over $0, \ldots, n-1$ (use $n + 1$ for $n$).

*Example.* $1? = 1$, $2? = 3$, $3? = 6$, $4? = 10$, $10? = 55$, and each is $n? = (n-1)? + n$.

**Theorem C1.1.2.5.11 (the closed form of the termial, TAOCP eq. 1.2.5(10)).** For each positive integer $n$, $$n? = \tfrac12\,n(n+1).$$ The right side defines $x?$ for each real $x$, and then $x? = x + (x-1)?$ for all real $x$.

Node: TA3MNK0ZC3 · Lean: `TAOCP.S1_2_5.eq10`, `TAOCP.S1_2_5.termialReal` (partial)

*Explanation.* The formula is the arithmetic series of Section 1.2.3 (that section's eq. (15)). The book uses it to show how an extension of a function from the integers to the reals can be found: pick a formula that holds for integers and that makes sense for real arguments. For the termial this is easy and the extension is polynomial. The identity $x? = x + (x-1)?$ is the analogue of $n! = n\,(n-1)!$, and it is the rule that the extension keeps.

*Example.* For $x = \tfrac52$: $(\tfrac52)? = \tfrac12\cdot\tfrac52\cdot\tfrac72 = \tfrac{35}8$. The recursion checks: $\tfrac52 + (\tfrac32)? = \tfrac52 + \tfrac12\cdot\tfrac32\cdot\tfrac52 = \tfrac{20}8 + \tfrac{15}8 = \tfrac{35}8$. For $x = 10$ the formula gives $\tfrac12 \cdot 10 \cdot 11 = 55$.

*Proof.* Write $S = 1 + 2 + \cdots + n$ and $S = n + (n-1) + \cdots + 1$. Add the two rows place by place: each of the $n$ places sums to $n + 1$, so $2S = n(n+1)$. For the recursion, for real $x$, $x + (x-1)? = x + \tfrac12(x-1)x = \tfrac12 x(2 + x - 1) = \tfrac12 x(x+1) = x?$. $\square$

The extension of a function from $\{1, 2, \ldots\}$ to the reals is not unique: the function $x? + \sin(2\pi x)$ also satisfies the recursion and agrees with $n?$ at the integers. For the termial the polynomial is the natural choice. For $n!$ the book looks for the analogous natural choice, and the next four equations show what fails and what works.

**Theorem C1.1.2.5.12 (a series for $n!$ that fails as a definition, Stirling's series, TAOCP eq. 1.2.5(11)).** Let $c_k = \sum_{j=0}^{k} (-1)^j/j!$. For each nonnegative integer $n$ the sum below has finitely many nonzero terms and the equation holds. For each $n$ that is not a nonnegative integer, the series does not converge:
$$n! = 1 + \Bigl(1 - \tfrac1{1!}\Bigr) n + \Bigl(1 - \tfrac1{1!} + \tfrac1{2!}\Bigr) n(n-1) + \cdots = \sum_{k \ge 0} c_k\, n^{\underline{k}}.$$

Node: TATD2K1CQE · Lean: not yet stated

*Explanation.* Each term is a falling power times a constant, so for an integer $n$ the term $n^{\underline{k}}$ is $0$ when $k > n$, and the sum has $n + 1$ terms. This looks like a good formula for $n!$ that makes sense for other $n$, but it is not: at a non-integer $n$ no falling power is $0$, and the terms do not tend to $0$. The coefficient $c_k$ is the partial sum of the series of $e^{-1}$, so $c_k \to e^{-1}$, and $k!\,c_k = d_k$ counts the permutations of $k$ objects that leave no object in its place (the derangements). The book states (11) and defers the proof to Section 1.2.6; the proof below is by counting and does not need that section.

*Example.* For $n = 4$ the coefficients are $c_0 = 1$, $c_1 = 0$, $c_2 = \tfrac12$, $c_3 = \tfrac13$, $c_4 = \tfrac38$, and $4^{\underline k} = 1, 4, 12, 24, 24$. The terms are $1, 0, 6, 8, 9$ and their sum is $24 = 4!$. For $n = 5$ the terms are $1, 0, 10, 20, 45, 44$ and the sum is $120 = 5!$. For $n = 5/2$ the terms are $1,\ 0,\ 1.875,\ 0.625,\ -0.3516,\ 0.5156, \ldots$, and the term for $k = 20$ is $-3.3 \times 10^{13}$: they grow and the sum does not exist.

*Proof of the formula for an integer $n$.* Let $d_k = k!\,c_k$. By induction on $k$, $d_0 = 1$ and $d_k = k\,d_{k-1} + (-1)^k$, because $c_k = c_{k-1} + (-1)^k/k!$. The first values are $d_0, \ldots, d_6 = 1, 0, 1, 2, 9, 44, 265$. Next, $d_k$ counts the permutations of $\{1, \ldots, k\}$ that fix no point. By the rule of inclusion and exclusion, the number of permutations that fix none of the $k$ points is $\sum_{j=0}^{k}(-1)^j\binom{k}{j}(k-j)! = k!\sum_{j=0}^k (-1)^j/j! = d_k$, because the sum over a set $J$ of $j$ points that are fixed counts $(k-j)!$ permutations. Now count all $n!$ permutations of $\{1, \ldots, n\}$ by the set $M$ of the points that they move (the points that are not fixed). A set $M$ with $|M| = k$ occurs for exactly $d_k$ permutations, since the permutation is the identity outside $M$ and a permutation of $M$ without a fixed point inside $M$. There are $\binom{n}{k}$ sets $M$ of size $k$, so
$$n! = \sum_{k=0}^{n}\binom{n}{k} d_k = \sum_{k=0}^n \frac{n^{\underline k}}{k!}\,k!\,c_k = \sum_{k=0}^n c_k\,n^{\underline k}.$$
Here $\binom nk$ is the number of subsets of size $k$ (Section 1.2.6) and $\binom nk\,k! = n^{\underline k}$ is the count of eq. (2) for the ordered choices of $k$ points. The proof uses no result that depends on eq. (11).

*Proof of the divergence.* Suppose that $n$ is not a nonnegative integer. Then $n - j \ne 0$ for each $j \ge 0$, so $n^{\underline k} \ne 0$ for all $k$, and $|n^{\underline{k+1}}| = |n - k|\,|n^{\underline k}|$. Since $c_k \to e^{-1} \ne 0$, the terms $t_k = c_k n^{\underline k}$ satisfy $|t_{k+1}/t_k| = |n-k|\,|c_{k+1}/c_k| \to \infty$. A series whose terms do not tend to $0$ does not converge. Here $|t_k|$ is eventually increasing, so it does not tend to $0$. $\square$

**Theorem C1.1.2.5.13 (a series for $\ln n!$, TAOCP eq. 1.2.5(12)).** There is exactly one sequence $a_1, a_2, \ldots$ of real numbers for which the equation below holds for each nonnegative integer $n$. It is $a_k = \frac{1}{k!}\sum_{j=0}^{k}(-1)^{k-j}\binom kj \ln j!$.
$$\ln n! = a_1 n + a_2\,n(n-1) + \cdots = \sum_{k \ge 0} a_{k+1}\prod_{0 \le j \le k}(n - j).$$

Node: TAKJDAFN4G · Lean: not yet stated

*Explanation.* This is Stirling's second attempt. The series is the expansion of $f(n) = \ln n!$ in falling powers, in the form that Newton found for any function: each term has a constant $a_k = \Delta^k f(0)/k!$ made from the differences of $f$. At an integer the sum is finite, so it equals $\ln n!$ for trivial reasons. The hard part is not in the theorem above: it is the claim that the series also converges at non-integers and gives $\ln$ of the right value. Stirling could not prove this. Hermite proved it in 1900 (the book cites this). C1 does not prove Hermite's theorem, and the book does not either. What C1 proves is that the coefficients are forced, so the question has no choice in it. The first coefficients are $a_1 = 0$, $a_2 = \tfrac12\ln 2 \approx 0.34657$, $a_3 = \tfrac16\ln\tfrac34 \approx -0.04795$, $a_4 \approx 0.00708$ and $a_5 \approx -0.00097$.

*Example.* For $n = 5$: $5^{\underline k} = 5, 20, 60, 120, 120$ for $k = 1, \ldots, 5$ and $0$ after. The sum $0 \cdot 5 + 0.34657 \cdot 20 - 0.04795 \cdot 60 + 0.00708 \cdot 120 - 0.00097 \cdot 120$ is about $4.7876$, and $\ln 120 = 4.78749$ (the exact coefficients give the same digits). For $n = 2$: $2a_1 + 2a_2 = \ln 2$ gives $a_2 = \tfrac12 \ln 2$ as above.

*Proof.* Let $f(n) = \ln n!$ for $n \ge 0$ and let $\Delta f(n) = f(n+1) - f(n)$. Let $E$ be the shift, $Ef(n) = f(n+1)$, so $\Delta = E - 1$. The operators $E$ and $1$ commute, so the binomial theorem holds for $E = 1 + \Delta$: $E^n = \sum_{k=0}^n\binom nk\Delta^k$. Apply this to $f$ at $0$: $f(n) = \sum_{k=0}^n\binom nk\Delta^k f(0)$. Likewise $\Delta^k = (E-1)^k = \sum_j(-1)^{k-j}\binom kj E^j$, so $\Delta^kf(0) = \sum_j (-1)^{k-j}\binom kj f(j)$. Since $\binom nk = n^{\underline k}/k!$ and $\Delta^0 f(0) = f(0) = \ln 0! = 0$, the formula holds with $a_k = \Delta^k f(0)/k!$, which is the stated value. For uniqueness, suppose that $\sum_k b_k n^{\underline k}$ equals $f(n)$ for each integer $n \ge 0$. At $n = 1$ only $b_1$ is nonzero in the sum, so $b_1 = f(1)$. At each next $n$, the term $b_n n^{\underline n}$ is the only one that is new, and $n^{\underline n} = n! \ne 0$, so $b_n$ is fixed by $f(n)$ and the $b_1, \ldots, b_{n-1}$. $\square$

**Definition C1.1.2.5.14 (the factorial as Euler's limit, TAOCP eq. 1.2.5(13)).** For each real or complex number $n$ that is not a negative integer, the limit below exists, and it is the value of $n!$. For a negative integer $n$ the denominator contains the factor $0$ for large $m$, and the value is taken to be infinite.
$$n! = \lim_{m\to\infty}\frac{m^n\,m!}{(n+1)(n+2)\cdots(n+m)}.$$

Node: TAXD28BRRQ · Lean: `TAOCP.S1_2_5.eq13` (partial)

*Explanation.* This is the extension that works. It is built from one idea: the ratio $(n+m)!/m!$ is a product of $n$ factors that are each about $m$ when $m$ is large, so $(n+m)!/m! \approx m^n$ for integer $n$. Solving for $n!$ gives the form of the limit. For an integer $n \ge 0$ the product $(n+1)\cdots(n+m)$ is $(n+m)!/n!$ and the limit reduces to $n!$ by an exact calculation. For a non-integer $n$ the same formula is used as a definition, and the convergence has to be proved. Mathlib states the limit in the form of eq. (15): `Real.GammaSeq s m` is the quotient of (15) with $x = s$, and `Real.GammaSeq_tendsto_Gamma` says that it tends to `Real.Gamma s`. At $s = n + 1$ that quotient is the quotient of (13) times $m/(n+m+1)$, a factor that tends to $1$. Exercises 8 and 22 of the book explain why (13) is a reasonable choice.

*Example.* For $n = 3$ the quotient is $\frac{6\,m^3}{(m+1)(m+2)(m+3)}$, which is $0.5828\cdot 6$ for $m = 10$, $0.9424\cdot 6$ for $m = 100$ and $0.9940\cdot 6$ for $m = 1000$, so it tends to $6 = 3!$. For $n = \tfrac12$ the quotient for $m = 10^5$ is $0.886224$, and $\sqrt\pi/2 = 0.886227$.

*Proof that the limit is $n!$ for integer $n \ge 0$.* The product $(n+1)(n+2)\cdots(n+m)$ is $(n+m)!/n!$, so the quotient equals
$$n!\cdot\frac{m^n\,m!}{(n+m)!} = n!\cdot\frac{m^n}{(m+1)(m+2)\cdots(m+n)} = n!\prod_{j=1}^{n}\frac{m}{m+j}.$$
Each of the $n$ factors $m/(m+j)$ tends to $1$, so the product tends to $1$ and the limit is $n!$. $\square$

*Proof that the limit exists for each real $n$ that is not a negative integer.* The same proof works for complex $n$ with the principal values of the powers. Write $x = n$. Since $m^x = \prod_{k=1}^{m-1}(1+1/k)^x$ (the product telescopes to $m^x$), and $m!/((x+1)\cdots(x+m)) = \prod_{k=1}^{m}\frac{k}{x+k}$,
$$\frac{m^x m!}{(x+1)\cdots(x+m)} = \frac{m^x}{(m+1)^x}\cdot\frac{(m+1)^x\,m!}{(x+1)\cdots(x+m)} = \left(\frac{m}{m+1}\right)^{x}\prod_{k=1}^{m}\frac{(1 + 1/k)^x}{1 + x/k}.$$
The first factor tends to $1$. The factors of the product are $1 + \varepsilon_k$ with $\ln(1+\varepsilon_k) = x\ln(1 + \tfrac1k) - \ln(1 + \tfrac xk)$. For $k > 2|x|$, Taylor expansion of the two logarithms gives $\ln(1+1/k) = \frac1k + O(k^{-2})$ and $\ln(1 + x/k) = \frac xk + O(k^{-2})$, so $x\ln(1+\frac1k) - \ln(1+\frac xk) = O(k^{-2})$ with a constant that depends on $x$ only. The series $\sum_k k^{-2}$ converges, so the series of the logarithms converges absolutely, and the partial products converge to a nonzero limit (no factor is zero since $x$ is not a negative integer). $\square$

**Theorem C1.1.2.5.15 (the gamma function and the factorial, TAOCP eq. 1.2.5(14)).** For each $x$ that is not a negative integer, $$x! = \Gamma(x+1), \qquad\text{and}\qquad \Gamma(x+1) = x\,\Gamma(x)\ \text{ for each } x \notin \{0, -1, -2, \ldots\}.$$

Node: TAT6P5YAK2 · Lean: `TAOCP.S1_2_5.eq14`, `TAOCP.S1_2_5.eq14_factorial` (partial)

*Explanation.* This is a change of notation due to Legendre. The function $\Gamma(x) = (x-1)!$ is the factorial moved one step to the left. It is neater in many formulas, for instance in those with $\Gamma(x)\Gamma(1-x)$ and in the integral $\int_0^\infty e^{-t}t^{x-1}\,dt$. The identity $\Gamma(x+1) = x\Gamma(x)$ is the rule $n! = n\,(n-1)!$ for real $x$. In Mathlib, `Real.Gamma_add_one` says `Real.Gamma (s + 1) = s * Real.Gamma s` for `s ≠ 0`, and `Real.Gamma_nat_eq_factorial` says `Real.Gamma (n + 1) = n !`.

*Example.* $\Gamma(6) = 5! = 120$, $\Gamma(3.5) = 2.5\,\Gamma(2.5) = 2.5 \cdot 1.5\,\Gamma(1.5) = 3.3234$ and $\Gamma(1.5) = \tfrac12\Gamma(\tfrac12) = \tfrac12\sqrt\pi = 0.88623$. So $(\tfrac12)! = \Gamma(\tfrac32) = \tfrac12\sqrt\pi$, the value that Stirling found.

*Proof.* Let $g_m(y) = \frac{m^y m!}{y(y+1)\cdots(y+m)}$ be the quantity of eq. (15), so $\Gamma(y) = \lim g_m(y)$. Then $g_m(x+1) = \frac{m^{x+1}\,m!}{(x+1)(x+2)\cdots(x+m+1)} = \frac{m^x\,m!}{(x+1)\cdots(x+m)}\cdot\frac{m}{x+m+1}$. The first factor tends to $x!$ by (13) and the second tends to $1$, so $\Gamma(x+1) = x!$. For the recursion, $g_m(x+1) = x\,g_m(x)\cdot\frac{m}{x+m+1}$, since $x\,g_m(x) = \frac{m^x\,m!}{(x+1)\cdots(x+m)}$. Let $m \to \infty$ to get $\Gamma(x+1) = x\,\Gamma(x)$. $\square$

**Definition C1.1.2.5.16 (the gamma function as a limit, TAOCP eq. 1.2.5(15)).** For $x$ not zero and not a negative integer,
$$\Gamma(x) = \frac{x!}{x} = \lim_{m\to\infty}\frac{m^x\,m!}{x(x+1)(x+2)\cdots(x+m)}.$$

Node: TAN3FDZEVK · Lean: `TAOCP.S1_2_5.eq15` (partial)

*Explanation.* This is (13) with a different bookkeeping: the factor $x$ moves from the numerator to the denominator, so that the quotient has a pole at $x = 0$ and at each negative integer, where one denominator factor is $0$. The graph of $\Gamma$ on the real line has a pole at each of $0, -1, -2, \ldots$ and a single minimum for $x > 0$, at $x \approx 1.46163$ where $\Gamma \approx 0.88560$ (the book's Fig. 7). In Mathlib, `Real.Gamma` is defined by the integral for $x > 0$ and by the functional equation for the rest, and it agrees with the limit by `Real.GammaSeq_tendsto_Gamma`.

*Example.* $\Gamma(\tfrac12) = \lim m^{1/2}\,m!/(\tfrac12\cdot\tfrac32\cdots(m+\tfrac12))$. For $m = 10$ the quantity is $1.7093$, for $m = 1000$ it is $1.7718$ and for $m = 10^5$ it is $1.77245$, which tends to $\sqrt\pi = 1.772454$.

*Proof.* Divide the formula (13) by $x$. Since $\Gamma(x) = x!/x$ and $x! = \lim m^x m!/((x+1)\cdots(x+m))$, the limit of $\frac{1}{x}\cdot\frac{m^x\,m!}{(x+1)\cdots(x+m)}$ is $\Gamma(x)$. The quantity under the limit is $g_m(x)$. $\square$

*Remark (an integral form).* For $x > 0$, $g_m(x) = m^x\int_0^1(1-t)^m t^{x-1}\,dt$. Indeed, by $m$ integrations by parts, $\int_0^1(1-t)^m t^{x-1}dt = \frac{m!}{x(x+1)\cdots(x+m)}$. The substitution $t \mapsto t/m$ gives $g_m(x) = \int_0^m(1 - t/m)^m t^{x-1}\,dt$. Since $(1 - t/m)^m \uparrow e^{-t}$ and $0 \le (1-t/m)^m \le e^{-t}$, the theorem of dominated convergence gives $\Gamma(x) = \int_0^\infty e^{-t}t^{x-1}\,dt$ for $x > 0$ (exercises 19 and 20 of the book). This integral is the form in which Mathlib defines $\Gamma$, and the next two proofs use it.

**Theorem C1.1.2.5.17 (the reflection formula, TAOCP eq. 1.2.5(16)).** For each $z$ that is not an integer,
$$(-z)!\,\Gamma(z) = \frac{\pi}{\sin\pi z}.$$

Node: TAAPFX3WDA · Lean: `TAOCP.S1_2_5.eq16` (partial)

*Explanation.* Since $(-z)! = \Gamma(1-z)$, the formula says $\Gamma(z)\Gamma(1-z) = \pi/\sin\pi z$. It links the values at $z$ and at $1 - z$. It shows that $\Gamma$ never takes the value $0$ (the right side is never $0$), and it gives the value $\Gamma(\tfrac12) = \sqrt\pi$ at once. It is the tool that makes $1/\Gamma(z)$ an entire function (exercise 1.2.7-24 of the book). In Mathlib it is `Complex.Gamma_mul_Gamma_one_sub (z : ℂ) : Gamma z * Gamma (1 - z) = π / sin (π * z)`.

*Example.* For $z = \tfrac12$: $\Gamma(\tfrac12)^2 = \pi/\sin(\pi/2) = \pi$, so $\Gamma(\tfrac12) = \sqrt\pi$ (the root is positive since $\Gamma(x) > 0$ for $x > 0$ by the integral). Then $\Gamma(-\tfrac12) = \Gamma(\tfrac12)/(-\tfrac12) = -2\sqrt\pi = -3.5449$. For $z = \tfrac13$: $\Gamma(\tfrac13)\Gamma(\tfrac23) = \pi/\sin(\pi/3) = 2\pi/\sqrt3 = 3.6276$, and a numerical check gives $\Gamma(\tfrac13) = 2.67894$, $\Gamma(\tfrac23) = 1.35412$, whose product is $3.62760$.

*Proof.* The proof uses the product formula of Euler for the sine, $\sin\pi z = \pi z\prod_{k\ge1}(1 - z^2/k^2)$ (the book gives it in exercise 23 as a known fact, and C1 takes it as the input). By (15) with $x = z$ and by (13) with $n = -z$, the product of the two limits is the limit of the product:
$$g_m(z)\cdot\frac{m^{-z}\,m!}{(1-z)(2-z)\cdots(m-z)} = \frac{m!^2}{z\,(z+1)\cdots(z+m)\,(1-z)\cdots(m-z)}.$$
The powers $m^z$ and $m^{-z}$ cancel. The denominator is $z\prod_{k=1}^{m}(k+z)(k-z) = z\prod_{k=1}^m(k^2 - z^2)$. Divide numerator and denominator by $m!^2 = \prod k^2$: the quotient is $\Bigl[z\prod_{k=1}^{m}(1 - z^2/k^2)\Bigr]^{-1}$. As $m \to \infty$ this tends to $\bigl[z\prod_{k\ge1}(1 - z^2/k^2)\bigr]^{-1} = \pi/\sin\pi z$. $\square$

**Theorem C1.1.2.5.18 (Hankel's contour integral for $1/\Gamma$, TAOCP eq. 1.2.5(17)).** Let the path of integration come from $-\infty$ below the negative real axis, go counterclockwise around the origin, and return to $-\infty$ above the negative real axis, and let $t^{-z}$ have its principal value. Then for each complex $z$,
$$\frac{1}{\Gamma(z)} = \frac{1}{2\pi i}\int \frac{e^t\,dt}{t^z}.$$

Node: TAZDRQAGCW · Lean: not yet stated

*Explanation.* The formula holds at each $z$, also where $\Gamma(z)$ is infinite: there $1/\Gamma(z) = 0$. The integral converges for each $z$ because $|e^t|$ decays like $e^{\operatorname{Re} t}$ on the two branches to $-\infty$, and it is an analytic function of $z$ with no poles. So $1/\Gamma$ is an entire function. Hankel's formula is used when a proof needs $1/\Gamma$ itself, without the poles of $\Gamma$.

*Example.* For $z = 3$ the integrand $e^t/t^3$ has no branch cut, so the two infinite branches cancel and the path is a closed circle around $0$. By the residue theorem the integral is $2\pi i$ times the coefficient of $t^2$ in $e^t$, which is $\tfrac12$. So the right side is $\tfrac12 = 1/\Gamma(3) = 1/2!$. For $z = 0$ and each negative integer, $e^t t^{-z}$ is entire, the closed path gives $0$, and $1/\Gamma(z) = 0$, as it must.

*Proof.* Take $\operatorname{Re} z < 1$ first. Shrink the path to the two sides of the negative real axis and a small circle of radius $\rho$. On the circle $|e^t t^{-z}| \le C\rho^{-\operatorname{Re}z}$ and its length is $2\pi\rho$, so its contribution is $O(\rho^{1 - \operatorname{Re}z}) \to 0$. On the lower side $t = re^{-i\pi}$ with $r$ from $\infty$ to $0$, so $e^t = e^{-r}$, $t^{-z} = r^{-z}e^{i\pi z}$ and $dt = -dr$. This part gives $e^{i\pi z}\int_0^\infty e^{-r}r^{-z}\,dr = e^{i\pi z}\,\Gamma(1-z)$. On the upper side $t = re^{i\pi}$ with $r$ from $0$ to $\infty$, which gives $-e^{-i\pi z}\,\Gamma(1-z)$. The sum is $(e^{i\pi z} - e^{-i\pi z})\Gamma(1-z) = 2i\sin(\pi z)\,\Gamma(1-z)$. Divide by $2\pi i$ and use (16): $\frac{\sin\pi z}{\pi}\Gamma(1-z) = \frac{1}{\Gamma(z)}$. Both sides are entire functions of $z$ (the integral is entire since the integrand is entire in $z$ and the convergence is uniform on compact sets), and they agree on the half plane $\operatorname{Re} z < 1$, so they agree everywhere by the identity theorem. $\square$

**Definition C1.1.2.5.19 (the falling power, TAOCP eq. 1.2.5(18)).** For a positive integer $k$ and any $x$, the falling power $x^{\underline{k}}$, read "$x$ to the $k$ falling", is the product below. By the convention for empty products $x^{\underline 0} = 1$.
$$x^{\underline{k}} = x(x-1)\cdots(x-k+1) = \prod_{j=0}^{k-1}(x - j).$$

Node: TAYMSEK4R4 · Lean: `TAOCP.fallingPow`, `TAOCP.S1_2_5.eq18`

*Explanation.* The falling power is the product of $k$ factors that start at $x$ and fall by $1$ each time. It is a polynomial in $x$ of degree $k$. The number $p_{nk}$ of eq. (2) is $n^{\underline k}$, and $n^{\underline n} = n!$. In Lean, `TAOCP.fallingPow x k` is the value of `descPochhammer R k` at $x$, for $x$ in any ring. For natural numbers it agrees with `Nat.descFactorial n k` of Mathlib, by `TAOCP.fallingPow_natCast`.

*Example.* $7^{\underline 3} = 7 \cdot 6 \cdot 5 = 210$. For a non-integer: $(\tfrac12)^{\underline 2} = \tfrac12\cdot(-\tfrac12) = -\tfrac14$ and $(\tfrac52)^{\underline 3} = \tfrac52\cdot\tfrac32\cdot\tfrac12 = \tfrac{15}8$. For $k > n$ with $n$ a natural number, $n^{\underline k} = 0$.

**Definition C1.1.2.5.20 (the rising power, TAOCP eq. 1.2.5(19)).** For a positive integer $k$ and any $x$, the rising power $x^{\overline{k}}$, read "$x$ to the $k$ rising", is the product below, and $x^{\overline 0} = 1$.
$$x^{\overline{k}} = x(x+1)\cdots(x+k-1) = \prod_{j=0}^{k-1}(x + j).$$

Node: TAHQZSJ0KG · Lean: `TAOCP.risingPow`, `TAOCP.S1_2_5.eq19`

*Explanation.* The rising power has the same $k$ factors but they grow. Like the falling power, it is a polynomial of degree $k$ in $x$. It also counts: for a positive integer $x$, the number $x^{\overline k}/k!$ is the number of multisets of size $k$ whose elements come from $x$ kinds. In Lean, `TAOCP.risingPow x k` is the value of `ascPochhammer R k` at $x$. In Mathlib, `Nat.ascFactorial n k` equals $n(n+1)\cdots(n+k-1)$ in the current convention (earlier versions started at $n+1$), and `TAOCP.risingPow_natCast` links the two.

*Example.* $7^{\overline 3} = 7\cdot 8\cdot 9 = 504$, $(\tfrac12)^{\overline 2} = \tfrac12\cdot\tfrac32 = \tfrac34$ and $(\tfrac52)^{\overline 3} = \tfrac52\cdot\tfrac72\cdot\tfrac92 = \tfrac{315}8$.

**Theorem C1.1.2.5.21 (falling and rising powers are related, TAOCP eq. 1.2.5(20)).** For each integer $k \ge 0$ and each $x$,
$$x^{\overline k} = (x + k - 1)^{\underline k} = (-1)^k\,(-x)^{\underline k}.$$

Node: TAEYMGYQSX · Lean: `TAOCP.fallingPow_eq_risingPow`, `TAOCP.S1_2_5.eq20_left`, `TAOCP.S1_2_5.eq20_right`

*Explanation.* Two reductions follow. A rising power is a falling power that starts at the other end, and it is a falling power of $-x$ with a sign. So each result about one kind gives a result about the other. In Lean, `TAOCP.fallingPow_eq_risingPow x k : fallingPow x k = risingPow (x - k + 1) k` is the first equality with $x$ replaced by $x - k + 1$, and `TAOCP.risingPow_neg x k : risingPow (-x) k = (-1) ^ k * fallingPow x k` is the second with $x$ replaced by $-x$. For natural numbers Mathlib has `Nat.add_descFactorial_eq_ascFactorial' (n k : ℕ) : (n + k - 1).descFactorial k = n.ascFactorial k`.

*Example.* With $x = 7$, $k = 3$: $7^{\overline 3} = 504$, $(7+2)^{\underline 3} = 9\cdot8\cdot7 = 504$ and $(-1)^3(-7)^{\underline 3} = -(-7)(-8)(-9) = 504$. With $x = \tfrac52$, $k = 3$ all three expressions equal $\tfrac{315}8$.

*Proof.* The factors of $x^{\overline k}$ are $x, x+1, \ldots, x+k-1$. List them from the last to the first: $(x+k-1), (x+k-2), \ldots, (x+k-1) - (k-1) = x$. This is the product $\prod_{j=0}^{k-1}(x + k - 1 - j)$, which is $(x+k-1)^{\underline k}$. For the second equality, the factor $x + j$ equals $-(-x - j)$, so $\prod_{j=0}^{k-1}(x + j) = (-1)^k\prod_{j=0}^{k-1}(-x - j) = (-1)^k(-x)^{\underline k}$. $\square$

**Theorem C1.1.2.5.22 (falling and rising powers by factorials and gamma, TAOCP eq. 1.2.5(21)).** Whenever the quotients are defined,
$$x^{\underline{k}} = \frac{x!}{(x-k)!} = \frac{\Gamma(x+1)}{\Gamma(x-k+1)}, \qquad x^{\overline{k}} = \frac{\Gamma(x+k)}{\Gamma(x)}.$$

Node: TA2Z3K9STM · Lean: `TAOCP.risingPow_eq_Gamma_div`, `TAOCP.S1_2_5.eq21_falling`, `TAOCP.S1_2_5.eq21_rising`

*Explanation.* The right sides make sense for each $k$ for which the two gamma values exist, so they define $x^{\underline k}$ and $x^{\overline k}$ for non-integer $k$ too. This is the use that the book suggests. The conditions are that $x + 1$ and $x - k + 1$ are not poles (are not nonpositive integers) for the first formula, and the same for $x$ and $x + k$ in the second. In Lean, `TAOCP.risingPow_eq_Gamma_div` states the second formula for real $x$ that is not $0$ or a negative integer. For natural numbers, `Nat.descFactorial_eq_div (h : k ≤ n) : n.descFactorial k = n ! / (n - k)!` is the first formula, and `Nat.ascFactorial_eq_div (n k : ℕ) : (n + 1).ascFactorial k = (n + k)! / n !` is the second with $x = n + 1$.

*Example.* For $x = 5$, $k = 3$: $5!/2! = 60 = 5\cdot4\cdot3$. For $x = \tfrac52$, $k = 3$: $\Gamma(\tfrac72)/\Gamma(\tfrac12) = \tfrac{15}{8}\sqrt\pi/\sqrt\pi = \tfrac{15}8$, which is $\tfrac52\cdot\tfrac32\cdot\tfrac12$. For the rising power with $x = \tfrac12$, $k = 2$: $\Gamma(\tfrac52)/\Gamma(\tfrac12) = \tfrac{3}{4}\sqrt\pi/\sqrt\pi = \tfrac34$.

*Proof.* Apply the rule $\Gamma(y + 1) = y\,\Gamma(y)$ of (14) $k$ times: $\Gamma(x+1) = x\,\Gamma(x) = x(x-1)\Gamma(x-1) = \cdots = x(x-1)\cdots(x-k+1)\,\Gamma(x-k+1)$. Dividing by $\Gamma(x - k + 1)$ gives the first formula, and $\Gamma(x+1)/\Gamma(x-k+1) = x!/(x-k)!$ by (14). Likewise $\Gamma(x+k) = (x+k-1)(x+k-2)\cdots x\,\Gamma(x)$, and dividing by $\Gamma(x)$ gives $x^{\overline k}$. The use of the rule stops short of a pole because the quotients are defined. $\square$

*A law of exponents for the falling powers.* For nonnegative integers $m$ and $n$, $x^{\underline{m+n}} = x^{\underline m}\,(x - m)^{\underline n}$. The factors of $x^{\underline{m+n}}$ are $x, \ldots, x - m - n + 1$; the first $m$ are $x^{\underline m}$ and the last $n$ start at $x - m$. For $x = \tfrac73$, $m = 2$, $n = 3$ both sides are $\tfrac{280}{243}$. This is not the law $x^{m+n} = x^m x^n$: the second factor is shifted. For the rising powers the law is $x^{\overline{m+n}} = x^{\overline m}\,(x+m)^{\overline n}$.

### Algorithms and programs

The section has no algorithm and no program. Its two constructions of permutations (Method 1 and Method 2) and its procedure for the exponent of a prime are given as pseudocode with worked runs in the blocks of eq. (3) and eq. (8).

### The exercises

The table has the 25 exercises of Section 1.2.5. The kind is the class of spec 06.3 that C1 proposes. The marker ▶ is the mark of the book for a recommended exercise.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 1.2.5-1 | 00 | | K3 | not yet stated | X1, 1.2.5-1 |
| 1.2.5-2 | 10 | | K1 | not yet stated | X1, 1.2.5-2 |
| 1.2.5-3 | 10 | | K3 | not yet stated | X1, 1.2.5-3 |
| 1.2.5-4 | 13 | ▶ | K3 | not yet stated | X1, 1.2.5-4 |
| 1.2.5-5 | 15 | | K3 | not yet stated | X1, 1.2.5-5 |
| 1.2.5-6 | 17 | ▶ | K3 | not yet stated | X1, 1.2.5-6 |
| 1.2.5-7 | 10 | M | K1 | not yet stated | X1, 1.2.5-7 |
| 1.2.5-8 | 15 | HM | K1 | not yet stated | X1, 1.2.5-8 |
| 1.2.5-9 | 10 | M | K3 | not yet stated | X1, 1.2.5-9 |
| 1.2.5-10 | 20 | ▶ HM | K2 | not yet stated | X1, 1.2.5-10 |
| 1.2.5-11 | 15 | M | K1 | not yet stated | X1, 1.2.5-11 |
| 1.2.5-12 | 22 | ▶ M | K3 | not yet stated | X1, 1.2.5-12 |
| 1.2.5-13 | 23 | M | K1 | not yet stated | X1, 1.2.5-13 |
| 1.2.5-14 | 28 | ▶ M | K1 | not yet stated | X1, 1.2.5-14 |
| 1.2.5-15 | 15 | HM | K3 | not yet stated | X1, 1.2.5-15 |
| 1.2.5-16 | 15 | HM | K1 | not yet stated | X1, 1.2.5-16 |
| 1.2.5-17 | 20 | HM | K1 | not yet stated | X1, 1.2.5-17 |
| 1.2.5-18 | 20 | M | K1 | not yet stated | X1, 1.2.5-18 |
| 1.2.5-19 | 22 | HM | K1 | not yet stated | X1, 1.2.5-19 |
| 1.2.5-20 | 21 | HM | K1 | not yet stated | X1, 1.2.5-20 |
| 1.2.5-21 | 25 | HM | K1 | not yet stated | X1, 1.2.5-21 |
| 1.2.5-22 | 20 | ▶ HM | informal | not yet stated | X1, 1.2.5-22 |
| 1.2.5-23 | 20 | HM | K1 | not yet stated | X1, 1.2.5-23 |
| 1.2.5-24 | 21 | ▶ HM | K1 | not yet stated | X1, 1.2.5-24 |
| 1.2.5-25 | 20 | M | K2 | not yet stated | X1, 1.2.5-25 |

The order to do them: start with 1.2.5-1, 2 and 3, which fix the counts of eq. (2) and the two methods of eq. (3). Then do 1.2.5-4, 5 and 6, which are three computations with eqs. (4), (7) and (8). Exercises 1.2.5-7, 9 and 10 go with the termial and the first values of $\Gamma$, and 1.2.5-10 asks at which real $x$ the rule $\Gamma(x+1) = x\,\Gamma(x)$ holds. Exercises 1.2.5-11 and 12 are Legendre's rule in the digits of $n$ (the closed form after eq. (8) in this chapter is the answer of 12), and 1.2.5-13 and 14 take the factorial modulo a prime, with Wilson's theorem as the first case. Exercise 1.2.5-15 is a small step on permanents, and 1.2.5-21 is the chain rule for higher derivatives. The group 1.2.5-8, 16, 17, 18, 19, 20, 22 and 23 is the analysis of eqs. (11), (13), (15) and (16): 8 and 22 justify Euler's limit, 16 is the divergence proved in this chapter, 19 and 20 give the integral for $\Gamma$ that the remark after eq. (15) uses, and 23 is eq. (16). Exercise 1.2.5-24 is a simple bound on $n!$ that needs only $1 + x \le e^x$, and 1.2.5-25 asks for the law of exponents of the falling powers, which this chapter states and proves after eq. (21).

### Lean

The Lean code of tamnd/taocp-lean at main has the file `TAOCP/V1/S1_2_5.lean`, in the namespace `TAOCP.S1_2_5`. It states eqs. (1) to (8), (10) and (13) to (16) and (18) to (21). The falling and rising powers are defined in `TAOCP/Notation/Pochhammer.lean` as `TAOCP.fallingPow` and `TAOCP.risingPow`. The file `TAOCP/Solutions/S1_2_5.lean` imports no exercise yet. The Node lines name the declarations. Where the Lean statement is weaker, the Node line says "partial". The block on the permutations as a definition names `Equiv.Perm` of Mathlib.

Not yet stated: the series of eqs. (11) and (12) and Hankel's integral of eq. (17).

The points where Lean differs from the book are these.

- Eqs. (1) and (3) list the permutations of `['a', 'b', 'c']` and of `[1, 2, 3]` as a set. `TAOCP.S1_2_5.card_perm` and `TAOCP.S1_2_5.card_perm_succ` give the count $n!$ and the recurrence of the two construction methods.
- Eq. (2) counts the injections of `Fin k` into `Fin n`, and the result is the falling power.
- Eq. (7) states Stirling's approximation as an asymptotic equivalence (the ratio tends to 1). The two-sided bound $1 < n!/(\sqrt{2\pi n}(n/e)^n) < e^{1/(12n)}$ of the handbook is not stated.
- Eq. (8) is stated with a bound $b$ above $\log_p n$ on the sum, and `TAOCP.S1_2_5.eq8_padic` states it with `padicValNat`. Division on `ℕ` rounds down, so `n / p ^ k` is $\lfloor n/p^k \rfloor$.
- Eq. (10) is stated for natural $n$. The termial of a real number is `TAOCP.S1_2_5.termialReal`, and the rule $x? = x + (x-1)?$ for real $x$ is not stated.
- Eqs. (13), (15) and (16) are stated for real numbers, not for complex numbers. Mathlib gives $\Gamma(x) = 0$ at the poles, so `TAOCP.S1_2_5.eq15` and `TAOCP.S1_2_5.eq16` hold there but say nothing. `TAOCP.S1_2_5.eq13` asks that $x$ is not a negative integer.
- Eq. (14): `TAOCP.S1_2_5.eq14` is the recursion $\Gamma(x + 1) = x\,\Gamma(x)$ for real $x \ne 0$, and `TAOCP.S1_2_5.eq14_factorial` is $n! = \Gamma(n + 1)$ for natural $n$ only. The statement $x! = \Gamma(x + 1)$ for real $x$ is the definition by eq. (13), and it is not a separate declaration.
- Eq. (21): the Gamma forms are stated for real $x$ with the hypothesis that the Gamma arguments are not poles.

The Mathlib names that the statements use are these. The factorial is `Nat.factorial`. The falling and rising powers have the bridges `Nat.descFactorial` and `Nat.ascFactorial`, and `Nat.ascFactorial n k` is $n(n+1)\cdots(n+k-1)$. The gamma function is `Real.Gamma` and `Complex.Gamma`, with `Real.Gamma_nat_eq_factorial`, `Real.GammaSeq_tendsto_Gamma` for the limit of eq. (13), `Complex.Gamma_mul_Gamma_one_sub` and `Real.Gamma_mul_Gamma_one_sub` for the reflection formula, and `Real.eq_Gamma_of_log_convex` (Bohr and Mollerup) for the uniqueness of the extension. Stirling's formula is `Stirling.tendsto_stirlingSeq_sqrt_pi`. Derangements, for the proof of eq. (11), are `numDerangements` and `card_derangements_eq_numDerangements`.

### Notes and history

The count of arrangements is old: Indian texts of the 12th century (Bhaskara II) give the rule. The sign $n!$ is due to Christian Kramp (1808). Before him Euler used $[n]$ and Gauss wrote $\Pi n$. Legendre's sign $\Gamma(x)$ stands for $(x-1)!$.

James Stirling published his approximation in the *Methodus Differentialis* (1730). Abraham de Moivre found the form $n^{n+1/2}e^{-n}$ with an unknown constant, and Stirling found that the constant is $\sqrt{2\pi}$. The proof above finds the constant $C$ with Wallis's product (1655). The improvement $n! = \sqrt{2\pi n}(n/e)^n(1 + \frac{1}{12n} + \frac{1}{288n^2} - \cdots)$ is an asymptotic series, which does not converge, as the book says. The two-sided bound of the proof above is of the kind that H. Robbins gave in 1955, with $1/(12n+1)$ and $1/(12n)$ in the exponents.

Euler gave the limit (13) in a letter to Goldbach of October 13, 1729. Euler also found an integral for $n!$ in 1730. The change of variable $t = -\ln u$ turns his integral $\int_0^1(-\ln u)^x\,du$ into the form $\int_0^\infty e^{-t}t^{x}\,dt = \Gamma(x+1)$. The reflection formula is Euler's, and the contour integral is due to Hermann Hankel (1864). Hermite's proof that Stirling's series (12) defines the factorial for non-integers is from 1900. H. Bohr and J. Mollerup proved in 1922 that the gamma function is the only function on $x > 0$ that is positive, log-convex, equal to $1$ at $1$ and that obeys $f(x+1) = x f(x)$. This explains why the choice in eq. (13) is not arbitrary. Wilson's theorem and Legendre's rule are old: Leibniz knew the first and Legendre stated the second in 1808.

The derangement numbers that the proof of eq. (11) uses were counted by Pierre Rémond de Montmort in 1708, in the problem of the matches. The word "permanent" of exercise 1.2.5-15 goes back to Cauchy (1812), and Thomas Muir gave it its present meaning.

The project has no errata of Section 1.2.5 to report.
