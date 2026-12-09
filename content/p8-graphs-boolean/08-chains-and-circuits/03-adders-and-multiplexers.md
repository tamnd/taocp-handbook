---
title: Adders and multiplexers
follows: "7.1.2"
sources: [CrHa11, Knu11]
requires: [P1, P2, P8.1, P8.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Adders and multiplexers

### Statement

Two small functions appear inside almost every larger computation: adding two binary numbers, and choosing one of several values by a number given in binary. This section builds chains for both, finds their costs when that is possible, and shows the trade between cost and depth that the adder offers. The first is a chain with a long carry path and few steps, and the second is a chain with a short carry path and more steps.

Write numbers in binary with the least significant bit first. For bits $x_0, \dots, x_{n-1}$ the number is $X = \sum_k x_k 2^k$. The inputs of an adder are the $2n$ bits of two numbers $X$ and $Y$, so a chain for it has $2n$ inputs, named $x_0, \dots, x_{n-1}, y_0, \dots, y_{n-1}$ in place of the numbering of Section 8.1.

**Definition P8.8.42 (half adder and full adder).** The *half adder* has the inputs $x, y$ and the two outputs $s = x \oplus y$ and $c = x \wedge y$, the sum bit and the carry bit of $x + y$. The *full adder* has the inputs $x, y, z$ and the outputs $s = x \oplus y \oplus z$ and $c = \langle x\,y\,z \rangle$, the majority, which is $1$ when at least two of $x, y, z$ are $1$. In both cases $x + y\,(+\,z) = s + 2c$ as integers.

Node: none · Lean: not yet stated

**Example P8.8.43 (the half adder).** For $x = y = 1$ the sum bit is $0$ and the carry bit is $1$, and $1 + 1 = 0 + 2 \cdot 1$. For $x = 1$, $y = 0$ the outputs are $s = 1$, $c = 0$.

**Example P8.8.44 (the full adder).** For $(x, y, z) = (1, 1, 0)$ the outputs are $s = 0$, $c = 1$, and for $(1, 1, 1)$ they are $s = 1$, $c = 1$, as $3 = 1 + 2 \cdot 1$. The majority has the table $00010111$ in the order of Section 8.1.

**Definition P8.8.45 (the adder).** The *$n$-bit adder* is the function with the $2n$ inputs $x_0, \dots, x_{n-1}, y_0, \dots, y_{n-1}$ and the $n + 1$ outputs $z_0, \dots, z_n$, the bits of the sum $X + Y$. The *carry into position $k$* is $c_k = 1$ if $\sum_{i<k} (x_i + y_i) 2^i \ge 2^k$ and $c_k = 0$ otherwise, so $c_0 = 0$ and $z_n = c_n$ is the carry out.

Node: none · Lean: not yet stated

**Example P8.8.46 (a 3-bit sum).** Take $X = 6$ and $Y = 3$, that is $x = (0, 1, 1)$ and $y = (1, 1, 0)$. Then $X + Y = 9$ has the bits $z = (1, 0, 0, 1)$, and the carries into positions $1, 2, 3$ are $0, 1, 1$.

**Example P8.8.47 (the carries from the bits).** The carry into position $k + 1$ is the majority of $x_k$, $y_k$ and $c_k$, and the sum bit is $z_k = x_k \oplus y_k \oplus c_k$. For $X = 7$, $Y = 1$ the carries $c_1, c_2, c_3$ are all $1$ and the sum bits are $z = (0, 0, 0, 1)$.

**Definition P8.8.48 (multiplexer).** The *multiplexer* $\mathrm{mux}(s; y, z)$ is the function of three variables with value $y$ if $s = 0$ and value $z$ if $s = 1$. For $k \ge 1$ the *$k$-selector multiplexer* has $k$ selector inputs $s_0, \dots, s_{k-1}$ and $2^k$ data inputs $d_0, \dots, d_{2^k - 1}$, and its value is $d_m$ where $m = \sum_j s_j 2^j$.

Node: none · Lean: not yet stated

**Example P8.8.49 (one selector).** The function $\mathrm{mux}(s; y, z) = (\bar s \wedge y) \vee (s \wedge z)$ has the table $00100111$ if the inputs are $x_1 = s$, $x_2 = y$, $x_3 = z$ in the order of Section 8.1, and it takes the value of $y$ for $s = 0$.

**Example P8.8.50 (two selectors).** For $k = 2$ the value is $d_0, d_1, d_2, d_3$ for $(s_0, s_1) = (0,0), (1,0), (0,1), (1,1)$, so $s_0$ selects within a pair and $s_1$ selects the pair. The function has $2 + 4 = 6$ inputs.

The first result fixes the sizes of the smallest pieces.

**Proposition P8.8.51 (the small adders).** The half adder has cost $2$ and depth $1$. The full adder is computed by a chain of $5$ steps and depth $3$, and no chain of $4$ steps computes both of its outputs. The outputs have costs $C(s) = 2$ and $C(c) = 4$ separately.

Node: none · Lean: not yet stated

The pair $(s, c)$ costs less than the sum $2 + 4$ of the costs, because the chain for $s$ contains a node that helps the carry.

*Proof.* The functions $x \oplus y$ and $x \wedge y$ are different, and each is a step of its own, so the half adder costs at least $2$, and the chain with these two steps has depth $1$. For the full adder, take the steps $u = x \oplus y$, $s = u \oplus z$, $a = u \wedge z$, $b = x \wedge y$ and $c = a \vee b$. The first two give $s$. The carry is correct because if $x = y$ then $u = 0$, $a = 0$ and $c = b = x$, which is the majority of $x, x, z$, and if $x \ne y$ then $u = 1$, $b = 0$ and $c = z$, which is the majority of $x, \bar x, z$. The depths are $1, 2, 2, 1, 3$. The costs $C(s) = 2$ and $C(c) = 4$ and the impossibility of $4$ steps for the pair are the result of the exhaustive search over normal chains described in Section 8.1: of the $30066$ sets of four nodes reachable by normal chains from the three inputs, none contains both $x \oplus y \oplus z$ and the majority, while $412948$ sets of five nodes are reached and $30$ of them contain both. By the lemma on normal chains this search covers all chains, since both outputs are normal functions. $\square$

The proposition says that a full adder is five operations, and the next theorem chains $n$ of them.

**Theorem P8.8.52 (the ripple adder).** For $n \ge 1$ the $n$-bit adder is computed by a chain of $5n - 3$ steps in which every output has depth at most $2n - 1$.

Node: none · Lean: not yet stated

The chain follows the school method: one half adder at the lowest position and a full adder at each position above it, each handing its carry to the next.

*Proof.* Let $u_k = x_k \oplus y_k$ and $g_k = x_k \wedge y_k$ for $0 \le k < n$. Put $c_0 = 0$ and for $k \ge 1$ let $c_{k+1} = (u_k \wedge c_k) \vee g_k$, which equals the majority of $x_k, y_k, c_k$ by the proof of the proposition above, and $z_k = u_k \oplus c_k$. At position $0$ the carry $c_0$ is $0$, so $z_0 = u_0$ and $c_1 = g_0$ and these two cost the two steps $u_0, g_0$. At each position $k \ge 1$ there are five steps $u_k, g_k, a_k = u_k \wedge c_k, z_k, c_{k+1}$, and in total $2 + 5(n-1) = 5n - 3$ steps, where for $k = n - 1$ the output $c_n = z_n$ is the last of them. These values are the carries and the sum bits of the definition. Let $q_k = \sum_{i<k}(x_i + y_i)2^i$, so that $q_k < 2^{k+1}$ and $c_k = 1$ exactly when $q_k \ge 2^k$. Write $q_k = 2^k c_k + r$ with $0 \le r < 2^k$. Then $q_{k+1} = 2^k(c_k + x_k + y_k) + r$, which is at least $2^{k+1}$ exactly when $c_k + x_k + y_k \ge 2$, so $c_{k+1}$ is the majority of $x_k, y_k, c_k$. The bit $k$ of $X + Y$ is the bit $k$ of $q_{k+1}$, since the remaining terms are multiples of $2^{k+1}$, and it is $(c_k + x_k + y_k) \bmod 2 = z_k$. So the chain is correct. For the depth, $\delta(u_k) = \delta(g_k) = 1$, $\delta(c_1) = 1$, and $\delta(c_{k+1}) = \max(\delta(u_k), \delta(c_k)) + 2$ whenever $k \ge 1$, that is $\delta(c_k) = 2k - 1$ by induction from $\delta(c_1) = 1$. Then $\delta(z_k) = \delta(c_k) + 1 = 2k$ for $1 \le k \le n - 1$, and $\delta(z_n) = \delta(c_n) = 2n - 1$, so all depths are at most $2n - 1$. $\square$

**Example P8.8.53 (small adders).** The chain has $2, 7, 12, 17$ steps for $n = 1, 2, 3, 4$ and depth $1, 3, 5, 7$, as a run over every input confirms for $n \le 6$. For $n = 8$ it has $37$ steps and depth $15$.

**Example P8.8.54 (a long path).** For $x = (1, 1, \dots, 1)$ and $y = (1, 0, \dots, 0)$ the carry changes at every position, from $c_1$ up to $c_n$, so the sum bit $z_n$ is $1$ and the chain really has to wait for the whole path. For $X = 2^n - 1$ and $Y = 1$ the sum is $2^n$ and all the bits $z_0, \dots, z_{n-1}$ are $0$.

The lower bounds come from the support theorem of Section 8.1.

**Corollary P8.8.55 (lower bounds for the adder).** The carry out $z_n$ of the $n$-bit adder depends on all $2n$ inputs, so it needs at least $2n - 1$ steps in any chain and has depth at least $1 + \lceil \log_2 n \rceil$.

Node: none · Lean: not yet stated

*Proof.* Fix $i$. Choose $x_j = 1$ and $y_j = 0$ for all $j \ne i$. If $y_i = 0$ the sum is $2^n - 1$ and the carry out is $0$. If $y_i = 1$ the sum is $2^n - 1 + 2^i \ge 2^n$ and the carry out is $1$. Hence $z_n$ depends on $y_i$, and by the symmetry of $X$ and $Y$ in the sum it depends on $x_i$ as well. So the function depends on $s = 2n$ variables. By the support theorem a chain needs at least $s - 1 = 2n - 1$ steps and the depth is at least $\lceil \log_2 2n \rceil = 1 + \lceil \log_2 n \rceil$. $\square$

The gap between the depths, $2n - 1$ and about $\log_2 n$, is large for large $n$, and a different bracketing of the same carry rule closes most of it. The idea is to compute the carry of a block of adjacent positions, from two numbers in the block, as a pair that does not depend on what comes into the block from below.

For positions $i, \dots, j$ let $m = j - i + 1$ and let $X, Y$ be the numbers formed by the bits there. The *block generate* is $G = 1$ if $X + Y \ge 2^m$ and the *block propagate* is $P = 1$ if $X + Y = 2^m - 1$, and both are $0$ otherwise. For a single position these are $G = x \wedge y$ and $P = x \oplus y$.

**Lemma P8.8.56 (blocks).** For a block with a carry $c \in \{0,1\}$ into its lowest position, the carry out is $G \vee (P \wedge c)$. If $H$ is a block directly above a block $L$, then the union block has $G = G_H \vee (P_H \wedge G_L)$ and $P = P_H \wedge P_L$.

Node: none · Lean: not yet stated

*Proof.* The carry out of the block with carry-in $c$ is $1$ exactly when $X + Y + c \ge 2^m$. For $c = 0$ this is $G$. For $c = 1$ it is $X + Y \ge 2^m - 1$, that is $G = 1$ or $P = 1$. So the value is $G \vee (P \wedge c)$ in both cases. For the union let the block $L$ have $m_L$ positions and $H$ have $m_H$, and let $a = X_H + Y_H$ and $b = X_L + Y_L$, so that $X + Y = 2^{m_L} a + b$ with $0 \le b \le 2^{m_L + 1} - 2$. Write $b = 2^{m_L} G_L + b'$ with $0 \le b' < 2^{m_L}$, which is possible because $G_L = 1$ exactly when $b \ge 2^{m_L}$. Then $X + Y = 2^{m_L}(a + G_L) + b'$. So $X + Y \ge 2^{m_L + m_H}$ exactly when $a + G_L \ge 2^{m_H}$, that is when $G_H = 1$, or $P_H = 1$ and $G_L = 1$. Further $X + Y = 2^{m_L + m_H} - 1$ exactly when $b' = 2^{m_L} - 1$ and $a + G_L = 2^{m_H} - 1$. If $G_L = 1$ then $b = 2^{m_L + 1} - 1$ is impossible, so $G_L = 0$, $b = 2^{m_L} - 1$, which is $P_L = 1$, and $a = 2^{m_H} - 1$, which is $P_H = 1$. Conversely $P_L = P_H = 1$ gives $G_L = 0$, $b' = 2^{m_L} - 1$ and $a = 2^{m_H} - 1$. $\square$

**Theorem P8.8.57 (the prefix carry).** For $n \ge 1$ the carry out $z_n$ of the $n$-bit adder is computed by a chain of at most $5n - 3$ steps and of depth at most $1 + 2\lceil \log_2 n \rceil$.

Node: none · Lean: not yet stated

The pairs $(G, P)$ of adjacent blocks combine by the rule of the lemma at the cost of three steps, and any bracketing of the $n$ single positions is allowed. A balanced bracketing has height $\lceil \log_2 n \rceil$.

*Proof.* Compute the $n$ pairs $(g_k, u_k) = (x_k \wedge y_k, x_k \oplus y_k)$ for the blocks of single positions, which is $2n$ steps at depth $1$. Merge neighbours: the block $H$ above the block $L$ has $t = P_H \wedge G_L$, $G = G_H \vee t$ and $P = P_H \wedge P_L$, three steps, and a block left without a neighbour is carried to the next round unchanged. Round $\ell$ halves the number of blocks, rounded up, so after $\lceil \log_2 n \rceil$ rounds there is one block, the whole of positions $0, \dots, n-1$, with $n - 1$ merges in total. The cost is $2n + 3(n - 1) = 5n - 3$. By the lemma the $G$ of the whole block is $1$ exactly when $X + Y \ge 2^n$, that is the carry out. A merge produces $G$ at depth $\max(\delta(G_H), \delta(P_H), \delta(G_L)) + 2$ and $P$ at depth one more than the larger of its arguments, so by induction a block built in $\ell$ rounds has depth at most $1 + 2\ell$, and the final block has depth at most $1 + 2\lceil \log_2 n \rceil$. The arguments of each step are different nodes, because they are distinct entries of the list of blocks. $\square$

**Example P8.8.58 (eight positions).** For $n = 8$ the chain has $37$ steps and depth $7$, against $37$ steps and depth $15$ for the ripple chain, and the check over all $2^{16}$ inputs confirms the carry. The prefix chain computes only the carry out, which is the last output of the ripple chain, and it has the same bound $5n - 3$ on the cost as the whole ripple chain.

**Example P8.8.59 (the other sum bits).** The sum bit $z_k = u_k \oplus c_k$ needs the carry $c_k$ into position $k$, which is the block generate of positions $0, \dots, k-1$. Building one tree for each $k$, sharing the first $2n$ steps, gives all $n + 1$ outputs in at most $2n + 3n(n-1)/2 + (n - 1)$ steps and depth at most $2 + 2\lceil \log_2 n \rceil$. For $n = 8$ these are $107$ steps and depth $8$, against $37$ steps and depth $15$ for the ripple adder, and a run over all inputs confirms the sums for $n \le 6$. The cost is quadratic in $n$ here, because the trees for different $k$ do not share any block.

The next results are about choosing, and the multiplexer is exactly as expensive as the smallest functions of three variables allow.

**Theorem P8.8.60 (the multiplexer).** The function $\mathrm{mux}(s; y, z)$ has cost $3$ and depth $2$. The $k$-selector multiplexer is computed by a chain of $3(2^k - 1)$ steps and depth $2k$.

Node: none · Lean: not yet stated

For the lower bound the proof looks at the last step of a short chain; for the upper bounds it chooses within pairs and then within pairs of pairs.

*Proof.* The chain $a = y \wedge \bar s$, $b = z \wedge s$, $f = a \vee b$ computes the multiplexer in $3$ steps and depth $2$. The function depends on three variables, so the support theorem gives at least $2$ steps and depth at least $\lceil \log_2 3 \rceil = 2$. Suppose two steps sufficed. The last step must use the third variable, so $f = h \circ w$ where $w$ is one of the variables and $h = h(p, q)$ is the first step on the other two. Fix $w$ at the value $0$ and at $1$. Then $f$ is, in each case, a function of the single value $h(p, q)$, so it is $0$, $1$, $h$ or $\bar h$. A restriction that is not constant is then $h$ or $\bar h$, so two non-constant restrictions are equal or complementary. If $w = s$ the restrictions are $y$ and $z$, and $h = h(y, z)$. They are neither equal nor complementary. If $w = y$ the restrictions are $s \wedge z$ at $y = 0$ and $\bar s \vee z$ at $y = 1$, with $h = h(s, z)$. They differ at $(s, z) = (0, 0)$ and agree at $(1, 1)$, so they are neither equal nor complementary. If $w = z$ the restrictions are $\bar s \wedge y$ and $s \vee y$, with $h = h(s, y)$. They differ at $(1, 0)$ and agree at $(0, 1)$. In each case there is a contradiction, so $3$ steps are needed.

For $k$ selectors use induction on $k$. Group the data inputs in pairs $(d_{2i}, d_{2i+1})$ and apply the chain above with the selector $s_0$ to each pair, which gives $e_i = d_{2i + s_0}$ at $3$ steps for each of the $2^{k-1}$ pairs. Then apply the $(k-1)$-selector multiplexer with the selectors $s_1, \dots, s_{k-1}$ to $e_0, \dots, e_{2^{k-1} - 1}$. It returns $e_{m'}$ with $m' = \sum_{j \ge 1} s_j 2^{j-1}$, and $e_{m'} = d_{2m' + s_0} = d_m$. The cost satisfies $T_k = 3 \cdot 2^{k-1} + T_{k-1}$ with $T_1 = 3$, so $T_k = 3(2^k - 1)$. The depth satisfies $\Delta_k = 2 + \Delta_{k-1}$ with $\Delta_1 = 2$, so $\Delta_k = 2k$. $\square$

**Example P8.8.61 (two selectors).** For $k = 2$ the chain has $9$ steps and depth $4$. For $k = 3$ it has $21$ steps and depth $6$. A run over all $2^{k + 2^k}$ inputs confirms the values for $k \le 3$.

**Example P8.8.62 (a table lookup).** Let the data inputs $d_0, \dots, d_{2^k - 1}$ be the table of a function $f$ of $k$ variables and the selectors the variables $s_0, \dots, s_{k-1}$. Then the multiplexer returns $f(s)$, so one chain with $k + 2^k$ inputs serves all $2^{2^k}$ functions of $k$ variables. For $k = 2$ it has $6$ inputs and $9$ steps.

The sum of two words has a second description that does not use the carry chain, and it is the basis of word-parallel programs.

**Theorem P8.8.63 (sum of words).** For integers $X, Y \ge 0$ with the binary operations applied bitwise, $X + Y = (X \oplus Y) + 2(X \wedge Y)$ and $X + Y = (X \vee Y) + (X \wedge Y)$.

Node: none · Lean: not yet stated

*Proof.* For bits $a, b$ one has $a + b = (a \oplus b) + 2(a \wedge b)$, as the four cases show: $0 + 0 = 0 + 0$, $0 + 1 = 1 + 0$, $1 + 0 = 1 + 0$ and $1 + 1 = 0 + 2$. Multiply by $2^k$ for the bits at position $k$ and add over all $k$, and the first identity follows. Also $a + b = (a \vee b) + (a \wedge b)$ in the same four cases, and the second identity follows in the same way. $\square$

**Example P8.8.64 (the identity at work).** For $X = 11 = 1011_2$ and $Y = 6 = 0110_2$ one has $X \oplus Y = 1101_2 = 13$ and $X \wedge Y = 0010_2 = 2$, and $13 + 4 = 17 = 11 + 6$. Repeating the replacement $(X, Y) \to (X \oplus Y, 2(X \wedge Y))$ gives $(11, 6) \to (13, 4) \to (9, 8) \to (1, 16) \to (17, 0)$.

**Example P8.8.65 (a check).** The first identity holds for all $X, Y < 2^w$ with $w \le 8$, by a direct computation over all $2^{2w}$ pairs, and the proof above gives it for every $w$.

### Examples

**Example P8.8.66 (the cost of adding).** For $n = 4$ the ripple adder costs $17$ steps, the carry out needs at least $7$ and at most $17$, and the carry out alone by the prefix chain takes $17$ steps and depth $5$. The ripple chain has depth $7$ for the carry out, so the prefix form saves two levels at $n = 4$ and $8$ at $n = 8$.

**Example P8.8.67 (a comparison as a carry).** Let $X, Y$ be $n$-bit numbers and $\bar Y = 2^n - 1 - Y$ the number with complemented bits. Then $X > Y$ exactly when $X + \bar Y \ge 2^n$, that is when the carry out of $X + \bar Y$ is $1$. So the comparison $X > Y$ costs at most $5n - 3$ steps and has depth at most $1 + 2\lceil \log_2 n \rceil$ by the prefix theorem, because the complements are free in the operations. For $n = 3$, $X = 5$, $Y = 3$: $\bar Y = 4$, $X + \bar Y = 9 \ge 8$ and indeed $5 > 3$.

### Exercises

Exercises 1 to 3 compute with the adders, Exercises 4 and 5 use the block rule and the word identity, and Exercises 6 and 7 are about multiplexers and about the rule of the lemma on blocks.

1. [10] Give the outputs of the full adder for all eight inputs, and check that $x + y + z = s + 2c$ in each case.
2. [M20] Show that the chain $u = x \oplus y$, $v = x \oplus z$, $w = u \wedge v$, $c = x \oplus w$, $s = u \oplus z$ computes the full adder, and give the depth of each output. Compare with the chain of the text.
3. [M20] Give the cost and depth of the ripple adder and the prefix carry for $n = 16$, and the lower bounds of the corollary.
4. [M25] Show that $X > Y$ for $n$-bit numbers is the carry out of $X + \bar Y$, and deduce that the comparison has depth at most $1 + 2\lceil \log_2 n \rceil$. How would the comparison $X \ge Y$ change?
5. [M20] Prove $X \vee Y = (X \oplus Y) + (X \wedge Y)$ for nonnegative integers, and deduce $X + Y = (X \vee Y) + (X \wedge Y)$.
6. [M20] Show that the $3$-selector multiplexer, with the eight data inputs set to a table, computes any function of three variables. State the cost and depth of the chain of the theorem, and explain why the cost exceeds $C_3 = 4$.
7. [M25] The combination $(G_H, P_H) \circ (G_L, P_L) = (G_H \vee (P_H \wedge G_L),\ P_H \wedge P_L)$ is an operation on pairs of bits. Show that it is associative, and that the carry out of the $n$-bit adder is the first component of $(g_{n-1}, u_{n-1}) \circ \dots \circ (g_0, u_0)$.

### Lean

Neither Mathlib nor the project has Boolean chains or the adder as a chain, so the theorems of this section are not stated.

### Notes and history

The full adder with five operations is the standard cell of hardware design, and the ripple chain is the school method of addition written as a program. The prefix form comes from the carry-lookahead adders of the late 1950s, and its pairs of generate and propagate signals with the associative combine are the root of the parallel prefix circuits of Ladner and Fischer and of Brent and Kung. The identity for words is the basis of the bit tricks of Section 7.1.3 of TAOCP, which shows how a single machine word carries many small additions. The multiplexer is the unit of the recursion of Shannon in Section 8.2.
