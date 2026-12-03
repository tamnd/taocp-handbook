---
title: Applications
sources: [Sho09, GaGe13, Knu97b]
reads_with: [Sho09:14, GaGe13:14]
requires: [P1, P6.3, P6.5, P6.6, P6.7]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Applications

### Statement

Four problems that look unrelated have the same core: a question about bits or about polynomials with coefficients $0$ and $1$ turns into a system of equations over $\mathbb{F}_2$, and the elimination of Sections 8.1 and 8.2 answers it. The first is a shift register, whose next state is a linear function of the present one, so that jumping ahead by $t$ steps is a matrix power. The second counts and finds the irreducible factors of a polynomial over $\mathbb{F}_2$. The third finds the congruence of squares that the quadratic sieve needs. The fourth is a puzzle with lights on a grid.

#### The matrix of a shift register

A register of $n$ bits holds a word $x = (x_{n-1} \dots x_0)_2$. One step shifts the word left by one place, drops the bit that leaves at the top, and, if that bit was one, xors in a fixed word $c$, the feedback. This is the generator of Section 3.2.2 in the form of one machine word.

**Definition P6.8.51 (the step of a shift register).** For a word $c$ of $n$ bits, the step is $\sigma(x) = ((x \ll 1) \bmod 2^n) \oplus x_{n-1} c$, where $x_{n-1}$ is the top bit of $x$, and $x_{n-1} c$ is $c$ if $x_{n-1} = 1$ and $0$ otherwise.

**Example P6.8.52 ($n = 4$, $c = 0011$).** From $x = 0001$ the steps give $0001, 0010, 0100, 1000$, then $1000 \ll 1$ drops the top bit and xors in $c$: $\sigma(1000) = 0000 \oplus 0011 = 0011$, then $0110, 1100, 1011, 0101, 1010, 0111, 1110, 1111, 1101, 1001, 0001$. The state returns to $0001$ after $15$ steps, having visited every nonzero word.

**Example P6.8.53 ($n = 4$, $c = 0010$).** From $x = 1001$ the step gives $\sigma(1001) = 0010 \oplus 0010 = 0000$, and $\sigma(0000) = 0000$. So the register falls into the state $0$ and stays there, which the previous register never does.

The step is a linear map: the shift is additive and so is the choice of $x_{n-1} c$, which is the product of the scalar $x_{n-1}$ by the fixed vector $c$. So $\sigma(x) = Mx$ for a matrix $M$ whose columns are $\sigma(e_{n-1}), \dots, \sigma(e_0)$.

**Example P6.8.54 (the matrix for $c = 0011$).** The images of the unit vectors are $\sigma(e_0) = 0010$, $\sigma(e_1) = 0100$, $\sigma(e_2) = 1000$ and $\sigma(e_3) = 0011$. As rows (from the top bit $3$ down to the bit $0$), reading coordinate $i$ of each image, the matrix $M$ has the rows $0100$, $0010$, $1001$, $1000$, in the sense that bit $i$ of $Mx$ is the dot product of the row $i$ with $x$.

The jump of $t$ steps is then $x_t = M^t x_0$, and the power is found by repeated squaring, using the product of matrices with $\lceil n/w \rceil$ word operations per xor of two rows.

**Proposition P6.8.55 (cost of the product).** The product $AB$ of two $n \times n$ matrices over $\mathbb{F}_2$ is found with at most $n^2$ xors of rows, that is, $n^2 \lceil n/w \rceil$ word operations, and $M^t$ with at most $2 \lfloor \lg t \rfloor$ products.

Node: none · Lean: not yet stated

*Proof.* Row $i$ of $AB$ is the xor of the rows $B_j$ of $B$ over the positions $j$ at which the row $A_i$ has a one, which is at most $n$ rows. The power uses the squarings $M, M^2, M^4, \dots$ up to $2^{\lfloor \lg t \rfloor}$ and the product of those among them that correspond to the one bits of $t$, in all at most $2 \lfloor \lg t \rfloor$ products. $\square$

**Example P6.8.56 (a jump of $1000$ steps).** For $c = 0011$ the state after $1000$ steps from $0001$ is, by $M^{1000}$ computed by squaring, the word $0111$. The sequence above has period $15$ and $1000 = 66 \cdot 15 + 10$, so the state is the one after $10$ steps, which is $0111$ in the list of the first example.

The matrix is invertible exactly when the register can be run backwards.

**Theorem P6.8.57 (when the step is invertible).** The matrix $M$ of the register of $n$ bits with feedback $c$ is invertible if and only if the lowest bit $c_0$ of $c$ is $1$. When $c_0 = 0$ the null space is $\{0, 2^{n-1} + c/2\}$, so exactly two states go to $0$.

Node: none · Lean: not yet stated

*Proof.* Suppose $\sigma(x) = 0$. If $x_{n-1} = 0$ then $\sigma(x)$ is the shift of $x$, which is zero only for $x = 0$. If $x_{n-1} = 1$ then $\sigma(x) = 0$ means $c = (x \oplus 2^{n-1}) \ll 1$, so $c$ is even and $x = 2^{n-1} + c/2$; conversely, for even $c$ this $x$ has top bit $1$ and goes to $0$. So the null space is $\{0\}$ if $c_0 = 1$ and has two elements if $c_0 = 0$. By Section 8.2 the matrix is invertible exactly in the first case. $\square$

**Example P6.8.58 (the null space for $c = 0010$).** Here $c$ is even and the theorem gives the null space $\{0000, 1001\}$, as in the second example above. The image has $2^4 / 2 = 8$ elements, which agrees with the rank $3$.

When $c_0 = 1$ the step permutes the $2^n$ states, so they fall into cycles, and $M^t = I$ exactly when $t$ is a multiple of every cycle length: the order of $M$ is the least common multiple of the lengths of the cycles. The matrix lies in $GL_n(\mathbb{F}_2)$, whose order is $20160$ for $n = 4$, so by Lagrange's theorem, Theorem P6.1.42, the order of $M$ divides $20160 = 2^6 \cdot 3^2 \cdot 5 \cdot 7$. For $c = 0011$ the cycles have the lengths $1$ and $15$, so the order is $15$, which divides $20160$. For the question of which feedbacks give the longest cycle, Chapter 9 uses the polynomial of the feedback.

#### The matrix of Berlekamp

A polynomial over $\mathbb{F}_2$ is a word, with bit $i$ the coefficient of $x^i$, and its sum is the xor, as the finite fields of Chapter 7 are built from such words. To factor $f \in \mathbb{F}_2[x]$ of degree $n$, the idea is to look for the polynomials $g$ with $g^2 \equiv g \pmod f$. By the Chinese remainder theorem, the ring $\mathbb{F}_2[x]/(f)$ is a product of the rings of the factors, and the idempotents $g$ with $g^2 = g$ are the elements whose component is $0$ or $1$ in each factor, one choice per factor.

The squaring map is linear. In characteristic $2$ the map $g \mapsto g^2$ respects the sum, by Theorem P6.3.27, and $g^2 = \sum g_i x^{2i}$ when $g = \sum g_i x^i$, since $g_i^2 = g_i$.

**Definition P6.8.59 (the matrix of Berlekamp).** Let $f \in \mathbb{F}_2[x]$ have degree $n \ge 1$. The matrix $Q_f$ has the rows $Q_i = x^{2i} \bmod f$ for $i = 0, \dots, n-1$, as words of $n$ bits. For $g = \sum g_i x^i$ with $g_i$ the bit $i$ of the word $g$, the residue of $g^2$ modulo $f$ is $\bigoplus_{i : g_i = 1} Q_i$.

**Example P6.8.60 ($f = x^2 + x + 1$).** The rows are $x^0 = 01$ and $x^2 \bmod f = x + 1 = 11$, so $Q$ has the rows $01$, $11$. The residue of $g = x$ squared is $Q_1 = 11$, that is $x^2 \equiv x + 1$, correct.

**Example P6.8.61 ($f = x^3 + x + 1$).** The rows are $x^0 = 001$, $x^2 = 100$, $x^4 = x \cdot x^3 \equiv x(x + 1) = x^2 + x = 110$. So $Q$ has the rows $001, 100, 110$. For $g = x^2 + 1$, the word $101$, the residue of $g^2 = x^4 + 1$ is $Q_0 \oplus Q_2 = 001 \oplus 110 = 111$, that is $x^2 + x + 1$, and indeed $x^4 + 1 = (x + 1)(x^3 + x + 1) + x^2 + x + 1$.

The polynomials $g$ with $g^2 \equiv g$ are the words with $\bigoplus_i g_i (Q_i \oplus e_i) = 0$: the left null space of $Q_f \oplus I$, which Section 8.2 computes by elimination with tags.

**Theorem P6.8.62 (the matrix of Berlekamp).** Let $f \in \mathbb{F}_2[x]$ be squarefree with $k$ irreducible factors. The set $\{g : \deg g < n, g^2 \equiv g \pmod f\}$ is a subspace of $\mathbb{F}_2^n$ of dimension $k$, the left null space of $Q_f \oplus I$. Consequently $f$ is irreducible if and only if the left null space of $Q_f \oplus I$ has dimension $1$, and the rank of $Q_f \oplus I$ is $n - k$.

Node: none · Lean: not yet stated

*Proof.* The squaring map $g \mapsto g^2$ on $R = \mathbb{F}_2[x]/(f)$ is additive, so the set $\{g : g^2 = g\}$ is the null space of the additive map $g \mapsto g^2 \oplus g$, a subspace. Let $f = f_1 \cdots f_k$ with the $f_i$ distinct irreducible. By the Chinese remainder theorem, Theorem P6.5.27, $g \mapsto (g \bmod f_1, \dots, g \bmod f_k)$ is a ring isomorphism of $R$ with $\prod_i \mathbb{F}_2[x]/(f_i)$, and each factor is a field, by Theorem P6.3.107 or Theorem P6.7.7. In a field $g^2 = g$ means $g(g - 1) = 0$, hence $g = 0$ or $g = 1$. So the solutions are the $2^k$ elements with each component $0$ or $1$, and the dimension is $k$. The rank follows from the rank and nullity of Section 8.2. $\square$

**Example P6.8.63 (an irreducible and a reducible polynomial).** For $f = x^3 + x + 1$, with $Q$ the rows $001$, $100$, $110$, the matrix $Q \oplus I$ has the rows $000$, $110$, $010$. Its rank is $2$, so the null space has dimension $1$, spanned by $g = 1$: $f$ is irreducible. For $f = x^6 + x^5 + x^4 + x^3 + x^2 + x + 1$ see Exercise 3.

The theorem counts the factors; the next one separates them.

**Theorem P6.8.64 (splitting by an idempotent).** Let $f$ be squarefree, $g^2 \equiv g \pmod f$, and $g \not\equiv 0, 1 \pmod f$. Then $f = \gcd(f, g) \cdot \gcd(f, g + 1)$, and both factors are nonconstant.

Node: none · Lean: not yet stated

*Proof.* From $g^2 \equiv g$ the polynomial $f$ divides $g(g+1)$. The polynomials $g$ and $g + 1$ are coprime, since $1 = g + (g+1)$ in characteristic $2$, so a common divisor of $f$ with each of them is coprime to the other, and $f$, which divides the product, equals the product of its gcd with each (each irreducible factor of $f$ divides exactly one of $g$, $g+1$, and appears once in $f$ because $f$ is squarefree). If $\gcd(f, g) = 1$ then $f \mid g + 1$, so $g \equiv 1$; if $\gcd(f, g+1) = 1$ then $f \mid g$, and $g \equiv 0$. Both are excluded. $\square$

**Algorithm P6.8.65 (one step of Berlekamp's method).** The input is a squarefree $f \in \mathbb{F}_2[x]$ of degree $n \ge 2$. The output is $k$ and, if $k \ge 2$, a nontrivial factorization $f = uv$.

Node: none · Lean: not yet stated

```text
berlekamp(f):
    Q[0] := 1
    for i := 1 to n-1: Q[i] := (Q[i-1] * x^2) mod f     # two shift-and-reduce steps
    for i := 0 to n-1: row[i] := Q[i] xor (1 << i)
    find a basis g_1, ..., g_k of the left null space of row[0..n-1]   # elimination with tags
    if k = 1: return (1, f is irreducible)
    take g among the basis with g not in {0, 1}          # g_1 = 1 is always there
    return (k, gcd(f, g) * gcd(f, g xor 1))
```

A run on a polynomial with three factors of different degrees shows the count and the splitting. Take $f = 1001010101$, that is $x^9 + x^6 + x^4 + x^2 + 1$, which is the product of $x^2 + x + 1$ ($111$), $x^3 + x^2 + 1$ ($1101$) and $x^4 + x + 1$ ($10011$). The rows of $Q$ are $x^{2i} \bmod f$ for $i = 0, \dots, 8$:

| $i$ | $Q_i$ | $i$ | $Q_i$ |
|---|---|---|---|
| 0 | 000000001 | 5 | 010101010 |
| 1 | 000000100 | 6 | 011111101 |
| 2 | 000010000 | 7 | 110100001 |
| 3 | 001000000 | 8 | 001111011 |
| 4 | 100000000 | | |

For example $x^{10} = x \cdot x^9 \equiv x(x^6 + x^4 + x^2 + 1) = x^7 + x^5 + x^3 + x$, the word $010101010$. The left null space of $Q \oplus I$ has the basis $g_1 = 000000001$, which is $1$, $g_2 = 011110010$, which is $x^7 + x^6 + x^5 + x^4 + x$, and $g_3 = 101111100$, which is $x^8 + x^6 + x^5 + x^4 + x^3 + x^2$. So $k = 3$, as there are three factors. Take $g_2$: $\gcd(f, g_2) = 001111001 = x^6 + x^5 + x^4 + x^3 + 1 = (x^2 + x + 1)(x^4 + x + 1)$ and $\gcd(f, g_2 + 1) = 000001101 = x^3 + x^2 + 1$. Then $g_3$ splits the first factor: $\gcd(f, g_3) = 000010011 = x^4 + x + 1$ and $\gcd(f, g_3 + 1) = 000100011 = x^5 + x + 1 = (x^2 + x + 1)(x^3 + x^2 + 1)$. Together the two splittings separate all three factors.

*Proof of correctness.* The row of $Q$ for $i$ is $x^{2i} \bmod f$, and the multiplication by $x^2$ and the reduction are shifts and xors with $f$. The left null space is the set of the $g$ of the theorem, so $k$ is the number of irreducible factors, and a basis vector $g \ne 0, 1$ exists whenever $k \ge 2$, since the null space has dimension $k \ge 2$ and contains $1$. By the theorem on splitting, the output factorization is nontrivial. $\square$

**Proposition P6.8.66 (cost).** The rows of $Q$ take at most $2n$ xors of words of $n$ bits, and the null space at most $n^2 \lceil 2n / w \rceil$ word xors, by the proposition on the cost of Section 8.2.

Node: none · Lean: not yet stated

*Proof.* Each multiplication by $x^2$ is two shifts, and after each shift at most one xor with $f$ reduces the degree below $n$. The null space with tags uses rows of $2n$ bits. $\square$

For each of the $4096$ squarefree polynomials of degree $1$ to $12$ over $\mathbb{F}_2$ the dimension of the left null space of $Q \oplus I$ is the number of its irreducible factors, as the theorem says. For each of the other $4094$ polynomials of these degrees the dimension is the number of different irreducible factors, so a repeated factor is counted once; Exercise 5 proves this in general.

#### The dependency step of the quadratic sieve

To factor an odd integer $N$ with two different prime factors, the method of Section 4.5.4 looks for integers $X$ and $Y$ with $X^2 \equiv Y^2 \pmod N$ and $X \not\equiv \pm Y$. The quadratic sieve produces many numbers $x$ for which $x^2 - N$ is a product of small primes, and the problem is then to choose among them a set whose product is a square. That choice is a linear problem over $\mathbb{F}_2$.

**Theorem P6.8.67 (the congruence of squares).** Let $N = pq$ with different odd primes $p$ and $q$, and let $X^2 \equiv Y^2 \pmod N$. If $X \not\equiv Y$ and $X \not\equiv -Y \pmod N$ then $\gcd(X - Y, N)$ is $p$ or $q$.

Node: none · Lean: not yet stated

*Proof.* The number $N$ divides $(X - Y)(X + Y)$, and by assumption divides neither factor. Let $d = \gcd(X - Y, N)$. If $d = 1$ then $N$ divides $X + Y$ (coprime to $X - Y$), which is excluded; if $d = N$ then $N \mid X - Y$, also excluded. So $d$ is a divisor of $N$ other than $1$ and $N$, that is, $p$ or $q$. $\square$

**Definition P6.8.68 (a relation and its exponent vector).** Let $P = \{p_1, \dots, p_B\}$ be a set of primes, the factor base. A relation is an integer $x$ for which $x^2 - N = \pm \prod p_j^{e_j}$ with $e_j \ge 0$ and a fixed sign; here $x$ is chosen with $x^2 > N$, so the sign is $+$. Its exponent vector is the word $v(x) \in \mathbb{F}_2^B$ with bit $j$ equal to $e_j \bmod 2$.

**Example P6.8.69 ($N = 4183$).** Take $P = \{2, 3, 5, 7, 11, 13\}$ and write the bits in this order, leftmost for $2$. Seven values of $x$ with $x^2 - N$ factored over $P$ give the relations in the table. Here $4183 = 47 \cdot 89$, and the prime $5$ does not occur in any of the seven values.

| $x$ | $x^2 - N$ | factorization | $v(x)$ |
|---|---|---|---|
| 65 | 42 | $2 \cdot 3 \cdot 7$ | 110100 |
| 68 | 441 | $3^2 \cdot 7^2$ | 000000 |
| 71 | 858 | $2 \cdot 3 \cdot 11 \cdot 13$ | 110011 |
| 72 | 1001 | $7 \cdot 11 \cdot 13$ | 000111 |
| 79 | 2058 | $2 \cdot 3 \cdot 7^3$ | 110100 |
| 82 | 2541 | $3 \cdot 7 \cdot 11^2$ | 010100 |
| 85 | 3042 | $2 \cdot 3^2 \cdot 13^2$ | 100000 |

**Theorem P6.8.70 (a dependency gives a congruence of squares).** If $I$ is a set of relations whose exponent vectors have xor $0$, then $X = \prod_{x \in I} x$ and $Y = \prod_j p_j^{E_j / 2}$, where $E_j = \sum_{x \in I} e_j(x)$, satisfy $X^2 \equiv Y^2 \pmod N$. The sets $I$ are the nonzero words of the left null space of the matrix whose rows are the vectors $v(x)$, and with $m$ relations and rank $r$ there are $2^{m - r} - 1$ of them.

Node: none · Lean: not yet stated

*Proof.* The xor of the vectors is zero exactly when each $E_j$ is even, so $Y$ is an integer. Then $X^2 = \prod x^2 \equiv \prod (x^2 - N) = \prod_j p_j^{E_j} = Y^2 \pmod N$. The sets $I$ are the words $y \in \mathbb{F}_2^m$ with $\bigoplus_i y_i v(x_i) = 0$, which is the left null space, of dimension $m - r$ by Section 8.2. $\square$

**Algorithm P6.8.71 (the dependency step).** The input is the exponent vectors of $m$ relations. The output is a basis of the dependencies.

Node: none · Lean: not yet stated

```text
dependencies(v_1, ..., v_m):
    tag_i := bit i of an m-bit word       # the set {i}
    run the xor basis on the pairs (v_i, tag_i), pivoting on the v part
    each pair whose v part becomes 0 gives the dependency tag
```

On the seven relations of the example the elimination, with the tags kept as in Section 8.2, finds that the rank is $3$, so $2^{7-3} - 1 = 15$ nonzero dependencies exist; a basis of four is $\{68\}$, $\{65, 79\}$, $\{65, 71, 72\}$ and $\{65, 82, 85\}$. They are easy to verify by hand: $v(68) = 0$; $v(65) = v(79)$; $110100 \oplus 110011 \oplus 000111 = 0$; and $110100 \oplus 010100 \oplus 100000 = 0$.

The first dependency gives $X = 68$ and $Y = 21$, since $441 = 21^2$, and $\gcd(68 - 21, 4183) = \gcd(47, 4183) = 47$. The second gives $42 \cdot 2058 = 86436 = 294^2$, so $Y = 294$ and $X = 65 \cdot 79 = 5135 \equiv 952$, and $\gcd(952 - 294, 4183) = \gcd(658, 4183) = 47$. The third gives $X = 65 \cdot 71 \cdot 72 \equiv 1823$ and $Y = 2 \cdot 3 \cdot 7 \cdot 11 \cdot 13 = 6006 \equiv 1823$: so $X \equiv Y$ and the gcd is $N$, which is useless. The fourth gives $X \equiv Y \equiv 1286$ again. So two of the four dependencies of the basis factor $N = 47 \cdot 89$ and two do not, and among all $15$ nonzero dependencies $8$ give a factor. A single dependency is close to a coin toss, which is why a sieve collects more relations than the rank requires.

**Proposition P6.8.72 (the number of relations).** With a factor base of $B$ primes, any $B + k$ relations have at least $2^k - 1$ nonzero dependencies.

Node: none · Lean: not yet stated

*Proof.* The rank is at most $B$, so $m - r \ge B + k - B = k$, and the count follows from the theorem. $\square$

#### Lights out

A grid of $n \times n$ lamps has each lamp on or off. Pressing the lamp at $(i, j)$ toggles that lamp and its neighbours above, below, left and right (those that exist). The question is which boards can be turned off, and by which presses.

**Definition P6.8.73 (the lights-out matrix).** Number the cells $(i, j)$, $0 \le i, j < n$, by $k = ni + j$. The matrix $A_n$ over $\mathbb{F}_2$ has $n^2$ rows and columns, with the entry $1$ in row $k$ and column $k'$ when the cells are the same or neighbours. A set of presses is a word $p$ of $n^2$ bits, a board is a word $b$, and the board after the presses $p$ on the empty board is $A_n p$.

**Example P6.8.74 ($n = 3$).** Boards are written by rows, leftmost character first. The board $101/010/101$ with the four corners and the centre lit is solved by pressing all nine lamps: a corner is toggled by itself and two neighbours, three times; an edge lamp by itself and three neighbours, four times; the centre by itself and four neighbours, five times. So exactly the corners and the centre change. The matrix is symmetric, since the neighbour relation is, and for $n = 3$ it is invertible, so each board has exactly one set of presses.

**Theorem P6.8.75 (solvability of lights out).** A board $b$ can be turned off, that is $b = A_n p$ for some $p$, if and only if $b \cdot u = 0$ for every $u$ with $A_n u = 0$. The number of presses that do it is then $2^{d_n}$, where $d_n = \dim \ker A_n$.

Node: none · Lean: not yet stated

*Proof.* Because $A_n$ is symmetric, $u \cdot (A_n x) = (A_n u) \cdot x$. If $A_n u = 0$ this is $0$ for each $x$, so $\operatorname{im} A_n \subseteq (\ker A_n)^{\perp}$. By Section 8.2 the left null space of a symmetric matrix is $\ker A_n$, and the theorem on solvability says the image equals the orthogonal complement of the left null space. The count is the one of Section 8.2. $\square$

The vectors $u$ of $\ker A_n$ are the quiet patterns: pressing them changes no lamp.

**Proposition P6.8.76 (the first row).** A set of presses $p$ with $A_n p = 0$ is determined by its first row, so $d_n \le n$.

Node: none · Lean: not yet stated

*Proof.* The lamp at $(i, j)$ is toggled by the presses at $(i, j)$, $(i \pm 1, j)$ and $(i, j \pm 1)$. If $A_n p = 0$ then the lamp $(0, j)$ gives $p_{1, j} = p_{0, j} \oplus p_{0, j-1} \oplus p_{0, j+1}$, so the second row is determined by the first. In the same way the lamp at $(i, j)$ gives $p_{i+1, j}$ from the rows $i$ and $i - 1$. So the first row determines all rows. $\square$

**Example P6.8.77 (the quiet patterns).** The dimension $d_n$ is $0$ for $n = 1, 2, 3, 6, 7, 8, 10, 12, 13, 15$, and $4, 2, 8, 6, 4$ for $n = 4, 5, 9, 11, 14$; the table holds for each $n \le 15$. For $n = 5$ the quiet patterns form a space with the basis $01110/10101/11011/10101/01110$ and $10101/10101/00000/10101/10101$, and a board is solvable if and only if it meets each of them in an even number of lit lamps. So $2^{23}$ of the $2^{25}$ boards of the $5 \times 5$ puzzle are solvable, and each solvable board has $4$ sets of presses.

### Examples

**Example P6.8.78 (an unsolvable $5 \times 5$ board).** The board with only the corner lamp $(0, 0)$ lit meets the second quiet pattern, which has a one at $(0, 0)$, in one lamp, so it cannot be turned off. The board with only the centre lamp lit meets both patterns evenly (the centre is zero in each) and can be solved.

**Example P6.8.79 (the all-lit board).** The all-lit $5 \times 5$ board meets the two patterns in $16$ and $12$ lamps, both even, so it is solvable, and the presses $00011/11011/11100/01110/10110$, fifteen of them, turn it off. To check a set of presses, count for each lamp the presses among itself and its neighbours: the count must be odd for a lit lamp.

### Exercises

Exercises 1 and 2 are about the shift register, Exercises 3, 4 and 5 about the matrix of Berlekamp, and Exercises 6 and 7 about the dependency step. Exercises 8, 9 and 10 are about lights out, and the last of them shows that the bound of Proposition P6.8.76 is attained for the $4 \times 4$ grid, where only one board in sixteen can be turned off.

1. [M20] For the register of three bits with $c = 011$, write the matrix $M$, list the states from $001$ and find the period. Compute the state after $100$ steps from $001$ in two ways: by running the register and by $M^{100}$ found with $M^2, M^4$, and so on.
2. [M25] For $n = 4$ and $c = 0101$ find the cycles of $\sigma$ on all $16$ states. Explain why $\sigma$ is a bijection and why no cycle has length $15$.
3. [M25] Run the method of Berlekamp on $f = x^6 + x^5 + x^4 + x^3 + x^2 + x + 1$: give the matrix $Q$, the null space of $Q \oplus I$, and the factors.
4. [M20] Show with the matrix of Berlekamp that $x^4 + x + 1$ is irreducible over $\mathbb{F}_2$, giving $Q$ and the rank of $Q \oplus I$.
5. [M25] Show that for each nonzero $f \in \mathbb{F}_2[x]$, squarefree or not, the dimension of $\{g \bmod f : g^2 \equiv g\}$ is the number of different irreducible factors of $f$. Check it for $f = x^3 + x^2 = x^2 (x + 1)$.
6. [M20] Take $N = 1927$ and the factor base $\{2, 3, 7, 13\}$. The values $x = 45, 46, 53, 74$ give $x^2 - N = 98, 189, 882, 3549$. Factor these, write the exponent vectors, find all dependencies, and factor $N$.
7. [M15] Show that a factor base of $B$ primes and $B + 10$ relations give at least $1023$ nonzero dependencies, and say why several of them are needed in practice.
8. [M22] Find the presses that solve the $3 \times 3$ boards $101/010/101$ and $010/100/000$.
9. [M25] Solve the $5 \times 5$ board with only the centre lamp lit, and show that the board with only a corner lamp lit has no solution.
10. [M25] Proposition P6.8.76 gives $d_n \le n$. Show that $d_4 = 4$: find the quiet patterns of the $4 \times 4$ grid whose first rows are $1000$, $0100$, $0010$ and $0001$, and explain why every first row then extends to a quiet pattern. Deduce that exactly $2^{12}$ of the $2^{16}$ boards of the $4 \times 4$ puzzle can be turned off.

### Lean

Mathlib has the matrices over a field and the powers of a matrix, and the Chinese remainder theorem for polynomials, but no statement about the matrix of Berlekamp, the quadratic sieve or the lights-out puzzle. The proofs of this section are on paper.

Lean: no statement in the project (not yet stated).

### Notes and history

The matrix of Berlekamp comes from the algorithm that Berlekamp published in 1967 for the factoring of polynomials over a finite field, and TAOCP Section 4.6.2 gives it for the field $\mathbb{F}_2$ and for other fields. The quadratic sieve was introduced by Pomerance in 1981, and the dependency step is the final one of the method of TAOCP Section 4.5.4. The analysis of lights out by linear algebra over $\mathbb{F}_2$ was published by Anderson and Feil in 1998. TAOCP Section 3.2.2 treats the shift registers as sequences of words. `Sho09` and `GaGe13` treat linear algebra over a field and the factoring of polynomials over finite fields in their chapters on those subjects.
