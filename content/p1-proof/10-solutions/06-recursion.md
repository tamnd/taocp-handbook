---
title: Solutions to Chapter 6
sources: [Vel19, LLM18]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Solutions to Chapter 6: Recursion and structural induction

### Section 6.1: Recursive definitions

**Exercise 6.1-1.** Each value comes from the one before. The factorials for $n = 0, \dots, 8$ are $1, 1, 2, 6, 24, 120, 720, 5040, 40320$, and the powers $2^n$ are $1, 2, 4, 8, 16, 32, 64, 128, 256$.

**Exercise 6.1-2.** Put $S(0) = 0$ and $S(n + 1) = S(n) + (n + 1)$. Base: $0 = 0 \cdot 1/2$. Step: $S(k + 1) = k(k + 1)/2 + (k + 1) = (k + 1)(k + 2)/2$.

**Exercise 6.1-3.** Dropping the last digit is a floor division by $10$. So $d(n) = 1$ for $1 \le n \le 9$ and $d(n) = 1 + d(\lfloor n/10 \rfloor)$ for $n \ge 10$. Then $d(2024) = 1 + d(202) = 2 + d(20) = 3 + d(2) = 4$, and $d(10^6) = 7$ by the chain through $10^5, \dots, 10, 1$.

**Exercise 6.1-4.** Everything rests on $10 \equiv 1 \pmod 9$. Let $s(n) = n$ for $n \le 9$ and $s(n) = s(\lfloor n/10 \rfloor) + (n \bmod 10)$ for $n \ge 10$. Strong induction on $n$: for $n \le 9$, $s(n) = n$. For $n \ge 10$ write $n = 10q + t$ with $t = n \bmod 10$ and $q < n$. By hypothesis $s(q) \equiv q$, and $s(n) = s(q) + t \equiv q + t \equiv 10q + t = n \pmod 9$. For $2^{20} = 1048576$ the digit sum is $1 + 0 + 4 + 8 + 5 + 7 + 6 = 31$.

**Exercise 6.1-5.** The values $1, 3, 7, 15, 31$ suggest $a_n = 2^{n+1} - 1$. Base: $a_0 = 1 = 2^1 - 1$. Step: $a_{k+1} = 2(2^{k+1} - 1) + 1 = 2^{k+2} - 1$.

**Exercise 6.1-6.** Adding $1$ to the count turns it into a Fibonacci sequence. A call on $n \ge 2$ is one call followed by the calls of its two subcalls, so $C(0) = C(1) = 1$ and $C(n) = C(n - 1) + C(n - 2) + 1$. Hence $D(n) = C(n) + 1$ has $D(n) = D(n - 1) + D(n - 2)$, and $D(n) = 2F_{n+1}$ by strong induction: $D(0) = 2 = 2F_1$, $D(1) = 2 = 2F_2$, and $D(k + 2) = 2F_{k+2} + 2F_{k+1} = 2F_{k+3}$. For $n = 20$ the number of calls is $2F_{21} - 1 = 2 \cdot 10946 - 1 = 21891$.

**Exercise 6.1-7.** Doubling and adding $1$ agree only on the value $1$. Both give $f(0) = 1$ and $f(1) = 2$. At $n = 2$ the first gives $4$ and the second $3$, so $n = 2$ is the least difference: the first defines $2^n$ and the second $n + 1$.

**Exercise 6.1-8.** The rule uses two earlier values, so the induction must be strong. Let $F$ and $F'$ satisfy the rules. For $n = 0$ and $n = 1$ the values agree by the rules. For $n \ge 2$, $F(n) = F(n - 1) + F(n - 2) = F'(n - 1) + F'(n - 2) = F'(n)$, using the hypothesis for $n - 1$ and $n - 2$.

**Exercise 6.1-9.** The second argument must shrink. For $n > 0$ the remainder $m \bmod n$ is in $\{0, \dots, n - 1\}$, so the second argument of the call is smaller than $n$. A decreasing chain of natural numbers is finite, so the recursion ends at $n = 0$. For $(2024, 1024)$: $\gcd(2024, 1024) = \gcd(1024, 1000) = \gcd(1000, 24) = \gcd(24, 16) = \gcd(16, 8) = \gcd(8, 0) = 8$.

**Exercise 6.1-10.** Induct on $n$ within each row. $A(1, 0) = A(0, 1) = 2$ and $A(1, n + 1) = A(0, A(1, n)) = A(1, n) + 1$, so $A(1, n) = n + 2$ by induction. $A(2, 0) = A(1, 1) = 3$ and $A(2, n + 1) = A(1, A(2, n)) = A(2, n) + 2$, so $A(2, n) = 2n + 3$ by induction.

### Section 6.2: Lists and trees

**Exercise 6.2-1.** Unfold the definitions. $\mathrm{app}([1, 2], [3, 4]) = [1, 2, 3, 4]$, $\mathrm{rev}([1, 2, 3, 4]) = [4, 3, 2, 1]$ and $\mathrm{len}([5, 6, 7]) = 3$.

**Exercise 6.2-2.** Induct on $x$, since $\mathrm{app}$ recurses on its first argument, with $\mathrm{app}(\mathrm{nil}, \mathrm{nil}) = \mathrm{nil}$ and $\mathrm{app}(\mathrm{cons}(a, x), \mathrm{nil}) = \mathrm{cons}(a, \mathrm{app}(x, \mathrm{nil})) = \mathrm{cons}(a, x)$.

**Exercise 6.2-3.** Induct on $x$. For $x = \mathrm{nil}$ both sides are $\mathrm{app}(y, z)$. For $\mathrm{cons}(a, x)$ the left side is $\mathrm{cons}(a, \mathrm{app}(\mathrm{app}(x, y), z))$ and the right side is $\mathrm{cons}(a, \mathrm{app}(x, \mathrm{app}(y, z)))$. They agree by the hypothesis.

**Exercise 6.2-4.** Induct on $x$. For $\mathrm{nil}$: $\mathrm{len}(\mathrm{app}(\mathrm{nil}, y)) = \mathrm{len}(y) = 0 + \mathrm{len}(y)$. For $\mathrm{cons}(a, x)$: $\mathrm{len}(\mathrm{cons}(a, \mathrm{app}(x, y))) = 1 + \mathrm{len}(x) + \mathrm{len}(y) = \mathrm{len}(\mathrm{cons}(a, x)) + \mathrm{len}(y)$. For the reverse: $\mathrm{len}(\mathrm{rev}(x)) = \mathrm{len}(x)$, by induction: $\mathrm{len}(\mathrm{rev}(\mathrm{nil})) = 0$, and $\mathrm{len}(\mathrm{rev}(\mathrm{cons}(a, x))) = \mathrm{len}(\mathrm{app}(\mathrm{rev}(x), [a])) = \mathrm{len}(x) + 1$ by the law just shown and the hypothesis.

**Exercise 6.2-5.** The nodes are $\ell + i$, and $\ell = i + 1$ (Theorem P1.6.21) gives $2i + 1$. A tree with $50$ leaves has $i = 49$ internal nodes and $99$ nodes in all.

**Exercise 6.2-6.** Both laws go by induction on $x$, and each leans on the laws before it. Write $\bar x$ for $\mathrm{rev}(x)$ and $x \cdot y$ for $\mathrm{app}(x, y)$, so that the definition reads $\overline{\mathrm{cons}(a, x)} = \bar x \cdot [a]$. Law 4 for $\mathrm{nil}$ says $\bar y = \bar y \cdot \mathrm{nil}$, which is law 1. For $\mathrm{cons}(a, x)$, the hypothesis and then law 2 give $\overline{\mathrm{cons}(a, x) \cdot y} = \overline{\mathrm{cons}(a, x \cdot y)} = \overline{x \cdot y} \cdot [a] = (\bar y \cdot \bar x) \cdot [a] = \bar y \cdot (\bar x \cdot [a]) = \bar y \cdot \overline{\mathrm{cons}(a, x)}$. Law 5 for $\mathrm{nil}$ is immediate, and for $\mathrm{cons}(a, x)$ law 4, $\overline{[a]} = [a]$ and the hypothesis give $\overline{\bar x \cdot [a]} = \overline{[a]} \cdot \bar{\bar x} = [a] \cdot x = \mathrm{cons}(a, x)$. For $x = [1, 2]$ and $y = [3]$ both sides of law 4 are $[3, 2, 1]$.

**Exercise 6.2-7.** Each level at most doubles the leaves. By structural induction: the leaf has $1 = 2^0$ leaf, and the subtrees of $\mathrm{node}(L, R)$ have height at most $h - 1$, so $\ell = \ell(L) + \ell(R) \le 2^{h-1} + 2^{h-1} = 2^h$ by the hypothesis. The nodes are $\ell + i = 2\ell - 1 \le 2^{h+1} - 1$, since $i = \ell - 1$ (Theorem P1.6.21).

**Exercise 6.2-8.** The accumulator changes in each call, so the claim covers every accumulator at once: $\mathrm{rv}(x, y) = \mathrm{app}(\mathrm{rev}(x), y)$ for all lists $y$, by induction on $x$. For $\mathrm{nil}$: $\mathrm{rv}(\mathrm{nil}, y) = y = \mathrm{app}(\mathrm{nil}, y)$. For $\mathrm{cons}(a, x)$: $\mathrm{rv}(\mathrm{cons}(a, x), y) = \mathrm{rv}(x, \mathrm{cons}(a, y)) = \mathrm{app}(\mathrm{rev}(x), \mathrm{cons}(a, y))$ by the hypothesis applied to the list $\mathrm{cons}(a, y)$. On the other side, $\mathrm{app}(\mathrm{rev}(\mathrm{cons}(a, x)), y) = \mathrm{app}(\mathrm{app}(\mathrm{rev}(x), [a]), y) = \mathrm{app}(\mathrm{rev}(x), \mathrm{app}([a], y)) = \mathrm{app}(\mathrm{rev}(x), \mathrm{cons}(a, y))$ by law 2. Then $\mathrm{rv}(x, \mathrm{nil}) = \mathrm{app}(\mathrm{rev}(x), \mathrm{nil}) = \mathrm{rev}(x)$ by law 1.

**Exercise 6.2-9.** The five trees with $3$ internal nodes, all with $4$ leaves, are $\mathrm{node}(\bullet, \mathrm{node}(\bullet, \mathrm{node}(\bullet, \bullet)))$ of height $3$; $\mathrm{node}(\bullet, \mathrm{node}(\mathrm{node}(\bullet, \bullet), \bullet))$ of height $3$; $\mathrm{node}(\mathrm{node}(\bullet, \bullet), \mathrm{node}(\bullet, \bullet))$ of height $2$; $\mathrm{node}(\mathrm{node}(\bullet, \mathrm{node}(\bullet, \bullet)), \bullet)$ of height $3$; $\mathrm{node}(\mathrm{node}(\mathrm{node}(\bullet, \bullet), \bullet), \bullet)$ of height $3$. Their number is the Catalan number $5$.

**Exercise 6.2-10.** Induct on the definition of $S$. The empty string has $0$ brackets of each kind and no nonempty initial segment. For $(u)v$ with $u$ and $v$ in $S$, the numbers of left and right brackets are $1 + L_u + L_v$ and $1 + R_u + R_v$, equal by the hypothesis. An initial segment of $(u)v$ is the empty string, or $($ followed by an initial segment $p$ of $u$ (the excess of left brackets is $1$ plus that of $p$, so at least $1$), or $(u)$ followed by an initial segment $q$ of $v$ (the excess is $0$ plus that of $q$, so at least $0$).
### Section 6.3: Recursive algorithms

**Exercise 6.3-1.** Unfold to $n = 0$, then multiply up. $\mathrm{pw}(2, 10) = \mathrm{pw}(2, 5)^2$, $\mathrm{pw}(2, 5) = 2 \cdot \mathrm{pw}(2, 4)$, $\mathrm{pw}(2, 4) = \mathrm{pw}(2, 2)^2$, $\mathrm{pw}(2, 2) = \mathrm{pw}(2, 1)^2$, $\mathrm{pw}(2, 1) = 2 \cdot \mathrm{pw}(2, 0) = 2$. The values going up are $2, 4, 16, 32, 1024$, with $5$ multiplications, as $\lfloor \log_2 10 \rfloor + \nu(10) = 3 + 2 = 5$.

**Exercise 6.3-2.** The moves, written (from, to), for $\mathrm{H}(3, a, b, c)$ are $(a, b), (a, c), (b, c), (a, b), (c, a), (c, b), (a, b)$. The first three move two disks to $c$, the fourth moves the largest, and the last three bring the two back onto it.

**Exercise 6.3-3.** The procedure moves $n - 1$ disks twice and the largest once, so $H(0) = 0$ and $H(n) = 2H(n - 1) + 1$, which give $H(n) = 2^n - 1$: base $0 = 2^0 - 1$, step $2(2^k - 1) + 1 = 2^{k+1} - 1$. For $n = 64$ the number is $2^{64} - 1 = 18446744073709551615$. At one move per second this is about $5.85 \cdot 10^{11}$ years, nearly $585$ billion.

**Exercise 6.3-4.** Sort the ways by their last step. Let $c(n)$ be the number of ways. The last step is of $1$ (before it $n - 1$ steps) or of $2$ (before it $n - 2$ steps), so $c(n) = c(n - 1) + c(n - 2)$ for $n \ge 2$, with $c(0) = c(1) = 1$. These are $F_1$ and $F_2$ with the same recurrence, so $c(n) = F_{n+1}$ by strong induction. For $n = 10$ the count is $F_{11} = 89$.

**Exercise 6.3-5.** The invariant says that $r$ holds the part found and $b^e$ the part still to come. At the start $r \cdot b^e = 1 \cdot x^n$. In a pass with $e$ even, $r b^e = r (b \cdot b)^{e/2}$. With $e$ odd, $r b^e = (rb)(b \cdot b)^{(e-1)/2}$ and $\lfloor e/2 \rfloor = (e - 1)/2$. So the invariant holds after each pass. For $x = 2$ and $n = 13$ the values $(r, b, e)$ after the passes are $(2, 4, 6)$, $(2, 16, 3)$, $(32, 256, 1)$, $(8192, 65536, 0)$, and $8192 = 2^{13}$.

**Exercise 6.3-6.** Each halving removes a binary digit at the cost of one multiplication, and each digit $1$ costs one more. The count $M(n)$ has $M(0) = 0$, $M(n) = M(n/2) + 1$ for even $n \ge 2$ and $M(n) = M(n - 1) + 1$ for odd $n$. Let $L(n) = \lfloor \log_2 n \rfloor + \nu(n)$, and prove $M(n) = L(n)$ by strong induction on $n \ge 1$. First $M(1) = 1 = L(1)$. For even $n$, $n/2$ has one binary digit fewer and the same $1$s, so $M(n) = L(n/2) + 1 = L(n)$. For odd $n \ge 3$, $n - 1$ has as many digits and one $1$ fewer, so $M(n) = L(n - 1) + 1 = L(n)$. For $n \le 100$ the greatest count is $12$, at $n = 95 = 1011111_2$ ($\lfloor \log_2 95 \rfloor = 6$ and $\nu(95) = 6$). No other $n \le 100$ gives $12$.

**Exercise 6.3-7.** Each comparison halves the array, so $C(n) \le C(\lfloor n/2 \rfloor) + 1$ with $C(0) = 0$. If $2^m \le n < 2^{m+1}$ with $m \ge 1$, then $\lfloor n/2 \rfloor < 2^m$, so $C(\lfloor n/2 \rfloor) \le m$ by the hypothesis (for $m = 0$ one key needs one comparison). So $C(n) \le m + 1 = \lfloor \log_2 n \rfloor + 1$.

**Exercise 6.3-8.** Induct on $\mathrm{len}(x) + \mathrm{len}(y)$. The claim is that if $x$ and $y$ are sorted, then $\mathrm{mg}(x, y)$ is sorted and has the same elements as $\mathrm{app}(x, y)$ (counted with multiplicity). If $x$ or $y$ is $\mathrm{nil}$, the result is the other list. Otherwise let $a \le b$. The result is $\mathrm{cons}(a, \mathrm{mg}(x', y))$ and $x'$ and $y$ are sorted with smaller total length, so $\mathrm{mg}(x', y)$ is sorted with the elements of $x'$ and $y$. The element $a$ is at most every element of $x'$ (since $x$ is sorted) and at most every element of $y$ (since $a \le b \le$ each of them). So $\mathrm{cons}(a, \cdot)$ is sorted, and its elements are those of $x$ and $y$. The case $a > b$ is symmetric.

**Exercise 6.3-9.** Induct strongly on $n$. For $n = 0$, $\mathrm{E}(m, 0) = m = \gcd(m, 0)$. For $n \ge 1$, $\mathrm{E}(m, n) = \mathrm{E}(n, m \bmod n)$ with $m \bmod n < n$, which by the hypothesis is $\gcd(n, m \bmod n) = \gcd(m, n)$ by the key lemma of Section 5.3. For the calls, let $K(n)$ be the greatest number of calls with second argument $n$. Then $K(0) = 1$ and $K(n) \le 1 + K(r)$ with $r \le n - 1$, so $K(n) \le n + 1$ by induction. For $(89, 55)$ the calls are on $(89, 55), (55, 34), (34, 21), (21, 13), (13, 8), (8, 5), (5, 3), (3, 2), (2, 1), (1, 0)$, $10$ calls, far below $56$.

**Exercise 6.3-10.** Count the moves before and after the largest disk moves. Let a solution have $N$ moves, and let the largest disk move $k \ge 1$ times. Before the first move of the largest disk the other $n - 1$ disks are on the third peg, which takes at least $2^{n-1} - 1$ moves. After the last move they are on the third peg again (the one that is not the source or the target of that move) and must be moved onto the largest disk at the target, which takes at least $2^{n-1} - 1$ moves. So $N \ge 2(2^{n-1} - 1) + k = 2^n - 2 + k$. If $N = 2^n - 1$ then $k = 1$, so the largest disk moves exactly once, and both bounds hold with equality: the moves before and after it are shortest solutions for $n - 1$ disks. By induction on $n$ (for $n = 1$ there is one move) these are unique, so the shortest solution is unique.
