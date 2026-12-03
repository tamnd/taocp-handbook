---
title: Linear recurrences
sources: [Sho09, LiNi97, Knu97b]
reads_with: [Sho09:18, LiNi97:8]
requires: [P1, P2.5, P3, P6.1, P6.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Linear recurrences

### Statement

The Fibonacci numbers, the powers of a number, the sequence $0,1,4,9,\dots$ of squares and the output of a shift register look different, but each of them is fixed by a few starting values and a rule that computes the next term from the last few by a fixed linear formula. A rule of this kind can be written as a polynomial, and then the questions about the sequence (how it grows, whether it repeats, how long the shortest rule is) become questions about that polynomial. This section builds the dictionary. Throughout, $F$ is a field, and a sequence is a list $s = (s_0, s_1, s_2, \dots)$ of elements of $F$.

**Definition P6.9.1 (linear recurrence).** Let $k \ge 1$ and $c_0, \dots, c_{k-1} \in F$. A sequence $s$ satisfies the linear recurrence with these coefficients when
$$s_{n+k} = c_{k-1} s_{n+k-1} + \cdots + c_1 s_{n+1} + c_0 s_n \quad \text{for all } n \ge 0.$$
The number $k$ is the order, and the polynomial $f(x) = x^k - c_{k-1}x^{k-1} - \cdots - c_1 x - c_0$ is the characteristic polynomial of the recurrence. The set of the sequences that satisfy it is written $V(f)$.

**Example P6.9.2 (Fibonacci).** Over $\mathbb{Q}$ the recurrence $s_{n+2} = s_{n+1} + s_n$ has order $2$ and characteristic polynomial $x^2 - x - 1$. The sequence $0, 1, 1, 2, 3, 5, 8, \dots$ is in $V(x^2 - x - 1)$, and so is $2, 1, 3, 4, 7, 11, \dots$, which starts from different values.

**Example P6.9.3 (a shift register).** Over $F = \mathbb{Z}/2$ the rule $s_{n+4} = s_{n+1} + s_n$ has characteristic polynomial $x^4 + x + 1$, because minus signs disappear. Started from $1, 0, 0, 0$ it produces $1,0,0,0,1,0,0,1,1,0,1,0,1,1,1$ and then returns to $1,0,0,0,\dots$. The first fifteen terms are one period of the sequence.

A recurrence of order $k$ leaves exactly $k$ terms free, and nothing else.

**Proposition P6.9.4 (the space of solutions).** The set $V(f)$ is a vector space over $F$, and the map $s \mapsto (s_0, \dots, s_{k-1})$ is an isomorphism of $V(f)$ onto $F^k$. So $V(f)$ has dimension $k$, and over a field with $q$ elements it has $q^k$ elements.

Node: none · Lean: `LinearRecurrence.solSpace_rank`, `LinearRecurrence.toInit`, from Mathlib

*Proof.* The recurrence is linear, so a sum of two solutions and a scalar multiple of a solution are solutions, and $V(f)$ is a subspace of the space of all sequences. The map to $F^k$ is linear. It is injective: if $s_0 = \cdots = s_{k-1} = 0$, then $s_k = 0$ by the recurrence with $n = 0$, then $s_{k+1} = 0$, and so on, by induction on $n$. It is surjective: given $s_0, \dots, s_{k-1}$, define $s_n$ for $n \ge k$ by the recurrence, which is a definition by recursion. $\square$

So a solution is a point of $F^k$, and the state of the sequence at time $n$ is the block of $k$ consecutive terms $(s_n, \dots, s_{n+k-1})$. The recurrence moves the state by one place, and a linear map on $F^k$ is a matrix.

**Definition P6.9.5 (companion matrix).** For the recurrence above, the state vector is $u_n = (s_n, s_{n+1}, \dots, s_{n+k-1})^{T}$ and the companion matrix is the $k \times k$ matrix
$$A = \begin{pmatrix} 0 & 1 & 0 & \cdots & 0 \\ 0 & 0 & 1 & \cdots & 0 \\ \vdots & & & \ddots & \vdots \\ 0 & 0 & 0 & \cdots & 1 \\ c_0 & c_1 & c_2 & \cdots & c_{k-1} \end{pmatrix}.$$

**Example P6.9.6 (the Fibonacci matrix).** For $k = 2$ and $c_0 = c_1 = 1$ the matrix is $A = \begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$. The state $u_n = (F_n, F_{n+1})^T$ goes to $u_{n+1} = (F_{n+1}, F_n + F_{n+1})^T = A u_n$.

**Example P6.9.7 (the register of order 4).** For $x^4 + x + 1$ over $\mathbb{Z}/2$ the last row of $A$ is $(1, 1, 0, 0)$. Starting from $u_0 = (1,0,0,0)^T$ the vector $A u_0$ has last entry $1 \cdot 1 + 1 \cdot 0 = 1$, so $u_1 = (0,0,0,1)^T$, which is the block $s_1, \dots, s_4$ of the sequence above.

**Theorem P6.9.8 (the companion matrix).** The state vectors satisfy $u_{n+1} = A u_n$, so $u_n = A^n u_0$ and $s_n$ is the first entry of $A^n u_0$. The characteristic polynomial of $A$ is $\det(xI - A) = f(x)$, and $\det A = (-1)^{k+1} c_0$. In particular $A$ is invertible if and only if $c_0 \ne 0$, that is, if and only if $f(0) \ne 0$.

Node: none · Lean: not yet stated

*Proof.* The first $k-1$ entries of $A u_n$ are $s_{n+1}, \dots, s_{n+k-1}$, because the rows of $A$ above the last one pick out the next entry. The last entry is $c_0 s_n + \cdots + c_{k-1}s_{n+k-1} = s_{n+k}$, which is the recurrence. Induction gives $u_n = A^n u_0$.

For the determinant, induct on $k$. For $k = 1$, $\det(xI - A) = x - c_0$. For $k \ge 2$, the matrix $xI - A$ has $x$ on the diagonal, $-1$ just above it in the first $k-1$ rows, and last row $(-c_0, \dots, -c_{k-2}, x - c_{k-1})$. Expand along the first column, which has only two nonzero entries, $x$ in row $1$ and $-c_0$ in row $k$. Deleting row $1$ and column $1$ leaves the matrix $xI - A'$ for the companion matrix $A'$ of the recurrence of order $k-1$ with coefficients $c_1, \dots, c_{k-1}$, and by the induction hypothesis its determinant is $x^{k-1} - c_{k-1}x^{k-2} - \cdots - c_1$. Deleting row $k$ and column $1$ leaves a $(k-1) \times (k-1)$ matrix that has $-1$ on the diagonal and $x$ just below it and zeros above, so its determinant is $(-1)^{k-1}$, and the sign of the entry in row $k$, column $1$ is $(-1)^{k+1}$. The expansion gives
$$\det(xI - A) = x\,(x^{k-1} - c_{k-1}x^{k-2} - \cdots - c_1) + (-c_0)(-1)^{k+1}(-1)^{k-1} = x^k - c_{k-1}x^{k-1} - \cdots - c_1 x - c_0.$$
Setting $x = 0$ gives $\det(-A) = (-1)^k \det A = f(0) = -c_0$, hence $\det A = (-1)^{k+1}c_0$. $\square$

The matrix turns the sequence into a power, but it is the shift that does the work in what follows. Let $E$ act on sequences by $(Es)_n = s_{n+1}$, so that $E$ throws away the first term. A polynomial $g(x) = \sum g_i x^i$ acts as $g(E)$, the map $(g(E)s)_n = \sum_i g_i s_{n+i}$. Because $E$ commutes with itself, $(g+h)(E) = g(E) + h(E)$ and $(gh)(E) = g(E)h(E)$, so $g \mapsto g(E)$ is a ring homomorphism from $F[x]$ to the linear maps of the space of sequences. The recurrence is the statement $f(E)s = 0$, since $(f(E)s)_n = s_{n+k} - c_{k-1}s_{n+k-1} - \cdots - c_0 s_n$.

**Example P6.9.9 (the shift at work).** For $s_n = 3^n$ one has $((E - 3)s)_n = 3^{n+1} - 3\cdot 3^n = 0$, so $x - 3$ annihilates $s$. For $t_n = n$ one has $((E-1)t)_n = (n+1) - n = 1$, a constant sequence, and $(E-1)$ kills a constant, so $(x-1)^2$ annihilates $t$ while $x - 1$ does not.

**Example P6.9.10 (a product of operators).** Let $s_n = 2^n + 3^n$ over $\mathbb{Q}$. Then $(E-2)s = 3^n(3-2) = (3^n)_n$ and $(E-3)(E-2)s = 0$. So $(x-2)(x-3) = x^2 - 5x + 6$ annihilates $s$, which is the recurrence $s_{n+2} = 5s_{n+1} - 6s_n$: indeed $s_2 = 13 = 5 \cdot 5 - 6 \cdot 2$.

**Definition P6.9.11 (annihilator and minimal polynomial).** The annihilator of a sequence $s$ is the set $\operatorname{Ann}(s)$ of the polynomials $g \in F[x]$ with $g(E)s = 0$. When it contains a nonzero polynomial, its monic generator, given by the theorem below, is the minimal polynomial $m_s$ of $s$.

**Example P6.9.12 (a constant sequence).** The sequence $s = (1, 1, 1, \dots)$ over $\mathbb{Z}/2$ lies in $V(x^2 + 1)$, since $s_{n+2} = s_n$, and $x^2 + 1 = (x+1)^2$. But $(E - 1)s = 0$ already, and $\operatorname{Ann}(s) = (x + 1)$.

**Example P6.9.13 (Fibonacci).** The Fibonacci sequence over $\mathbb{Q}$ has $x^2 - x - 1$ in its annihilator. A polynomial $x - c$ is not there, since $s_{n+1} = c s_n$ with $s_0 = 0$ forces $s_1 = 0$, and the polynomial $1$ annihilates only the zero sequence. Since $m_s$ divides $x^2 - x - 1$ and has degree at least $1$ and not $1$, it has degree $2$, so $m_s = x^2 - x - 1$.

**Theorem P6.9.14 (the minimal polynomial).** For each sequence $s$, $\operatorname{Ann}(s)$ is an ideal of $F[x]$. If it is not $(0)$, there is a unique monic polynomial $m_s$ with $\operatorname{Ann}(s) = (m_s)$, and $g(E)s = 0$ if and only if $m_s$ divides $g$. If $s \in V(f)$, then $m_s$ divides $f$. The least order of a linear recurrence satisfied by $s \ne 0$ is $\deg m_s$.

Node: none · Lean: not yet stated

*Proof.* If $g(E)s = 0$ and $h(E)s = 0$, then $(g + h)(E)s = 0$, and $(rg)(E)s = r(E)(g(E)s) = r(E)0 = 0$ for each $r \in F[x]$. So $\operatorname{Ann}(s)$ is an ideal. By division with remainder, Theorem P6.3.45, $F[x]$ is a Euclidean domain, and every ideal of a Euclidean domain is principal by Theorem P6.3.89, so $\operatorname{Ann}(s) = (g_0)$ for some $g_0$, and dividing by the leading coefficient makes it monic. Two monic generators divide each other and so are equal. The last claim: a recurrence of order $k$ satisfied by $s$ is a monic polynomial of degree $k$ in $\operatorname{Ann}(s)$, and the monic polynomials of $(m_s)$ have degree at least $\deg m_s$, with $m_s$ itself of that degree. A nonzero sequence has $\deg m_s \ge 1$, since $1(E)s = s \ne 0$. $\square$

The minimal polynomial is the shortest rule. It is what the algorithm of Section 9.3 computes from a finite piece of the sequence, and the next section shows that the order of $x$ modulo it gives the period of the sequence.

A sequence with a recurrence can also be packed into one formal power series, in the manner of P3, and then it is a quotient of two polynomials.

**Theorem P6.9.15 (the generating series).** Let $s \in V(f)$ with $f$ as above, and let $f^*(z) = z^k f(1/z) = 1 - c_{k-1}z - c_{k-2}z^2 - \cdots - c_0 z^k$ be the reversed polynomial. The series $S(z) = \sum_{n \ge 0} s_n z^n$ satisfies $f^*(z)\,S(z) = g(z)$, where $g$ is the polynomial of degree less than $k$ with coefficients $g_j = s_j - \sum_{i=1}^{j} c_{k-i} s_{j-i}$ for $0 \le j < k$. Conversely, if a series $S$ has $f^* S$ equal to a polynomial of degree less than $k$, its coefficients form a sequence of $V(f)$.

Node: none · Lean: not yet stated

*Proof.* The coefficient of $z^n$ in $f^*(z)S(z)$ is $s_n - \sum_{i=1}^{k} c_{k-i} s_{n-i}$, with the convention $s_j = 0$ for $j < 0$. For $n \ge k$ this is $s_n - c_{k-1}s_{n-1} - \cdots - c_0 s_{n-k}$, which is $0$ exactly when the recurrence holds at the index $n - k$. So the coefficients of $z^n$ vanish for all $n \ge k$ if and only if $s \in V(f)$, and the coefficients for $n < k$ are the numbers $g_j$. $\square$

**Example P6.9.16 (the Fibonacci series).** Here $f^*(z) = 1 - z - z^2$, and $g_0 = s_0 = 0$, $g_1 = s_1 - c_1 s_0 = 1$. So $\sum F_n z^n = z/(1 - z - z^2)$, the generating function of P3.

**Example P6.9.17 (the register of order 4).** For $x^4 + x + 1$ over $\mathbb{Z}/2$, $f^*(z) = 1 + z^3 + z^4$. The sequence that starts $1, 0, 0, 0$ has $g_0 = 1$, $g_1 = g_2 = 0$ and $g_3 = s_3 + s_0 = 1$, so its series is $(1 + z^3)/(1 + z^3 + z^4)$. Multiplying the first twelve terms $1,0,0,0,1,0,0,1,1,0,1,0$ by $1 + z^3 + z^4$ and keeping the terms up to $z^{11}$ does give $1 + z^3$.

When $f$ has $k$ different roots, the sequences of $V(f)$ are linear combinations of geometric progressions, and the roots then give the sequence in closed form. The roots may lie in a larger field $K \supseteq F$; Chapter 7 builds such fields when $F$ is finite, and here it is enough that $K$ is a field containing $F$ in which $f$ factors into linear factors.

**Theorem P6.9.18 (the closed form).** Let $K \supseteq F$ be a field in which $f$ has $k$ distinct roots $r_1, \dots, r_k$. Then each sequence $s \in V(f)$ has the form $s_n = a_1 r_1^n + \cdots + a_k r_k^n$ for unique $a_i \in K$. Conversely every such sequence lies in $V(f)$ as a sequence over $K$.

Node: none · Lean: not yet stated

*Proof.* Each geometric progression $(r_i^n)_n$ lies in $V(f)$ as a sequence over $K$, because $(f(E)r^n)_n = r^n f(r) = 0$ when $f(r) = 0$. These $k$ sequences are linearly independent over $K$. Indeed, if $\sum a_i r_i^n = 0$ for $n = 0, \dots, k-1$, the vector $(a_i)$ is a solution of a linear system with the Vandermonde matrix $(r_i^n)$, whose determinant $\prod_{i<j}(r_j - r_i)$ is not $0$ because the roots are distinct, so all $a_i = 0$. By the proposition on the space of solutions, applied over $K$, $V(f)$ has dimension $k$ over $K$, so the $k$ independent sequences span it, and the coefficients are unique. $\square$

**Example P6.9.19 (Binet's formula).** The roots of $x^2 - x - 1$ in $\mathbb{R}$ are $\varphi = (1 + \sqrt 5)/2$ and $\psi = (1 - \sqrt 5)/2$. From $s_0 = a_1 + a_2 = 0$ and $s_1 = a_1\varphi + a_2\psi = a_1(\varphi - \psi) = a_1\sqrt5 = 1$ follows $F_n = (\varphi^n - \psi^n)/\sqrt5$.

**Example P6.9.20 (Fibonacci modulo 11).** Over $\mathbb{Z}/11$ the polynomial $x^2 - x - 1$ has the roots $4$ and $8$, since $4^2 - 4 - 1 = 11$ and $8^2 - 8 - 1 = 55$. From $a_1 + a_2 = 0$ and $4a_1 + 8a_2 = 1$ one gets $a_2 = 1/4 = 3$ and $a_1 = -3$, so $F_n \equiv 3(8^n - 4^n) \pmod{11}$. For $n = 3$ this gives $3(512 - 64) = 1344 \equiv 2$, which is $F_3$.

If the roots repeat, the progressions do not suffice, and a new kind of solution appears. The Fibonacci numbers modulo $5$ already meet this case.

**Example P6.9.21 (a double root).** Over $\mathbb{Z}/5$, $x^2 - x - 1 = x^2 - x + 4 = (x - 3)^2$, so the only geometric solutions are the multiples of $3^n$, one dimension short of $V((x-3)^2)$. The sequence $t_n = n\cdot 3^n$ supplies the missing one: $((E - 3)t)_n = (n+1)3^{n+1} - 3n 3^n = 3^{n+1}$, and $(E - 3)$ kills $3^{n+1}$. The starts $(1, 3)$ of $3^n$ and $(0, 3)$ of $t$ are independent, so by the proposition on the space of solutions every solution is $F_n \equiv (a' + a n) 3^n$. Now $F_0 = 0$ gives $a' = 0$, and $F_1 = 1$ gives $3a = 1$, so $a = 2$ and $F_n \equiv 2n\cdot 3^n \pmod 5$. At $n = 4$ the formula gives $2 \cdot 4 \cdot 81 = 648 \equiv 3 = F_4$, and at $n = 5$ it gives $0 = F_5 \bmod 5$.

### Proof

Two facts of this section are more useful than they look. The first is that a power of $x$ reduced modulo $f$ computes any term of any solution.

**Theorem P6.9.22 (the term by reduction).** Let $f$ have degree $k$ and let $x^n \equiv r_0 + r_1 x + \cdots + r_{k-1}x^{k-1} \pmod f$. Then $s_n = r_0 s_0 + r_1 s_1 + \cdots + r_{k-1}s_{k-1}$ for each $s \in V(f)$.

Node: none · Lean: not yet stated

*Proof.* Write $x^n - r(x) = h(x) f(x)$ with $r(x) = \sum r_i x^i$. Apply the operator: $(E^n s)_0 - (r(E)s)_0 = (h(E) f(E) s)_0 = 0$ because $f(E)s = 0$. Now $(E^n s)_0 = s_n$ and $(r(E)s)_0 = \sum r_i s_i$. $\square$

**Example P6.9.23 (a term by repeated squaring).** Over $\mathbb{Z}/2$ with $f = x^4 + x + 1$ one has $x^4 \equiv x + 1$, $x^8 \equiv x^2 + 1$ and $x^{16} \equiv x$, so $x^{15} \equiv 1$ because $x$ is invertible. Hence $x^{100} \equiv x^{10}$ and $x^{10} = x^8 x^2 \equiv x^4 + x^2 \equiv x^2 + x + 1$. For the sequence that starts $1,0,0,0$ this gives $s_{100} = s_0 + s_1 + s_2 = 1$, and $s_{10} = 1$ in the list above, as it should, since the period divides $15$.

The computation of $x^n \bmod f$ by repeated squaring needs $O(\log n)$ products of polynomials of degree below $k$ modulo $f$, so a single term of a recurrence of order $k$ costs about $\log_2 n$ such products and not $n$ steps.

**Example P6.9.24 (the Fibonacci numbers by powers of the matrix).** Since $A^n = \begin{pmatrix} F_{n-1} & F_n \\ F_n & F_{n+1}\end{pmatrix}$ for $n \ge 1$ (induct on $n$: multiplying by $A$ on the right sends each row $(a,b)$ to $(b, a+b)$), taking $A^{2n} = (A^n)^2$ gives $F_{2n} = F_n(F_{n-1} + F_{n+1}) = F_n(2F_{n+1} - F_n)$, and $F_{2n+1} = F_n^2 + F_{n+1}^2$. For $n = 5$ these give $F_{10} = 5(2 \cdot 8 - 5) = 55$ and $F_{11} = 25 + 64 = 89$.

The second fact is a rule for building new recurrences from old ones. The shift operator makes it a statement about polynomials.

**Theorem P6.9.25 (sums of recurrences).** Let $s \in V(f)$ and $t \in V(g)$. Then $s + t \in V(fg)$. If $f$ and $g$ are coprime, and $s$ and $t$ have the minimal polynomials $f$ and $g$, then $s + t$ has the minimal polynomial $fg$.

Node: none · Lean: not yet stated

*Proof.* $(fg)(E)(s + t) = g(E)f(E)s + f(E)g(E)t = 0 + 0$, so $s + t \in V(fg)$ and $m_{s+t}$ divides $fg$. Now let $h = m_{s+t}$. Then $h(E)s = -h(E)t$. Apply $g(E)$: $g(E)h(E)s = -h(E)g(E)t = 0$, so $f = m_s$ divides $gh$ by the theorem on the minimal polynomial. Since $\gcd(f, g) = 1$, Theorem P6.3.93 gives $u, v$ with $uf + vg = 1$, so $h = ufh + vgh$ and $f$ divides $h$. Symmetrically $g$ divides $h$: write $h = f h'$, so that $g$ divides $f h'$ and, by the same identity, $h' = u f h' + v g h'$ is divisible by $g$. So $fg$ divides $h$. With $h \mid fg$ this gives $h = fg$ for monic polynomials. $\square$

**Example P6.9.26 (sum of two geometric progressions).** The sequence $2^n + 3^n$ has the minimal polynomial $(x-2)(x-3)$ in $\mathbb{Q}[x]$, as in the example above. The sequence $2^n + 2^n = 2\cdot 2^n$ shows what fails without coprimality: both summands have the minimal polynomial $x - 2$, and the sum does not have $(x-2)^2$.

**Example P6.9.27 (a register and a counter).** Over $\mathbb{Z}/2$ take $s$ with the minimal polynomial $x^2 + x + 1$, namely $0, 1, 1, 0, 1, 1, \dots$, and $t$ the sequence $1, 1, 1, \dots$ with $m_t = x + 1$. The two polynomials are coprime, so $u = s + t = 1, 0, 0, 1, 0, 0, \dots$ has the minimal polynomial $(x^2 + x + 1)(x + 1) = x^3 + 1$. This agrees with a direct check: $u$ has period $3$, so $x^3+1$ annihilates it; the polynomial $x+1$ would make it constant; and $x^2+x+1$ would give $u_2 = u_1 + u_0 = 1$, but $u_2 = 0$.

### Examples

**Example P6.9.28 (a sequence of squares).** Over $\mathbb{Q}$ the sequence $0, 1, 4, 9, 16, \dots$ obeys $s_{n+3} = 3s_{n+2} - 3s_{n+1} + s_n$, the characteristic polynomial being $(x-1)^3$. Indeed $(E - 1)s = (2n+1)$, $(E-1)^2 s = (2)$ and $(E-1)^3 s = 0$. Its minimal polynomial is $(x-1)^3$, because a quadratic $m$ in the annihilator would have to divide $(x-1)^3$ and so equal $(x-1)^2$, but $(E-1)^2 s$ is the constant $2$.

**Example P6.9.29 (reading a sequence backwards).** If $c_0 \ne 0$, the recurrence can be solved for its first term, $s_n = c_0^{-1}(s_{n+k} - c_{k-1}s_{n+k-1} - \cdots - c_1 s_{n+1})$, so each solution extends to negative indices and the extension satisfies the same recurrence for all integers $n$; this is the invertibility of $A$ in the theorem on the companion matrix. For the register of order 4 the term before $s_0 = 1$ is $s_{-1} = s_3 + s_0 = 0 + 1 = 1$, and indeed the sequence is periodic with period $15$, so $s_{-1} = s_{14} = 1$.

### Exercises

1. [10] Over $\mathbb{Z}/3$ let $s_{n+3} = 2s_{n+1} + s_n$ with $s_0, s_1, s_2 = 1, 0, 1$. Give its characteristic polynomial and its companion matrix, and list $s_3, \dots, s_{12}$.
2. [M15] Find the characteristic polynomial, over $\mathbb{Q}$, of the recurrence satisfied by $s_n = 2^n - (-1)^n$, and use the closed form to find the first six terms. Show that no recurrence of order $1$ fits.
3. [M20] Let $s$ be a sequence with $\operatorname{Ann}(s) \ne (0)$, and let $f$ and $g$ be polynomials with $s \in V(f) \cap V(g)$. Show that $s \in V(\gcd(f, g))$. Deduce that if $s \in V(f)$ is not zero, then the shortest recurrence of $s$ is unique.
4. [M25] Let $s$ and $t$ be sequences with minimal polynomials $m_s$ and $m_t$. Show that $m_{s+t}$ divides $\operatorname{lcm}(m_s, m_t)$, and give an example over $\mathbb{Q}$ where $m_{s+t}$ is a proper divisor of the lcm, with $s, t$ not zero.
5. [M30] Let $F = \mathbb{Q}$, $r \ne 0$ and $f = (x - r)^e$. Show that $(n^j r^n)$ lies in $V(f)$ for $0 \le j < e$, that these $e$ sequences are a basis of $V(f)$, and conclude that $V(f)$ is the set of the sequences $P(n)r^n$ with $\deg P < e$. Show that $s_n = (n+2)2^n$ satisfies $s_{n+2} = 4s_{n+1} - 4s_n$ and identify $P$ and $r$.
6. [M22] Let $f$ have $c_0 \ne 0$ and let $s \in V(f)$. For a fixed $N$ put $t_n = s_{N-n}$ for $0 \le n \le N$. Show that $t$ satisfies a recurrence of order $k$ as far as it is defined, with the characteristic polynomial $-c_0^{-1}x^k f(1/x)$, and give its coefficients.
7. [M25] Over $\mathbb{Z}/2$, let $s$ satisfy $s_{n+3} = s_n$ with $s_0, s_1, s_2 = 1, 1, 0$. Find its generating series as a quotient of two polynomials, cancel the common factor, and read off the minimal polynomial.
8. [M22] Use the theorem on the term by reduction to find $s_{50}$ for the register $s_{n+4} = s_{n+1} + s_n$ over $\mathbb{Z}/2$ with the start $0, 0, 0, 1$. State what makes the answer easy.
9. [M20] Prove the identities $F_{2n} = F_n(2F_{n+1} - F_n)$ and $F_{2n+1} = F_n^2 + F_{n+1}^2$ for the Fibonacci numbers by the matrix $A^n$, and compute $F_{20}$ and $F_{21}$ from $F_{10}$ and $F_{11}$.

### Lean

Mathlib has a structure `LinearRecurrence` with an order and coefficients, the predicate `LinearRecurrence.IsSolution`, the characteristic polynomial `LinearRecurrence.charPoly`, and the theorems that the solutions determined by the first terms form a space of dimension equal to the order and that a root of the characteristic polynomial gives a geometric solution. These correspond to the proposition on the space of solutions and to the first step of the closed form. The minimal polynomial, the generating series and the companion matrix are not in the library in this form, and every proof of this section is on paper.

### Notes and history

Linear recurrences with constant coefficients go back to de Moivre, who early in the eighteenth century summed them by generating series and solved them by the roots of the characteristic polynomial, and to Lagrange and Laplace later in that century. The treatment by the shift operator, which makes the solution space a module over $F[x]$, is the form used in modern books on finite fields, for example in the chapter on linear recurring sequences of `LiNi97`. TAOCP Section 3.2.2 uses the recurrences of this section for the generators of Fibonacci type and for shift registers; the companion matrix and the generating series are in the exercises of that section. `Sho09` develops the same theory in its chapter on linear recurring sequences.
