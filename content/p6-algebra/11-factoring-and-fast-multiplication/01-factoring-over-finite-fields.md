---
title: Factoring over finite fields
sources: [Sho09, GaGe13, Knu97b]
reads_with: [GaGe13:14, Sho09:20]
requires: [P1, P6.1, P6.3, P6.4, P6.7]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Factoring over finite fields

### Statement

A polynomial over $\mathbb{F}_q$ has finitely many candidates for a factor, so trial division factors it; the cost, about $q^{n/2}$ divisions for degree $n$, is hopeless already for $q = 2$ and $n = 100$. The method of this section avoids the search by asking three questions that gcd computations answer. Which irreducible factors occur more than once? Of those that remain, which have degree $1$, which have degree $2$, and so on? And among the factors of one degree, which are in one part and which in the other part of a random split? Each question is answered by a gcd with a polynomial that is cheap to compute, namely $f'$, then $x^{q^d} - x$, then a power of a random element.

Throughout, $F = \mathbb{F}_q$ is a finite field with $q = p^m$ elements, $p$ its characteristic, and all polynomials are monic unless a constant is allowed. Three facts about $F$ are used. Every $a \in F$ satisfies $a^q = a$, by Lagrange's theorem (Theorem P6.1.42) in the group $F^{\times}$ of order $q - 1$, and trivially for $a = 0$. The map $a \mapsto a^p$ is an injective ring homomorphism by Theorem P6.3.27, so it is a bijection of the finite set $F$, and each element has exactly one $p$-th root. And for an irreducible $g$ of degree $k$ the ring $F[x]/(g)$ is a field with $q^k$ elements, by Theorem P6.3.107.

The first question concerns repeated factors, which the derivative detects.

**Definition P6.11.1 (squarefree).** A nonzero polynomial $f \in F[x]$ is squarefree when no polynomial of positive degree has its square dividing $f$. Equivalently, in the factorization of Theorem P6.3.113 each irreducible factor occurs once.

**Example P6.11.2 (a polynomial that is not squarefree).** Over $\mathbb{F}_2$, $x^2 + 1 = (x + 1)^2$ is not squarefree, while $x^2 + x + 1$ is squarefree because it is irreducible. Over $\mathbb{F}_3$, $x^3 - 1 = (x - 1)^3$ is not squarefree either, although its derivative is $0$.

**Example P6.11.3 (a squarefree polynomial).** The polynomial $x^q - x$ is squarefree for each $q$, since it is the product $\prod_{a \in F} (x - a)$ of distinct linear factors, by the bound on the roots (Corollary P6.3.58) and $a^q = a$.

In characteristic $0$ one would say that $f$ is squarefree if and only if $\gcd(f, f') = 1$. In characteristic $p$ the derivative can vanish identically on a polynomial that is not constant, and the lemma below says what happens then.

**Lemma P6.11.4 (derivative zero and $p$-th roots).** Let $f \in F[x]$. Then $f' = 0$ if and only if $f = u^p$ for some $u \in F[x]$, and $u$ is unique. In particular an irreducible polynomial $g \in F[x]$ has $g' \ne 0$.

*Proof.* The coefficient of $x^{i-1}$ in $f'$ is $i a_i$, which vanishes for $p \mid i$ whatever $a_i$ is, and is $0$ for $p \nmid i$ only if $a_i = 0$. So $f' = 0$ means $f = \sum_k b_k x^{pk}$. Each $b_k$ has a $p$-th root $c_k \in F$, and by Theorem P6.3.27 applied repeatedly, $(\sum_k c_k x^k)^p = \sum_k c_k^p x^{pk} = f$. Conversely $(u^p)' = p u^{p-1} u' = 0$. The root is unique, since $u^p = v^p$ gives $(u - v)^p = 0$, so $u = v$. If $g$ is irreducible of positive degree and $g' = 0$, then $g = u^p$ with $\deg u \ge 1$, and $g$ is a product of $p \ge 2$ nonunits, which contradicts irreducibility. $\square$

**Example P6.11.5 ($p$-th roots).** Over $\mathbb{F}_3$, $x^6 + 2x^3 + 1$ has the derivative $0$, and it is $(x^2 + 2x + 1)^3 = (x + 1)^6$, as $(x+1)^3 = x^3 + 1$. Over $\mathbb{F}_9$ with a root $i$ of $x^2 + 1$, the polynomial $x^3 + i$ has derivative $0$ and equals $(x + i^3)^3 = (x - i)^3$, because the cube root of $i$ in $\mathbb{F}_9$ is $i^{9/3} = i^3 = -i$.

The lemma now settles which factors the derivative can see.

**Theorem P6.11.6 (the gcd with the derivative).** Let $f = \prod_j g_j^{e_j}$ be the factorization of $f \in F[x]$ into distinct monic irreducible polynomials. Then
$$\gcd(f, f') = \prod_{p \nmid e_j} g_j^{e_j - 1} \cdot \prod_{p \mid e_j} g_j^{e_j}.$$
In particular $f$ is squarefree if and only if $\gcd(f, f') = 1$.

*Proof.* Fix $j$ and write $f = g^e h$ with $g = g_j$, $e = e_j$ and $g \nmid h$. The product rule (Proposition P6.3.73) gives $f' = g^{e-1}(e g' h + g h')$. If $p \mid e$, the bracket is $g h'$, so $g^e \mid f'$. If $p \nmid e$, then $e$ is a unit of $F$. The polynomial $g$ is prime in $F[x]$ because it is irreducible, and it divides neither $e$, nor $h$, nor $g'$: it cannot divide $g'$ since $g' \ne 0$ by the lemma and $\deg g' < \deg g$. So $g$ does not divide $e g' h$, hence not the bracket, and $g^{e-1}$ is exactly the power of $g$ in $f'$. The gcd takes, for each irreducible, the smaller of the two exponents, which is $e - 1$ when $p \nmid e$ and $e$ when $p \mid e$, since then $f'$ has exponent at least $e$. If all $e_j = 1$ the gcd is $1$. If some $e_j \ge 2$, then $g_j$ occurs in the gcd with exponent at least $1$, in both cases. $\square$

**Example P6.11.7 (the exponents of a gcd).** Over $\mathbb{F}_3$ let $f = (x + 2)(x^2 + 1)^2(x + 1)^3$, of degree $8$. Here $e = 1, 2, 3$, and the exponent $3$ is divisible by $p = 3$. The theorem gives $\gcd(f, f') = (x^2 + 1)(x + 1)^3$, of degree $5$. Direct computation gives $f = x^8 + 2x^7 + 2x^6 + 2x^5 + x^3 + x^2 + x + 2$ and $f' = 2x^7 + 2x^6 + x^4 + 2x + 1$, and Euclid's algorithm returns $x^5 + x^3 + x^2 + 1 = (x^2 + 1)(x^3 + 1)$.

**Example P6.11.8 (an exponent divisible by $p$ can hide a factor).** Over $\mathbb{F}_2$ the polynomial $f = x^2 + 1$ has $f' = 0$ and $\gcd(f, f') = f$. The quotient $f / \gcd(f, f') = 1$ misses the factor $x + 1$ entirely, so in characteristic $p$ the quotient $f / \gcd(f, f')$ is the product of the irreducible factors whose exponent is not divisible by $p$, and the rest needs a root extraction.

This is exactly what the following algorithm does. It sorts the factors of a polynomial by their multiplicity, in a loop that peels off the factors of multiplicity $1$, then $2$, and so on.

**Algorithm P6.11.9 (squarefree factorization).** The input is a monic $f \in F[x]$ of positive degree. The output is a list of pairs $(z, e)$ of monic squarefree polynomials $z$ and exponents $e \ge 1$, pairwise coprime in the first components, with $f = \prod z^e$ and $z$ the product of the irreducible factors of $f$ of multiplicity exactly $e$.

```text
squarefree(f):
    if f' = 0:
        return [(z, p*e) for (z, e) in squarefree(root_p(f))]
    c := gcd(f, f');  w := f / c;  i := 1;  out := []
    while w != 1:
        y := gcd(w, c);  z := w / y
        if z != 1: append (z, i) to out
        w := y;  c := c / y;  i := i + 1
    if c != 1:
        out := out + [(z, p*e) for (z, e) in squarefree(root_p(c))]
    return out
```

Here $\mathrm{root}_p(h)$ is the polynomial $u$ with $u^p = h$, found by replacing each coefficient $b_k$ of $x^{pk}$ by $b_k^{q/p}$. This works because $(b^{q/p})^p = b^q = b$.

**Theorem P6.11.10 (correctness and cost).** The algorithm stops, and its output is as specified. With schoolbook arithmetic it uses $O(n^2)$ operations in $F$ for $\deg f = n$, apart from the root extractions, which cost $O(n)$ operations $b \mapsto b^{q/p}$.

*Proof.* The idea is to follow, for each irreducible factor $g_j$, the exponents in $w$ and $c$ through the loop. After the first lines, $w = f / c$ is by the theorem on the gcd the product of the $g_j$ with $p \nmid e_j$, each once, and the exponent of $g_j$ in $c$ is $e_j - 1$ if $p \nmid e_j$ and $e_j$ if $p \mid e_j$. The claim is that at the start of the pass with index $i$, $w$ is the product of the $g_j$ with $p \nmid e_j$ and $e_j \ge i$, each once, and $c$ has the exponent $e_j - i$ at each such $g_j$, the exponent $e_j$ at each $g_j$ with $p \mid e_j$, and the exponent $0$ at every other irreducible. For $i = 1$ this was just said. Suppose it holds for $i$. Then $y = \gcd(w, c)$ is the product of the $g_j$ of $w$ whose exponent in $c$ is at least $1$, that is, with $e_j - i \ge 1$, so $y$ keeps those with $e_j \ge i + 1$, and $z = w / y$ is the product of those with $e_j = i$. The new $w = y$ is the product of the $g_j$ with $p \nmid e_j$ and $e_j \ge i + 1$, and the new $c = c / y$ has the exponent $e_j - i - 1$ at them and has not changed elsewhere, which is the invariant for $i + 1$. The loop stops because $w$ has the factors with $e_j \ge i$ only, so $w = 1$ after $\max e_j$ passes at the latest. The pair $(z, i)$ lists the factors of multiplicity exactly $i$ with $p \nmid i$, since the multiplicities with $p \mid e_j$ do not occur in $w$. When $w = 1$, what remains of $c$ is the product of the $g_j^{e_j}$ with $p \mid e_j$. It has the derivative $0$, since every exponent is divisible by $p$, so the lemma gives a $p$-th root, which is the product of $g_j^{e_j/p}$, and the recursive call on it has smaller degree. Its pairs $(z, e)$ become $(z, pe)$. In the case $f' = 0$ all exponents are divisible by $p$ and the same argument applies. The multiplicities from the loop are not divisible by $p$ and those from the recursive calls are, so no exponent occurs twice. For the cost, $\sum_i \deg w_i = \sum_{p \nmid e_j} e_j \deg g_j \le n$ over the passes, each pass costs $O(n \deg w_i)$ operations for the gcd and the two divisions (Proposition P6.4.20 and the division with remainder), so the loop costs $O(n^2)$. The recursive call acts on a polynomial of degree at most $n/p$ and costs at most a quarter as much. $\square$

A run on the polynomial of the last examples shows the invariant at work.

**Example P6.11.11 (the run over $\mathbb{F}_3$).** Let $f = (x + 2)(x^2 + 1)^2 (x + 1)^3$ as before. Then $c = \gcd(f, f') = x^5 + x^3 + x^2 + 1$ and $w = f / c = x^3 + 2x^2 + x + 2 = (x + 2)(x^2 + 1)$.

| pass $i$ | $w$ | $c$ | $y = \gcd(w, c)$ | $z = w / y$ | output |
|---|---|---|---|---|---|
| 1 | $x^3 + 2x^2 + x + 2$ | $x^5 + x^3 + x^2 + 1$ | $x^2 + 1$ | $x + 2$ | $(x + 2, 1)$ |
| 2 | $x^2 + 1$ | $x^3 + 1$ | $1$ | $x^2 + 1$ | $(x^2 + 1, 2)$ |

Then $w = 1$ and $c = x^3 + 1 \ne 1$. Its derivative is $0$, its cube root is $x + 1$, and the recursive call on $x + 1$ returns $(x + 1, 1)$, which becomes $(x + 1, 3)$. The three pairs multiply to $f$.

After this step each factor $z$ is squarefree, and the next question is how to separate its irreducible factors by degree. A field with $q$ elements gives the key. Every element $\beta$ of a field with $q^k$ elements satisfies $\beta^{q^k} = \beta$, so the class of $x$ in $F[x]/(g)$, for $g$ irreducible of degree $k$, is a root of $x^{q^k} - x$, and $g$ divides that polynomial. The theorem says that this is the only way for an irreducible polynomial to divide $x^{q^d} - x$, up to the divisibility $k \mid d$.

**Theorem P6.11.12 (the polynomial $x^{q^d} - x$).** For each $d \ge 1$, the polynomial $x^{q^d} - x \in F[x]$ is the product of all monic irreducible polynomials in $F[x]$ whose degree divides $d$, each taken once.

**Example P6.11.13 ($q = 2$, $d = 2$ and $d = 4$).** Over $\mathbb{F}_2$, $x^4 + x = x(x + 1)(x^2 + x + 1)$, where the irreducible polynomials of degree dividing $2$ are $x$, $x + 1$ and $x^2 + x + 1$. For $d = 4$ the product $x^{16} + x$ has the $2$ irreducible polynomials of degree $1$, the $1$ of degree $2$ and the $3$ of degree $4$, namely $x^4 + x + 1$, $x^4 + x^3 + 1$ and $x^4 + x^3 + x^2 + x + 1$, and $2 + 2 \cdot 1 + 4 \cdot 3 = 16$ is the degree.

**Example P6.11.14 ($q = 3$, $d = 2$).** Over $\mathbb{F}_3$, $x^9 - x = x(x + 1)(x + 2)(x^2 + 1)(x^2 + x + 2)(x^2 + 2x + 2)$. The three quadratics are all the monic irreducible quadratics over $\mathbb{F}_3$, and $3 + 3 \cdot 2 = 9$.

**Corollary P6.11.15 (the count of irreducible polynomials).** Let $N_q(k)$ be the number of monic irreducible polynomials of degree $k$ over $\mathbb{F}_q$. Then $\sum_{k \mid d} k N_q(k) = q^d$ for each $d \ge 1$.

*Proof.* Compare degrees in the theorem. $\square$

**Example P6.11.16 (small counts).** The corollary with $q = 2$ gives $N_2(1) = 2$, then $2 + 2 N_2(2) = 4$ gives $N_2(2) = 1$, then $2 + 3 N_2(3) = 8$ gives $N_2(3) = 2$, then $2 + 2 + 4 N_2(4) = 16$ gives $N_2(4) = 3$. For $q = 3$ it gives $N_3(1) = 3$, $N_3(2) = 3$ and $N_3(3) = (27 - 3)/3 = 8$.

The theorem turns the sorting by degree into a gcd. If $f$ is squarefree and has no irreducible factor of degree below $d$, then $\gcd(x^{q^d} - x, f)$ is the product of the factors of $f$ of degree exactly $d$. Each of these gcds is cheap if the power is computed modulo $f$ and not in full, since $x^{q^d}$ has a huge degree.

**Algorithm P6.11.17 (distinct-degree factorization).** The input is a monic squarefree $f \in F[x]$ of positive degree. The output is a list of pairs $(g, d)$, where $g$ is the product of all irreducible factors of $f$ of degree $d$, for each $d$ that occurs.

```text
ddf(f):
    h := x;  rest := f;  d := 1;  out := []
    while 2d <= deg(rest):
        h := h^q mod rest                 # now h = x^(q^d) mod rest
        g := gcd(h - x, rest)
        if g != 1:
            append (g, d) to out
            rest := rest / g;  h := h mod rest
        d := d + 1
    if rest != 1: append (rest, deg(rest)) to out
    return out
```

**Theorem P6.11.18 (correctness and cost of the distinct-degree step).** The output of the algorithm is as specified. For $\deg f = n$ it uses at most $n/2$ passes, each with $O(\log q)$ products of polynomials modulo $\mathrm{rest}$ and one gcd, so $O(n^3 \log q)$ operations in $F$ with schoolbook arithmetic.

The last step splits the factors that have one degree $d$. There is no way to tell them apart by a gcd with a fixed polynomial, because the factors are exchanged by the symmetries of the situation. A random element breaks the symmetry. Let $g = g_1 \cdots g_r$ with $r \ge 2$ irreducible factors, each of degree $d$, and let $q$ be odd. By the Chinese remainder theorem the ring $F[x]/(g)$ is the product of the fields $K_i = F[x]/(g_i)$, each with $Q = q^d$ elements, and the nonzero elements of $K_i$ whose $(Q-1)/2$-th power is $1$ are the squares of $K_i$, half of them. A random $a$ is a square in some components and a nonsquare in others, and $\gcd(a^{(Q-1)/2} - 1, g)$ is the product of the $g_i$ in whose component $a$ is a nonzero square.

**Theorem P6.11.19 (the splitting step of Cantor and Zassenhaus).** Let $q$ be odd and $g \in F[x]$ monic squarefree, the product of $r \ge 2$ irreducible polynomials of degree $d$. Put $Q = q^d$ and $m = (Q-1)/2$. For $a \in F[x]$ let $s(a) = \gcd(a^m - 1, g)$. If $a$ is chosen uniformly among the $q^{rd}$ polynomials of degree less than $rd$, then
$$\Pr[\,s(a) \ne 1 \text{ and } s(a) \ne g\,] = 1 - \left(\frac{Q-1}{2Q}\right)^{r} - \left(\frac{Q+1}{2Q}\right)^{r} \ge \frac{4}{9}.$$

**Example P6.11.20 ($r = 2$, $Q = 25$).** For $g$ the product of two irreducible quadratics over $\mathbb{F}_5$ the probability is $1 - (24^2 + 26^2)/50^2 = 1248/2500 \approx 0.4992$, so $312$ of the $5^4 = 625$ polynomials $a$ of degree less than $4$ split $g$ and $313$ do not.

**Example P6.11.21 ($r = 3$, $Q = 3$).** For $g = x^3 - x = x(x - 1)(x + 1)$ over $\mathbb{F}_3$ the probability is $1 - (1/3)^3 - (2/3)^3 = 2/3$. So $18$ of the $27$ polynomials $a$ of degree less than $3$ split $g$. Here $m = 1$ and $s(a) = \gcd(a - 1, g)$ is the product of the factors $x - c$ with $a(c) = 1$. The nine failures are the polynomial $a = 1$, whose three values are all $1$, and the $2^3 = 8$ polynomials whose three values lie in $\{0, 2\}$.

A polynomial that fails is simply replaced by a new random one, so the algorithm is a loop whose expected number of passes is bounded by the probability.

**Algorithm P6.11.22 (equal-degree factorization).** The input is a monic squarefree $g \in F[x]$ with $q$ odd, all of whose irreducible factors have the degree $d$. The output is the list of these factors.

```text
edf(g, d):
    if deg(g) = d: return [g]
    repeat:
        a := a random polynomial of degree < deg(g)
        s := gcd(a^((q^d - 1)/2) mod g  -  1, g)
    until 0 < deg(s) < deg(g)
    return edf(s, d) + edf(g / s, d)
```

**Theorem P6.11.23 (cost of the equal-degree step).** If $g$ has $r$ irreducible factors, the expected number of passes of the repeat loop, over all the recursive calls together, is at most $9(r-1)/4$. Each pass uses $O(d \log q)$ products modulo a polynomial of degree at most $rd$, so the expected cost is $O(r d \cdot (rd)^2 \log q)$ operations in $F$ with schoolbook arithmetic.

Three steps make the complete factorization.

**Algorithm P6.11.24 (factorization over $\mathbb{F}_q$).** The input is a monic $f \in F[x]$ of positive degree $n$, with $q$ odd. For each $(z, e)$ in squarefree$(f)$, for each $(g, d)$ in ddf$(z)$, output each polynomial of edf$(g, d)$ with the exponent $e$.

**Theorem P6.11.25 (factoring over a finite field).** The algorithm outputs the factorization of $f$ into irreducible polynomials, and its expected cost is $O(n^3 \log q)$ operations in $F$ with schoolbook arithmetic.

Over $\mathbb{F}_2$ the exponent $(Q-1)/2$ is not an integer and the step needs another random element; Exercise 7 gives it.

### Proof

The three theorems left open each have one idea. For the polynomial $x^{q^d} - x$, the idea is to read each irreducible factor $g$ inside the field $F[x]/(g)$, where the Frobenius map $\beta \mapsto \beta^{q^d}$ is a ring homomorphism whose fixed points are easy to describe. For the distinct-degree step it is the invariant that the remainder $\mathrm{rest}$ has no irreducible factor of degree below $d$. For the splitting step it is the independence of the components, which the Chinese remainder theorem provides.

*Proof of the theorem on $x^{q^d} - x$.* Put $P = x^{q^d} - x$. Its derivative is $q^d x^{q^d - 1} - 1 = -1$, because $q^d = 0$ in $F$, so $\gcd(P, P') = 1$ and $P$ is squarefree by the theorem on the gcd with the derivative. By unique factorization (Theorem P6.3.113) $P$ is the product of the distinct monic irreducible polynomials that divide it, and it remains to show that an irreducible $g$ of degree $k$ divides $P$ if and only if $k \mid d$. Let $K = F[x]/(g)$, a field with $q^k$ elements, and let $\alpha$ be the class of $x$. The class of $P$ in $K$ is $\alpha^{q^d} - \alpha$, so $g \mid P$ if and only if $\alpha^{q^d} = \alpha$.

Suppose $k \mid d$. Each $\beta \in K$ satisfies $\beta^{q^k} = \beta$: for $\beta \ne 0$ this is Lagrange's theorem in the group $K^{\times}$ of order $q^k - 1$ (Corollary P6.1.49). Applying this $d/k$ times gives $\beta^{q^d} = \beta$, in particular for $\beta = \alpha$, so $g \mid P$.

Conversely suppose $\alpha^{q^d} = \alpha$. The map $\Phi : \beta \mapsto \beta^{q^d}$ is a ring homomorphism of $K$ to itself, as a power of the map of Theorem P6.3.27, since $q^d$ is a power of $p$. Its fixed points form a subring $L$ of $K$. The subring $L$ contains the image of $F$, because $a^{q} = a$ for $a \in F$ gives $a^{q^d} = a$, and it contains $\alpha$. Each element of $K$ is a polynomial in $\alpha$ with coefficients in $F$, so $L = K$, that is $\beta^{q^d} = \beta$ for each $\beta \in K$. Let $\gamma$ generate the cyclic group $K^{\times}$ (Theorem P6.3.64). Then $\gamma^{q^d - 1} = 1$, so its order $q^k - 1$ divides $q^d - 1$ (Lemma P6.1.48). Write $d = ak + r$ with $0 \le r < k$. Then $q^d - 1 = q^r (q^{ak} - 1) + (q^r - 1)$, and $q^k - 1$ divides $q^{ak} - 1$, so $q^k - 1$ divides $q^r - 1$. But $0 \le q^r - 1 < q^k - 1$, so $q^r - 1 = 0$ and $r = 0$, that is $k \mid d$. $\square$

*Proof of the theorem on the distinct-degree step.* The invariant at the top of the pass with index $d$ is that $\mathrm{rest}$ is $f$ divided by the product of the pairs already output, so it is squarefree and has no irreducible factor of degree less than $d$, and $h = x^{q^{d-1}} \bmod \mathrm{rest}$. At the start $d = 1$, $\mathrm{rest} = f$ and $h = x = x^{q^0}$ hold. In the pass, $h^q = x^{q^d}$ modulo $\mathrm{rest}$. Since $h - x$ and $x^{q^d} - x$ differ by a multiple of $\mathrm{rest}$, $\gcd(h - x, \mathrm{rest}) = \gcd(x^{q^d} - x, \mathrm{rest})$. By the theorem on $x^{q^d} - x$ and unique factorization this gcd is the product of the irreducible factors of $\mathrm{rest}$ of degree dividing $d$, and by the invariant these are the factors of degree exactly $d$. Removing them keeps the invariant, and replacing $h$ by $h \bmod \mathrm{rest}$ keeps $h \equiv x^{q^d}$ modulo the smaller polynomial. The loop ends when $\deg \mathrm{rest} < 2d$. Then every irreducible factor of $\mathrm{rest}$ has degree at least $d$ and two of them would have a product of degree at least $2d$, so $\mathrm{rest}$ is $1$ or irreducible, and the last line outputs it with its own degree. The loop runs at most $n/2$ times. In a pass, $h^q$ is computed by square and multiply with at most $2 \log_2 q$ products. A product of two polynomials of degree less than $n$ with its reduction modulo $\mathrm{rest}$ takes at most $2n^2$ multiplications in $F$, and the gcd takes at most $3(n + 1)^2$ by Proposition P6.4.20. So a pass costs $O(n^2 \log q)$ and the loop $O(n^3 \log q)$. $\square$

*Proof of the theorem of Cantor and Zassenhaus.* The ring $F[x]/(g)$ has $q^{rd}$ elements, and by the Chinese remainder theorem the map $a \mapsto (a \bmod g_1, \dots, a \bmod g_r)$ is a bijection from the polynomials of degree less than $rd$ to the product $K_1 \times \cdots \times K_r$ of the fields $K_i = F[x]/(g_i)$, each with $Q$ elements. So a uniformly chosen $a$ gives independent uniform components $a_1, \dots, a_r$.

Look at one field $K$ with $Q$ elements, $Q$ odd. The group $K^{\times}$ is cyclic of order $Q - 1$ with a generator $\gamma$. The element $\gamma^{m}$ with $m = (Q-1)/2$ has order $2$, and $y^2 = 1$ has at most two roots in $K$ by Corollary P6.3.58, so $\gamma^m = -1$, and $-1 \ne 1$ since $Q$ is odd. Hence $(\gamma^k)^m = (-1)^k$ for each $k$, which is $1$ for the $(Q-1)/2$ even exponents $k$ in $0, \dots, Q-2$ and $-1$ for the $(Q-1)/2$ odd ones. So for uniform $b \in K$ the value $b^m$ is $1$ with probability $(Q-1)/(2Q) = u$, is $-1$ with probability $u$, and is $0$ with probability $1/Q$, and $\Pr[b^m \ne 1] = 1 - u = (Q+1)/(2Q) = v$.

Now $g_i \mid a^m - 1$ if and only if $a_i^m = 1$ in $K_i$. Since the $g_i$ are pairwise coprime, $s(a) = \gcd(a^m - 1, g)$ is the product of the $g_i$ with $a_i^m = 1$. It equals $g$ when all the components give $1$, which has probability $u^r$, and it equals $1$ when none gives $1$, which has probability $v^r$, by independence. The two events exclude each other when $r \ge 1$, so the failure probability is $u^r + v^r$. For $r \ge 2$ and $0 \le u, v \le 1$, $u^r + v^r \le u^2 + v^2$, and $u^2 + v^2 = \frac{(Q-1)^2 + (Q+1)^2}{4Q^2} = \frac{Q^2 + 1}{2Q^2} = \frac{1}{2} + \frac{1}{2Q^2}$. This decreases with $Q$, and $Q \ge 3$ because $Q$ is odd and larger than $1$, so the failure probability is at most $\frac12 + \frac1{18} = \frac59$, and the success probability is at least $\frac49$. $\square$

*Proof of the theorem on the cost of the equal-degree step.* Every pass of the repeat loop, in any recursive call, acts on a polynomial that is the product of at least two irreducible factors of degree $d$, so it succeeds with probability at least $4/9$ by the theorem of Cantor and Zassenhaus applied to that polynomial, whatever happened before. A success splits one polynomial into two nonconstant parts, and a polynomial with $r$ irreducible factors needs exactly $r - 1$ successes in total to be split into $r$ pieces, since the splits form a binary tree with $r$ leaves. The passes form a sequence in which each pass succeeds with probability at least $4/9$, so the expected number of passes up to the $(r-1)$-st success is at most $(r - 1) \cdot 9/4$ (the waiting time for a success of a trial with probability at least $4/9$ has expectation at most $9/4$). One pass computes $a^{(Q-1)/2} \bmod g$ by square and multiply, with at most $2 \log_2 (Q/2) \le 2 d \log_2 q$ products modulo a polynomial of degree at most $rd$, each at most $2(rd)^2$ multiplications, and one gcd of at most $3(rd+1)^2$ multiplications. $\square$

*Proof of the theorem on factoring.* The first step gives the pairs $(z, e)$ with $z$ squarefree, and $f = \prod z^e$. For each $z$ the distinct-degree step gives the pairs $(g, d)$ with $z = \prod g$, and for each $g$ the equal-degree step gives its irreducible factors. Each irreducible factor of $z$ appears once, in the group of its degree, and it occurs in $f$ with the exponent $e$. For the cost, the squarefree step costs $O(n^2)$. The groups $g$ over all $z$ have total degree at most $n$, so the distinct-degree steps cost $O(n^3 \log q)$ in total (the bound $n/2$ passes at $O(n^2 \log q)$ each, summed over the polynomials $z$ whose degrees add to at most $n$, is still at most $O(n^3 \log q)$), and each equal-degree step on a group of degree $n_g$ has expected cost $O(n_g^3 \log q)$, which sums to $O(n^3 \log q)$. $\square$

### Examples

The run below follows the three steps on one polynomial over $\mathbb{F}_5$ whose factors have the degrees $1$, $2$, $2$ and $3$.

**Example P6.11.26 (distinct-degree factorization over $\mathbb{F}_5$).** Let $f = (x + 1)(x^2 + 2)(x^2 + x + 2)(x^3 + x + 1) = x^8 + 2x^7 + x^6 + 4x^5 + 3x^4 + 2x^2 + 4$. It is squarefree, since $\gcd(f, f') = 1$. The quadratics are irreducible because $-2 = 3$ is not a square modulo $5$ and the discriminant of $x^2 + x + 2$ is $1 - 8 = 2$, not a square either. The cubic has no root among $0, \dots, 4$.

| $d$ | $h = x^{5^d} \bmod \mathrm{rest}$ | $\gcd(h - x, \mathrm{rest})$ | new $\mathrm{rest}$ |
|---|---|---|---|
| 1 | $x^5$ | $x + 1$ | $x^7 + x^6 + 4x^4 + 4x^3 + x^2 + x + 4$ |
| 2 | $x^6 + x + 3$ | $x^4 + x^3 + 4x^2 + 2x + 4$ | $x^3 + x + 1$ |

At $d = 3$ the test $2d \le \deg \mathrm{rest}$ reads $6 \le 3$ and fails, so the loop ends. The leftover $x^3 + x + 1$ is irreducible, because a reducible cubic has a factor of degree $1$ and would have been found at $d = 1$. The output is $(x + 1, 1)$, $(x^4 + x^3 + 4x^2 + 2x + 4, 2)$ and $(x^3 + x + 1, 3)$. The degree-$2$ part is the product $(x^2 + 2)(x^2 + x + 2) = x^4 + x^3 + 4x^2 + 2x + 4$, as it should be.

**Example P6.11.27 (the splitting of the quadratic part).** Now $g = x^4 + x^3 + 4x^2 + 2x + 4$, with $d = 2$, $Q = 25$ and $m = 12$. Three choices of $a$ show the possible outcomes.

| $a$ | $a^{12} \bmod g$ | $\gcd(a^{12} - 1, g)$ | result |
|---|---|---|---|
| $x$ | $4$ | $1$ | no split |
| $x + 2$ | $1$ | $g$ | no split |
| $x^2 + x + 3$ | $x^3 + x^2 + 2x + 1$ | $x^2 + x + 2$ | split |

For $a = x$ the value $a^{12}$ is $4 = -1$, so $x$ is a nonsquare in both fields $F[x]/(x^2 + 2)$ and $F[x]/(x^2 + x + 2)$, and $\gcd(-2, g) = 1$. For $a = x + 2$ it is a square in both, and the gcd is all of $g$. For $a = x^2 + x + 3$ the polynomial $a^{12} - 1 = x^3 + x^2 + 2x = x(x^2 + x + 2)$ shares exactly the factor $x^2 + x + 2$ with $g$, which splits $g = (x^2 + x + 2)(x^2 + 2)$. A count over all $625$ polynomials of degree less than $4$ gives $313$ failures, which is the value $625 \cdot 1252/2500$ of the theorem.

### Exercises

Exercises 1 and 3 are hand runs of the squarefree and the distinct-degree step, and Exercise 6 applies the theorem on $x^{q^d} - x$ to a polynomial whose factors can be predicted. Exercise 4 turns that theorem into counts, and Exercise 5 tests the probability bound by counting. Exercise 2 counts the squarefree polynomials by a decomposition that mirrors the loop of the algorithm. Exercises 7 and 8 lead further: the splitting step for characteristic $2$, and a test for irreducibility.

1. [M20] Run the squarefree algorithm on $f = (x + 1)^2 (x + 3)^5$ over $\mathbb{F}_5$. Give $f$, $f'$, $\gcd(f, f')$, and the output.
2. [M25] Let $s_n$ be the number of squarefree monic polynomials of degree $n$ over $\mathbb{F}_q$. Show that each monic polynomial is $g^2 h$ for a unique pair of a monic $g$ and a squarefree monic $h$, deduce $s_n = q^n - q^{n-1}$ for $n \ge 2$, and check $s_2 = 6$ over $\mathbb{F}_3$ by listing.
3. [M20] Factor $x^5 + x + 1$ over $\mathbb{F}_2$ by the distinct-degree step. List $h$ and the gcd for $d = 1, 2$.
4. [M22] Use the corollary on counts to find the number of monic irreducible polynomials of degree $5$ and $6$ over $\mathbb{F}_2$, and of degree $4$ over $\mathbb{F}_3$.
5. [M22] Let $g = x(x - 1)$ over $\mathbb{F}_5$, $d = 1$. Count the polynomials $a$ of degree less than $2$ for which $\gcd(a^2 - 1, g)$ is $1$ or $g$, and compare with the theorem.
6. [M25] Factor $x^6 - 1$ over $\mathbb{F}_5$, over $\mathbb{F}_7$ and over $\mathbb{F}_{13}$. Explain, by the theorem on $x^{q^d} - x$, why the irreducible factors over $\mathbb{F}_5$ have degree at most $2$.
7. [M28] For $q = 2^k$ and $d \ge 1$, let $T(a) = a + a^2 + a^4 + \cdots + a^{2^{kd-1}}$ in $K = F[x]/(g_i)$ with $|K| = 2^{kd}$. Show that $T$ takes values in $\mathbb{F}_2$, takes each of the two values $2^{kd-1}$ times, and that $\gcd(T(a), g)$ splits a squarefree $g$ with $r \ge 2$ factors of degree $d$ with probability $1 - 2^{1-r} \ge 1/2$.
8. [M30] Prove the test for irreducibility of Rabin: a monic $f$ of degree $n$ over $\mathbb{F}_q$ is irreducible if and only if $x^{q^n} \equiv x \pmod f$ and $\gcd(x^{q^{n/\ell}} - x, f) = 1$ for each prime $\ell \mid n$.

### Lean

Mathlib has the pieces that the proofs use. It proves the product rule for the derivative (`Polynomial.derivative_mul`), that a polynomial is separable exactly when it is coprime to its derivative (`Polynomial.separable_def`), that the roots of $x^q - x$ over a finite field with $q$ elements are all its elements (`FiniteField.roots_X_pow_card_sub_X`), and that an irreducible polynomial of degree $k$ divides $x^{q^n} - x$ if and only if $k \mid n$ (`Irreducible.natDegree_dvd_iff_dvd_X_pow_card_pow_sub_X`). The three algorithms of this section and the probability bound of the splitting step are not in the project, so they are proved on paper only.

### Notes and history

The loop that gives each multiplicity in turn from $\gcd(f, f')$ is due to Yun, 1976. Berlekamp gave the first efficient algorithm for factoring over a finite field in 1967, with a matrix whose null space gives the factors, which Chapter 8 of this volume treats over $\mathbb{F}_2$. The random splitting of this section is due to Cantor and Zassenhaus, 1981, and it needs no linear algebra. TAOCP Section 4.6.2 treats the factorization modulo $p$ with both methods and the cost of the improvements, and Section 4.6.1 treats the squarefree part. `Sho09` develops the three steps in its chapter on polynomial arithmetic and finite fields, and `GaGe13` gives the cost with fast arithmetic in its chapter on factoring.
