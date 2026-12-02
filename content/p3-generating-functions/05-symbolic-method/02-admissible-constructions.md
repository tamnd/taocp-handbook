---
title: Admissible constructions and the dictionary
sources: [GKP94, Knu97, FlSe09]
reads_with: [GKP94:7.5, GKP94:7.6]
requires: [P3.1, P3.2, P3.3, P3.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Admissible constructions and the dictionary

### Statement

The constructions of Section 5.1 are useful only if the series of the result can be computed from the series of the parts. That is not automatic: a rule that looks at what the objects are, rather than at how many there are of each size, would give a series that depends on more than $A(z)$. Call a construction *admissible* when it does not look.

**Definition P3.5.23 (admissible construction).** A construction $\Phi$ that makes a class $\Phi(\mathcal A)$ from a class $\mathcal A$ (or $\Phi(\mathcal A, \mathcal B)$ from two classes) is *admissible* if the series of $\Phi(\mathcal A)$ is determined by the series of $\mathcal A$: there is a map $\varphi$ on series with $\Phi(\mathcal A)(z) = \varphi(A(z))$ for every class $\mathcal A$ in the domain of $\Phi$. For two classes, $\varphi$ is a map of two series.

Lean: no statement in the project (not yet stated).

**Example P3.5.24.** Let $\Phi(\mathcal A)$ be the class of the objects of $\mathcal A$ of even size, with the same sizes. It is admissible, with $\varphi(A) = \tfrac12 (A(z) + A(-z))$, the even part of Theorem P3.2.32.

**Example P3.5.25.** Let $\Phi(\mathcal A)$ be the objects of $\mathcal A$ that are sets of integers containing the integer $1$, for classes whose objects are sets or multisets of integers sized by their sum. This is not admissible. The partitions of $4$ into distinct parts are $4$ and $3+1$, and those into odd parts are $3+1$ and $1+1+1+1$; the two classes have the same series, but one object of the first contains a part $1$ and two objects of the second do. A rule that looks inside the objects is not a function of the counting sequence.

By the proposition of Section 5.1, a class is determined up to isomorphism by its series, so a construction that is defined by what it does to sizes only, and is compatible with isomorphism, is admissible for free. The content of the theorems below is not that the constructions are admissible but what the maps $\varphi$ are. Two of them are the rules of Section 1.3. The new ones need a product with infinitely many factors, which has to be given a meaning first, and it has one only when almost all of each factor is $1$.

**Lemma P3.5.26 (infinite products).** Let $F_1, F_2, \dots$ be series such that $F_n - 1$ has order at least $n$, that is, $[z^j]F_n = [j = 0]$ for $j < n$. For each $m$ the coefficient $[z^m]\,F_1 F_2 \cdots F_N$ is the same for all $N \ge m$. Call this common value the coefficient of $z^m$ in the series $\prod_{n \ge 1} F_n$. Then:

1. $\prod_{n \ge 1} F_n \cdot \prod_{n \ge 1} G_n = \prod_{n \ge 1} F_n G_n$ for two such families.
2. $\ln \prod_{n \ge 1} F_n = \sum_{n \ge 1} \ln F_n$ (each $F_n$ has constant term $1$, so its logarithm is defined), where the sum on the right has finitely many nonzero terms in each coefficient.

Lean: no statement in the project (not yet stated).

**Example P3.5.27.** The product $\prod_{n \ge 1}(1 + z^n) = (1+z)(1+z^2)(1+z^3)\cdots$ meets the condition, since $(1 + z^n) - 1 = z^n$. Its coefficient of $z^4$ is already fixed by $(1+z)(1+z^2)(1+z^3)(1+z^4)$, and equals $2$ (from $z^4$ and $z \cdot z^3$). This is the number of partitions of $4$ into distinct parts.

**Example P3.5.28.** The product $\prod_{n \ge 1}(1 - z^n)^{-a_n}$ meets the condition for any numbers $a_n \ge 0$, because $(1 - z^n)^{-a_n} = 1 + a_n z^n + \cdots$ is $1$ modulo $z^n$. The factors with $a_n = 0$ are $1$. This is the product that will count multisets.

Now the dictionary for classes without labels. It has the sum, the product and the sequence of Chapter 1; the multiset and the powerset, which are products over the sizes; and the cycle, which needs the Euler function $\varphi(k)$, the number of integers $r$ with $1 \le r \le k$ that have no common factor with $k$.

**Theorem P3.5.29 (the dictionary for unlabelled classes).** Let $\mathcal A$ and $\mathcal B$ be classes. In items 2 to 4 let $\mathcal A$ have no object of size $0$.

1. $(\mathcal A + \mathcal B)(z) = A(z) + B(z)$ and $(\mathcal A \times \mathcal B)(z) = A(z) B(z)$.
2. $\mathrm{Seq}_k(\mathcal A)$ has the series $A(z)^k$ and $\mathrm{Seq}(\mathcal A)$ has the series $1/(1 - A(z))$. With a variable $u$ that marks the number of components, the series of $\mathrm{Seq}(\mathcal A)$ is $1/(1 - uA(z))$.
3. $\mathrm{MSet}(\mathcal A)$ has the series $\prod_{n \ge 1} (1 - z^n)^{-a_n}$ and $\mathrm{PSet}(\mathcal A)$ has the series $\prod_{n \ge 1}(1 + z^n)^{a_n}$.
4. $\mathrm{Cyc}_k(\mathcal A)$ has the series $\dfrac1k \sum_{d \mid k} \varphi(k/d)\, A(z^{k/d})^d$, and $\mathrm{Cyc}(\mathcal A)$ has the series
$$\sum_{k \ge 1} \frac{\varphi(k)}{k} \ln \frac{1}{1 - A(z^k)}.$$

Lean: no statement in the project (not yet stated). The ingredients are in Mathlib: `Nat.sum_totient` for $\sum_{d \mid n}\varphi(d) = n$, and Burnside's lemma `MulAction.sum_card_fixedBy_eq_card_orbits_mul_card_group`, which counts orbits as the proof of item 4 does (proved in Mathlib).

The sum, product and sequence are the rules of Section 1.3, and items 3 and 4 are the new content. The reasoning for a multiset is that a multiset is an independent choice for each size $n$ of a multiset of the $a_n$ objects of that size, and the number of multisets of $j$ objects drawn from $a_n$ kinds is a binomial coefficient. The reasoning for a cycle is that rotating a list of $k$ components is a way of identifying lists, and a count of the identified objects must take into account the lists that the rotation leaves alone.

**Example P3.5.30 (partitions of integers).** The class $\mathcal P$ of Section 5.1 with $p_n = 1$ for $n \ge 1$ has $\mathrm{MSet}(\mathcal P)$ with the series $\prod_{n \ge 1} (1 - z^n)^{-1}$. The first coefficients, found by multiplying the factors out to $z^8$, are $1, 1, 2, 3, 5, 7, 11, 15, 22$. For $n = 5$ they list as $5$, $41$, $32$, $311$, $221$, $2111$, $11111$, seven partitions.

**Example P3.5.31 (binary necklaces).** For $\mathcal A = \mathcal Z + \mathcal Z$, $A(z) = 2z$, so $A(z^{k/d})^d = 2^d z^k$ and item 4 gives the number of necklaces with $k$ beads
$$\frac1k \sum_{d \mid k} \varphi(k/d)\, 2^d.$$
For $k = 4$ this is $(\varphi(4) \cdot 2 + \varphi(2) \cdot 4 + \varphi(1) \cdot 16)/4 = (4 + 4 + 16)/4 = 6$, and for $k = 6$ it is $(2 \cdot 2 + 2 \cdot 4 + 1 \cdot 8 + 64)/6 = 14$. The values for $k = 1, \dots, 8$ are $2, 3, 4, 6, 8, 14, 20, 36$, and the necklaces of Section 5.1 for $k = 4$ are the six counted.

**Example P3.5.32 (one kind of bead).** For $\mathcal A = \mathcal Z$ there is one necklace with $n$ beads, whatever $n$ is. The formula agrees, and it uses a fact of number theory. The coefficient of $z^n$ in $\sum_k \frac{\varphi(k)}{k}\ln\frac{1}{1-z^k}$ is $\sum_{k \mid n}\frac{\varphi(k)}{k}\cdot\frac{k}{n}$, because $\ln\frac{1}{1 - z^k} = \sum_{j} z^{kj}/j$ and $kj = n$ means $j = n/k$. This is $\frac1n\sum_{k \mid n}\varphi(k) = 1$.

The multiset and powerset series can be put in a second form, which is the one that explains the labelled results below: the logarithm turns the product into a sum.

**Theorem P3.5.33 (exponential forms).** For a class $\mathcal A$ with no object of size $0$,
$$\mathrm{MSet}(\mathcal A)(z) = \exp\Bigl(\sum_{k \ge 1} \frac{A(z^k)}{k}\Bigr), \qquad \mathrm{PSet}(\mathcal A)(z) = \exp\Bigl(\sum_{k \ge 1} \frac{(-1)^{k-1} A(z^k)}{k}\Bigr).$$
With a variable $u$ that marks the number of components (counted with multiplicity), the two series are $\exp\bigl(\sum_{k \ge 1} u^kA(z^k)/k\bigr)$ and $\exp\bigl(\sum_{k \ge 1} (-1)^{k-1}u^kA(z^k)/k\bigr)$.

Lean: no statement in the project (not yet stated).

In the labelled case the sets will have the series $\exp \widehat A$, and here the first term $k = 1$ of the sum is $A(z)$. The terms with $k \ge 2$ are the correction that the symmetry of equal components makes necessary.

**Example P3.5.34 (pairs).** Take the coefficient of $u^2$ in the marked series of the multisets, $\exp\bigl(\sum_k u^k A(z^k)/k\bigr)$. It is $\tfrac12 A(z)^2 + \tfrac12 A(z^2)$. So the multisets of two components have the series $\tfrac12\bigl(A(z)^2 + A(z^2)\bigr)$, and the sets of two components $\tfrac12\bigl(A(z)^2 - A(z^2)\bigr)$. The reading is direct: the ordered pairs $(x, y)$ count each pair $\{x, y\}$ with $x \ne y$ twice and each pair $\{x, x\}$ once; the pairs with $x = x$ have the series $A(z^2)$. For $\mathcal A = \mathcal Z + \mathcal Z$ the first is $\tfrac12(4z^2 + 2z^2) = 3z^2$, and the multisets of size $2$ are $\mathsf{aa}, \mathsf{ab}, \mathsf{bb}$.

**Example P3.5.35 (distinct and odd parts).** Euler's theorem says that the partitions of $n$ into distinct parts and the partitions of $n$ into odd parts are equinumerous. Item 3 gives $\prod (1 + z^n)$ for the first. For the second, the class of the odd integers has $a_n = [n \text{ odd}]$, so $\prod_{n \text{ odd}}(1 - z^n)^{-1}$. These products are equal, since $1 + z^n = (1 - z^{2n})/(1 - z^n)$ and the factors $1 - z^{2n}$ cancel against the even factors of the denominator. For $n = 8$ there are $6$ partitions in each class: $8$, $71$, $62$, $53$, $521$, $431$ with distinct parts, and $71$, $53$, $5111$, $3311$, $311111$, $11111111$ with odd parts.

The labelled constructions behave better, because the labels remove every symmetry. The dictionary is the one of Chapter 4, extended from products to sets and cycles.

**Theorem P3.5.36 (the dictionary for labelled classes).** Let $\mathcal A$ and $\mathcal B$ be labelled classes, with $a_0 = 0$ in items 2 to 4.

1. $\widehat{(\mathcal A + \mathcal B)} = \widehat A + \widehat B$ for the disjoint union, and $\widehat{(\mathcal A \star \mathcal B)} = \widehat A\,\widehat B$.
2. $\mathrm{Seq}_k(\mathcal A)$ has the series $\widehat A^{\,k}$ and $\mathrm{Seq}(\mathcal A)$ has the series $1/(1 - \widehat A)$.
3. $\mathrm{Set}_k(\mathcal A)$ has the series $\widehat A^{\,k}/k!$ and $\mathrm{Set}(\mathcal A)$ has the series $\exp \widehat A$.
4. $\mathrm{Cyc}_k(\mathcal A)$ has the series $\widehat A^{\,k}/k$ and $\mathrm{Cyc}(\mathcal A)$ has the series $\ln \dfrac{1}{1 - \widehat A}$.

With a variable $u$ that marks the number of components, the three series of items 2 to 4 become $1/(1 - u\widehat A)$, $\exp(u\widehat A)$ and $\ln \dfrac{1}{1 - u\widehat A}$.

Lean: no statement in the project (not yet stated).

Compare the unlabelled and the labelled sets. The unlabelled series is a product over sizes, with the correction terms of the exponential form; the labelled series is $\exp\widehat A$ with no correction, because $k$ components on disjoint label sets are always $k$ different objects, so ordering them gives exactly $k!$ lists. This is the observation that Section 5.1 made, and it is the whole proof of items 3 and 4.

**Example P3.5.37 (cycle notation).** Take $\mathcal A = \mathrm{Cyc}(\mathcal Z)$, with $\widehat A = \ln\frac{1}{1-z}$. A permutation is a set of cycles, so the series of the permutations is $\exp\bigl(\ln\frac1{1-z}\bigr) = \frac1{1-z}$, whose coefficient times $n!$ is $n!$. The dictionary derives the count $n!$ from the description of a permutation by its cycles.

**Example P3.5.38 (derangements).** A derangement is a permutation with no cycle of length $1$, that is, a set of cycles each of length at least $2$. The series of a cycle of length at least $2$ is $\ln\frac1{1-z} - z$, so the derangements have $\exp\bigl(\ln\frac1{1-z} - z\bigr) = \frac{e^{-z}}{1-z}$. This is Theorem P3.4.13, obtained here in one line.

**Example P3.5.39 (odd and even cycles).** The permutations of $n$ whose cycles all have odd length have the series $\exp\bigl(\sum_{k \text{ odd}} z^k/k\bigr)$. Since $\sum_{k \text{ odd}} z^k/k = \tfrac12\bigl(L(z) - L(-z)\bigr)$, where $L(z) = \sum z^k/k = \ln\frac1{1-z}$ is the series of Section 2.1, the exponential is $\sqrt{(1+z)/(1-z)}$. Its coefficients times $n!$ are $1, 1, 1, 3, 9, 45, 225, 1575$ for $n = 0, \dots, 7$. For $n = 3$ they are the identity and the two $3$-cycles of $\{1, 2, 3\}$, and for $n = 4$ the identity and the eight $3$-cycles, $1 + 8 = 9$.

**Theorem P3.5.40 (permutations by the number of cycles).** The number of permutations of an $n$-set with exactly $k$ cycles is $c(n, k) = n!\,[z^n]\,\dfrac1{k!}\Bigl(\ln\dfrac1{1-z}\Bigr)^k$, and the polynomials satisfy
$$\sum_{k} c(n, k)\,u^k = u(u+1)(u+2)\cdots(u+n-1).$$

Lean: Mathlib defines `Nat.stirlingFirst`, the number of permutations with a given number of cycles; the project does not state the series.

The first formula is the series of $\mathrm{Set}_k(\mathrm{Cyc}(\mathcal Z))$. The second one comes from the marked series $\exp(uL) $ and a differential equation, which is how a closed form for a series with a symbolic exponent is found.

**Example P3.5.41.** For $n = 4$ the polynomial is $u(u+1)(u+2)(u+3) = u^4 + 6u^3 + 11u^2 + 6u$, so $c(4, 1) = 6$, $c(4, 2) = 11$, $c(4, 3) = 6$ and $c(4, 4) = 1$. The six permutations with one cycle are the $3! = 6$ cyclic orders of four labels, and the six with three cycles are the transpositions, $\binom42$.

**Example P3.5.42.** For $n = 5$ the polynomial is $u^5 + 10u^4 + 35u^3 + 50u^2 + 24u$. The coefficient $c(5, 2) = 50$ is the coefficient of $z^5$ in $\tfrac12 L^2$, which is $\tfrac1{2}\cdot 2\bigl(\tfrac14 + \tfrac12\cdot\tfrac13\bigr) = \tfrac5{12}$, times $5! = 120$.

### Proof

The lemma on infinite products is a matter of where a change can occur. Multiplying a series by $F_N$ with $N > m$ changes only coefficients of order at least $N$, because the difference is $P(F_N - 1)$, which has order at least $N$; so $[z^m]$ does not change.

*Proof.* For $N \ge m$ and any $N' > N$,
$$[z^m]\,F_1 \cdots F_{N'} - [z^m]\,F_1 \cdots F_N = [z^m]\,(F_1 \cdots F_N)\bigl(F_{N+1}\cdots F_{N'} - 1\bigr).$$
The product $F_{N+1}\cdots F_{N'}$ is $1$ modulo $z^{N+1}$, because each factor is, and a product of series that are $1$ modulo $z^{N+1}$ is $1$ modulo $z^{N+1}$. So the last factor has order at least $N + 1 > m$, and the coefficient of $z^m$ in the product is $0$. This proves the stability. For item 1, $[z^m]$ of a product of two series depends only on their coefficients up to $z^m$, so for $N \ge m$ it is $[z^m]\bigl((F_1\cdots F_N)(G_1 \cdots G_N)\bigr) = [z^m]\,\prod_{n \le N} F_nG_n$, which is the coefficient of the product $\prod F_nG_n$. For item 2 the same remark applies to $\ln$ of a series, since $[z^m]\ln G$ depends only on $[z^j]G$ for $j \le m$, and for a finite product $\ln(F_1\cdots F_N) = \ln F_1 + \dots + \ln F_N$ by Theorem P3.2.28 (the rule $e^{H_1+H_2} = e^{H_1}e^{H_2}$ read through the logarithm). Each $\ln F_n$ has order at least $n$, because $\ln(1 + w) = w - w^2/2 + \cdots$ has the order of $w$; so in the coefficient of $z^m$ the terms with $n > m$ vanish, and the sum is finite. $\square$

The dictionary for unlabelled classes is proved item by item. Items 1 and 2 are the rules of Section 1.3, repeated so that every step is in one place.

*Proof.* Item 1 is Theorem P3.1.40. For item 2, the lists of length $k$ form the $k$-fold product, with the series $A^k$ by the product rule; the lists of length $0$ have the series $1$. The series $A^k$ has order at least $k$, because $A$ has no constant term, so only the terms with $k \le n$ contribute to $[z^n]$, and $\mathrm{Seq}(\mathcal A)$ has the series $S = \sum_{k \ge 0} A^k$. For each $N$, $(1 - A)\sum_{k=0}^{N} A^k = 1 - A^{N+1}$. For $N \ge n$ the series $A^{N+1}$ has order above $n$, so $[z^n]\,(1 - A)S = [n = 0]$ for every $n$, that is $(1 - A)S = 1$. To mark components by $u$, give each component a factor $u$: the lists of length $k$ then contribute $u^kA^k$, and $\sum_k (uA)^k = 1/(1 - uA)$ by the same argument with $uA$ in place of $A$.

For item 3, a multiset $m$ is a family $(m_n)_{n \ge 1}$, where $m_n$ is the restriction of $m$ to $\mathcal A_n$: a multiset of objects of size $n$. Conversely any family with finitely many nonempty members gives a multiset. If $m_n$ has $j_n$ members counted with multiplicity, the size is $\sum_n n j_n$. The number of multisets of $j$ members drawn from a set of $a_n$ objects is $\binom{a_n + j - 1}{j}$, by the stars and bars count: write the members in order of the objects with a bar between consecutive objects, which is a word with $j$ stars and $a_n - 1$ bars. By Theorem P3.1.18 on negative powers of $1 - w$, $\sum_{j \ge 0}\binom{a_n + j - 1}{j}w^j = (1 - w)^{-a_n}$ for $a_n \ge 1$, and for $a_n = 0$ the sum is $1$ because only $j = 0$ occurs. Put $w = z^n$: the series of the multisets of size-$n$ objects, with size $nj_n$, is $(1 - z^n)^{-a_n}$. A multiset of size $N$ uses only objects of size at most $N$ (a component of size $0$ does not occur), so it is a tuple $(m_1, \dots, m_N)$ of independent multisets, and by the product rule applied $N$ times, $[z^N]\mathrm{MSet}(\mathcal A)(z) = [z^N]\prod_{n=1}^{N}(1 - z^n)^{-a_n}$. By the lemma this is $[z^N]\prod_{n \ge 1}(1 - z^n)^{-a_n}$. For sets the same argument applies with the number of $j$-element subsets of an $a_n$-element set, $\binom{a_n}{j}$, and the binomial theorem gives $(1 + z^n)^{a_n}$.

For item 4, write $\mathrm{Cyc}_k(\mathcal A)$ as the set of the orbits of the rotation $\rho(x_1, \dots, x_k) = (x_2, \dots, x_k, x_1)$ on $\mathrm{Seq}_k(\mathcal A)$. The rotation preserves the size, so the cycles of size $n$ are the orbits in the set $X_n$ of the lists of length $k$ and size $n$. Three steps give the count.

First, a counting formula for orbits. Let $F_r$ be the number of lists $x \in X_n$ with $\rho^r(x) = x$, for $0 \le r < k$. Since $\rho^k$ is the identity, the orbit of $x$ is $O = \{\rho^r(x) : 0 \le r < k\}$, and the set $H = \{r : \rho^r(x) = x\}$ of $x$ has $k/|O|$ elements. Indeed, the map $r \mapsto \rho^r(x)$ from $\{0, \dots, k-1\}$ onto $O$ has all its fibres of the size $|H|$: since $\rho^r(x) = \rho^s(x)$ if and only if $\rho^{r-s}(x) = x$, with $r - s$ taken modulo $k$, the fibre over $\rho^s(x)$ is the set of the $s + h$ modulo $k$ with $h \in H$, which has $|H|$ elements. So $k = |O|\,|H|$. Count the pairs $(r, x)$ with $\rho^r(x) = x$ in two ways:
$$\sum_{r=0}^{k-1} F_r = \sum_{x \in X_n} \frac{k}{|O(x)|} = k \sum_{O} \sum_{x \in O}\frac{1}{|O|} = k \cdot \#\{\text{orbits}\}.$$
So the number of cycles of size $n$ is $\frac1k\sum_r F_r$.

Second, the lists fixed by $\rho^r$. Let $g = \gcd(r, k)$, with $g = k$ for $r = 0$. The condition $\rho^r(x) = x$ says $x_{i+r} = x_i$ for all $i$, indices taken modulo $k$. Because $g$ is an integer combination of $r$ and $k$, the shifts by multiples of $r$ modulo $k$ are exactly the shifts by multiples of $g$. So the condition says $x_{i+g} = x_i$ for all $i$, which means that $x$ is determined by $(x_1, \dots, x_g)$, repeated $k/g$ times, and any $(x_1, \dots, x_g)$ is allowed. The size of $x$ is $(k/g)(|x_1| + \dots + |x_g|)$. So the lists fixed by $\rho^r$ have the series $\sum z^{(k/g)(|x_1| + \dots + |x_g|)} = A(z^{k/g})^g$.

Third, the number of $r$ with a given $g$. The $r \in \{0, \dots, k-1\}$ with $\gcd(r, k) = g$, where $g \mid k$, are $r = gs$ with $0 \le s < k/g$ and $\gcd(s, k/g) = 1$, and there are $\varphi(k/g)$ of them (for $g = k$ the single value $r = 0$, and $\varphi(1) = 1$). Summing the series of the fixed lists over $r$ and dividing by $k$ gives the series of $\mathrm{Cyc}_k(\mathcal A)$:
$$\frac1k\sum_{g \mid k}\varphi(k/g)\,A(z^{k/g})^g.$$
For the union over $k$, write $e = k/g$ and sum over $e \ge 1$ and $g \ge 1$, so that $k = eg$ is determined:
$$\sum_{k \ge 1}\frac1k\sum_{g \mid k}\varphi(k/g)A(z^{k/g})^g = \sum_{e \ge 1}\frac{\varphi(e)}{e}\sum_{g \ge 1}\frac{A(z^e)^g}{g} = \sum_{e \ge 1}\frac{\varphi(e)}{e}\ln\frac1{1 - A(z^e)}.$$
The rearrangement is legitimate because $A(z^e)^g$ has order at least $eg$, so only the finitely many pairs with $eg \le n$ reach the coefficient of $z^n$, and $\sum_g w^g/g = \ln\frac1{1-w}$ by Definition P3.2.11 with $w = A(z^e)$, which has constant term $0$. $\square$

The exponential forms follow by taking logarithms, with the lemma to cross to the infinite product.

*Proof.* By the lemma, $\ln\prod_{n \ge 1}(1 - z^n)^{-a_n} = \sum_{n \ge 1}a_n\ln\frac1{1 - z^n}$, because $\ln(F^{-1}) = -\ln F$ and $\ln F^{a} = a\ln F$ for $F = 1 - z^n$ by Theorem P3.2.28. Now $\ln\frac1{1-z^n} = \sum_{j \ge 1}z^{nj}/j$ by Definition P3.2.11 with $z$ replaced by $z^n$ (the composition of Definition P3.2.22). Interchange the sums, which is allowed because the term $z^{nj}$ has order $nj$ and only finitely many $(n, j)$ have $nj \le m$:
$$\sum_{n \ge 1}a_n\sum_{j \ge 1}\frac{z^{nj}}{j} = \sum_{j \ge 1}\frac1j\sum_{n \ge 1}a_nz^{nj} = \sum_{j \ge 1}\frac{A(z^j)}{j}.$$
Since $e^{\ln G} = G$ for $G$ with constant term $1$ (Theorem P3.2.28), $\mathrm{MSet}(\mathcal A) = \exp\sum_j A(z^j)/j$. For sets, $\ln(1 + z^n) = \sum_{j \ge 1}(-1)^{j-1}z^{nj}/j$ gives the same computation with the signs. To mark the components, give a multiset of $j$ objects of size $n$ the weight $u^jz^{nj}$; the count of item 3 of Theorem P3.5.29 then gives the factor $(1 - uz^n)^{-a_n}$ (or $(1 + uz^n)^{a_n}$ for sets), a series in $z$ whose coefficients are polynomials in $u$, and the computation above with $uz^n$ in place of $z^n$ turns $\sum_j z^{nj}/j$ into $\sum_j u^jz^{nj}/j$ and $A(z^j)$ into $u^jA(z^j)$. For the two components example, the coefficient of $u^2$ in $\exp(uA + u^2A(z^2)/2 + \cdots)$ is $\tfrac12A^2 + \tfrac12A(z^2)$ since $u^2$ arises from $(uA)^2/2$ and from $u^2A(z^2)/2$. $\square$

The labelled dictionary needs the labelled product of Chapter 4 and one fact about symmetry.

*Proof.* Item 1: the sum is a disjoint union, so the counts add; the product is Theorem P3.4.24. For item 2, a list of $k \ge 1$ pairs $((S_1, \alpha_1), \dots, (S_k, \alpha_k))$ with the $S_i$ disjoint and of union $S$ is a first pair $(S_1, \alpha_1)$ followed by a list of $k - 1$ pairs on the remaining labels $S \setminus S_1$. So $\mathrm{Seq}_k(\mathcal A) = \mathcal A \star \mathrm{Seq}_{k-1}(\mathcal A)$, by the definition of the labelled product, and by induction on $k$ with $\mathrm{Seq}_0$ having the series $1$, the series of $\mathrm{Seq}_k(\mathcal A)$ is $\widehat A^{\,k}$. The series $\widehat A^{\,k}$ has order at least $k$, so the series of $\mathrm{Seq}(\mathcal A)$ is $\sum_k\widehat A^{\,k}$, and the argument of item 2 above shows it is $1/(1 - \widehat A)$.

Item 3 is where the labels matter. Map a list in $\mathrm{Seq}_k(\mathcal A)[S]$ to the set of its $k$ pairs. The pairs of a list are pairwise different, because their label sets are nonempty and pairwise disjoint. So the image is a set of exactly $k$ elements, and every set in $\mathrm{Set}_k(\mathcal A)[S]$ is the image of exactly $k!$ lists, its elements in the $k!$ possible orders. Hence $|\mathrm{Seq}_k(\mathcal A)[S]| = k!\,|\mathrm{Set}_k(\mathcal A)[S]|$, and the series of $\mathrm{Set}_k(\mathcal A)$ is $\widehat A^{\,k}/k!$. Summing over $k$ gives $\sum_k\widehat A^{\,k}/k! = \exp\widehat A$, the composition of $E$ and $\widehat A$ of Definition P3.2.22.

Item 4 uses the rotation. Map a list to its cycle. If $0 < r < k$, then the first pair of $\rho^r(x)$ is the pair $(S_{r+1}, \alpha_{r+1})$, which differs from $(S_1, \alpha_1)$ because $S_{r+1}$ and $S_1$ are disjoint and nonempty. So $\rho^r(x) \ne x$, the $k$ rotations of a list are $k$ different lists, and every cycle is the image of exactly $k$ lists. Hence $|\mathrm{Cyc}_k(\mathcal A)[S]| = |\mathrm{Seq}_k(\mathcal A)[S]|/k$ and the series is $\widehat A^{\,k}/k$. Summing over $k \ge 1$ gives $\sum_{k \ge 1}\widehat A^{\,k}/k$. This equals $\ln\frac1{1-\widehat A}$: both series have constant term $0$, and both have the derivative $\widehat A\,'/(1 - \widehat A)$, since $\bigl(\widehat A^{\,k}/k\bigr)' = \widehat A^{\,k-1}\widehat A\,'$ and $\sum_{k \ge 1}\widehat A^{\,k-1} = 1/(1 - \widehat A)$, and the chain rule gives the derivative of the logarithm. A series with a given derivative and constant term is unique.

For the marked series, a structure with $k$ components carries the weight $u^k$, so the series are $\sum_k u^k\widehat A^{\,k}$, $\sum_k u^k\widehat A^{\,k}/k!$ and $\sum_{k \ge 1}u^k\widehat A^{\,k}/k$, which are the three series with $\widehat A$ replaced by $u\widehat A$. $\square$

The theorem on permutations needs the series $\exp(uL)$, in which $u$ is a symbol, and the differential equation of the exponential.

*Proof.* The permutations with $k$ cycles are the structures of $\mathrm{Set}_k(\mathrm{Cyc}(\mathcal Z))$, so by item 3 their series is $L^k/k!$ with $L = \ln\frac1{1-z}$, which gives the first formula. Summed with weights $u^k$ the series is $F = \exp(uL)$, with coefficients that are polynomials in $u$. By Theorem P3.2.28, $F' = uL'F$, and $L' = 1/(1-z)$, so $(1 - z)F' = uF$. The coefficient of $z^n$ in this equation reads $(n+1)f_{n+1} - nf_n = uf_n$, that is $f_{n+1} = \frac{u + n}{n+1}f_n$, with $f_0 = 1$. So $f_n = u(u+1)\cdots(u+n-1)/n!$, and $n!f_n = \sum_kc(n, k)u^k$ is the stated product. $\square$

### Examples

The dictionary is used by writing a description and then reading off the series. Three descriptions that give new numbers show the procedure.

**Example P3.5.43 (partitions with parts of two kinds).** Let a partition be a multiset of parts $k$ in which each integer $k$ may appear in two colours. The class of parts has $a_k = 2$ for $k \ge 1$, so the series is $\prod_{n \ge 1}(1 - z^n)^{-2}$. Its coefficients are $1, 2, 5, 10, 20, 36, 65, 110$. For $n = 2$ the five objects are $2$ in either colour and $1 + 1$ with colours $\mathsf{aa}$, $\mathsf{ab}$, $\mathsf{bb}$.

**Example P3.5.44 (a cyclic arrangement with a pointer).** The labelled structures $\mathrm{Cyc}(\mathcal Z) \star \mathcal Z$ on an $n$-set are a cyclic order of $n-1$ labels and a distinguished label, so there are $n\,(n-2)!$ of them for $n \ge 2$. The series is $z\ln\frac1{1-z}$, and the coefficient of $z^n$ is $\frac1{n-1}$, so the count is $n!/(n-1) = n\,(n-2)!$. For $n = 4$ this is $4 \cdot 2 = 8$: a distinguished label and one of the two cyclic orders of the other three.

**Example P3.5.45 (surjections again).** The surjections from an $n$-set onto an $m$-set are the structures of $\mathrm{Seq}_m(\mathrm{Set}_{\ge 1}(\mathcal Z))$, the list of the $m$ nonempty fibres in the order of the target. By items 2 and 3 the series is $(e^z - 1)^m$, which is Corollary P3.4.30. The first block method of Theorem P3.4.33 is the equation $F' = \widehat A\,'F$ of $F = \exp\widehat A$, which follows from the derivative rule of Theorem P3.2.28.

### Exercises

Exercises 1, 2 and 9 apply the formulas for multisets and cycles to counts that can be checked by hand; exercise 9 also gives a proof of Fermat's little theorem. Exercises 3 and 4 manipulate the infinite products, 5 to 8 and 11 apply the labelled dictionary to permutations, and 7 and 11 connect it with the Stirling numbers. Exercise 10 is the combinatorial meaning of the derivative of a labelled series and is the best test of the proof that sets have the series $\exp\widehat A$.

1. [10] Find the series of $\mathrm{MSet}(\mathcal A)$ and $\mathrm{PSet}(\mathcal A)$ for a class $\mathcal A$ with three objects of size $1$ and none of other positive sizes, and find the number of multisets of size $4$.
2. [M15] Find the number of necklaces with $4$ beads and with $6$ beads in three colours.
3. [M20] Prove Euler's theorem on distinct and odd parts from the products, and check $n = 8$ by listing the partitions of $8$ into distinct parts and into odd parts.
4. [M20] Prove that $\mathrm{PSet}(\mathcal A)(z) = \mathrm{MSet}(\mathcal A)(z)\big/\mathrm{MSet}(\mathcal A)(z^2)$, and give the bijection behind it: each multiset is a set together with the doubled copy of a multiset.
5. [M25] Find the number of permutations of an $n$-set all of whose cycles have even length, for $n = 2m$, in closed form, and compute the values for $n = 2, 4, 6$.
6. [M24] Show that the number of permutations of $2m$ points with all cycles odd equals the number with all cycles even, and that the number for $2m + 1$ points is $2m + 1$ times the number for $2m$.
7. [M25] Use the theorem on the number of cycles to compute the row $n = 5$ of $c(n, k)$ and check that it sums to $120$.
8. [M25] Let $a_n$ be the number of permutations of an $n$-set whose cycles have length $1$ or $3$ (the permutations with $\sigma^3 = \mathrm{id}$). Find the series, a recurrence for $a_n$, and the values $a_0, \dots, a_6$.
9. [M22] Prove that for a prime $p$ the series of $\mathrm{Cyc}_p(\mathcal A)$ is $\bigl(A(z)^p + (p-1)A(z^p)\bigr)/p$. Apply it to $A(z) = mz$ to prove Fermat's little theorem $m^p \equiv m \pmod p$, and find the number of necklaces of $5$ beads in three colours.
10. [M28] For a labelled class $\mathcal A$ let $\mathcal A'[S] = \mathcal A[S \cup \{\ast\}]$ where $\ast \notin S$. Show that $\widehat{\mathcal A'} = \widehat A\,'$, and that $\mathrm{Set}(\mathcal A)' \cong \mathcal A' \star \mathrm{Set}(\mathcal A)$. Deduce $\exp\widehat A$ for the series of $\mathrm{Set}(\mathcal A)$ from this isomorphism.
11. [M22] Show that the mean number of cycles of a random permutation of an $n$-set is the harmonic number $H_n$, using the series marked by $u$. Check $n = 5$ from the row of exercise 7.

### Lean

The project has no statement about classes or constructions. Mathlib has the pieces that the proofs use: the Euler function with $\sum_{d \mid n}\varphi(d) = n$ (`Nat.sum_totient`), Burnside's lemma in the form $\sum_g|\mathrm{Fix}(g)| = |\text{orbits}|\cdot|G|$ (`MulAction.sum_card_fixedBy_eq_card_orbits_mul_card_group`) and the Stirling numbers of the first kind (`Nat.stirlingFirst`). What is missing is the glue: no statement says that the series of the multisets of a class is such a product, so the dictionary of this section would have to be proved in a formalisation from the definitions of Section 5.1.

### Notes and history

The partition products are due to Euler (1748), who also proved the theorem on distinct and odd parts by the cancellation shown in the example on distinct and odd parts. The count of necklaces by an average over rotations is a special case of the counting lemma that Pólya used in 1937; Chapter 10 treats it for any group of symmetries. The identity $\sum_{d \mid n}\varphi(d) = n$ used in the example of one kind of bead is due to Gauss.

The labelled dictionary is the form that the theory takes in the language of species, in which Set, Cyc and Seq are operations on species with the series $e^x$, $\ln\frac1{1-x}$ and $\frac1{1-x}$; unlabelled cycles and sets have the cycle index series for their full description, which is why the unlabelled formulas of this section contain the terms $A(z^k)$.
