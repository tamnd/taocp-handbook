---
title: Solutions to Chapter 3
sources: [GKP94]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 3: Solving recurrences

### Section 3.1: Linear recurrences with constant coefficients

**Exercise 3.1-1.** The numerator is $P = a_0 + (a_1 - 5a_0)z = 1$, and $Q = 1 - 5z + 6z^2 = (1-2z)(1-3z)$. Since $3(1 - 2z) - 2(1 - 3z) = 1$, $A = \frac{3}{1-3z} - \frac{2}{1-2z}$, and $a_n = 3^{n+1} - 2^{n+1}$. The terms are $1, 5, 19, 65, 211$: $a_4 = 243 - 32 = 211$ and $5 \cdot 65 - 6 \cdot 19 = 211$.

**Exercise 3.1-2.** The series $\frac{1}{1-z}\cdot\frac{1}{1-z^2}$ has the coefficient $\#\{k : 2k \le n\} = \lfloor n/2 \rfloor + 1$, the number of terms $z^{2k}$ whose product with a power of $z$ gives $z^n$. The terms are $1, 1, 2, 2, 3, 3, 4, 4, 5$. The denominator is $(1-z)(1-z^2) = 1 - z - z^2 + z^3$, so $a_n = a_{n-1} + a_{n-2} - a_{n-3}$ for $n \ge 3$; for example $a_4 = 2 + 2 - 1 = 3$ and $a_5 = 3 + 2 - 2 = 3$.

**Exercise 3.1-3.** Let $\alpha = 1 + \sqrt2$ and $\beta = 1 - \sqrt2$. Then $\alpha + \beta = 2$ and $\alpha\beta = -1$, so $1 - 2z - z^2 = (1 - \alpha z)(1 - \beta z)$. For $A = z/(1 - 2z - z^2)$ the formula of Theorem B gives $A_1 = (1/\alpha)/(1 - \beta/\alpha) = 1/(\alpha - \beta) = \frac{1}{2\sqrt2}$ and $A_2 = -\frac{1}{2\sqrt2}$. So $p_n = (\alpha^n - \beta^n)/(2\sqrt2)$. For $n = 6$: $\alpha^3 = 7 + 5\sqrt2$, and $\alpha^6 = (7 + 5\sqrt2)^2 = 99 + 70\sqrt2$. So $\alpha^6 - \beta^6 = 140\sqrt2$ and $p_6 = 70$.

**Exercise 3.1-4.** With $F(z) = z/(1 - z - z^2)$ and $Q = 1 - z - z^2$, $\sum_{n \ge 1} F_{n-1} z^n = zF = z^2/Q$ and $\sum_{n \ge 1} F_{n+1} z^n = F/z - 1 = 1/Q - 1$. The sum is $(z^2 + 1 - Q)/Q = (z + 2z^2)/Q$. The generating function of the Lucas numbers is $(2 - z)/Q$, and without the term $L_0 = 2$ it is $(2 - z - 2Q)/Q = (z + 2z^2)/Q$. So $L_n = F_{n-1} + F_{n+1}$ for $n \ge 1$. For example $L_5 = F_4 + F_6 = 3 + 8 = 11$.

**Exercise 3.1-5.** The denominator has a double root. The numerator is $P = 1 + (0 - 6)z = 1 - 6z$ and $Q = (1 - 3z)^2$. Since $2(1 - 3z) - 1 = 1 - 6z$, $A = \frac{2}{1-3z} - \frac{1}{(1-3z)^2}$. So $a_n = 2 \cdot 3^n - (n+1)3^n = (1 - n)3^n$. The recurrence agrees: $a_2 = 6 \cdot 0 - 9 \cdot 1 = -9 = (1-2) \cdot 9$ and $a_3 = 6 \cdot (-9) - 9 \cdot 0 = -54 = (1-3) \cdot 27$.

**Exercise 3.1-6.** A nonzero polynomial in $n$ cannot vanish at all large $n$. Suppose $Q E = P$ with $Q = \sum_{k=0}^{d} q_k z^k$, $q_0 \ne 0$, and $P$ a polynomial. For $n > \deg P$ and $n \ge d$ the coefficient of $z^n$ gives $\sum_{k=0}^{d} q_k/(n-k)! = 0$. Multiply by $n!$: $\sum_{k=0}^{d} q_k\, n(n-1)\cdots(n-k+1) = 0$. This polynomial in $n$ has infinitely many roots, so it is the zero polynomial. The term $k$ has degree $k$, so the top coefficient $q_d$ must be $0$, then $q_{d-1} = 0$, and so on down to $q_0 = 0$. This contradicts $q_0 \ne 0$.

**Exercise 3.1-7.** The recurrence $t_n = t_{n-1} + t_{n-2} + t_{n-3}$ with $t_0, t_1, t_2 = 1, 2, 4$ gives $7, 13, 24, 44$ for $n = 3, \dots, 6$. For $n = 4$ the strings of $4$ bits that contain $000$ are $0000$, $0001$ and $1000$, so $16 - 3 = 13$.

**Exercise 3.1-8.** Multiplying by $z^n$ and summing over $n \ge 1$ gives $A - 0 = 2zA + \frac{z}{(1-z)^2}$. So $A = \frac{z}{(1-z)^2(1-2z)} = \frac{2}{1-2z} - \frac{1}{1-z} - \frac{1}{(1-z)^2}$, because $2(1-z)^2 - (1-z)(1-2z) - (1-2z) = z$, and $a_n = 2^{n+1} - 1 - (n+1) = 2^{n+1} - n - 2$. For $n = 6$ the closed form gives $128 - 8 = 120$, and the recurrence gives $2 \cdot a_5 + 6 = 2 \cdot 57 + 6 = 120$ with $a_5 = 64 - 7 = 57$.

**Exercise 3.1-9.** The generating function of $F_{n+2}$ is $(F(z) - z)/z^2 = (1/Q - 1)/z = (1 + z)/Q$, since $1 - Q = z + z^2$. Then $\sum_n (F_{n+2} - 1)z^n = \frac{1 + z}{Q} - \frac{1}{1-z} = \frac{(1 + z)(1 - z) - Q}{(1-z)Q} = \frac{z}{(1-z)Q}$. By Theorem D the partial sums $\sum_{k \le n} F_k$ have the generating function $F/(1-z) = z/((1-z)Q)$. The two series agree, so $\sum_{k=0}^{n} F_k = F_{n+2} - 1$. For $n = 6$ this gives $0 + 1 + 1 + 2 + 3 + 5 + 8 = 20 = F_8 - 1$.

**Exercise 3.1-10.** The numbers $\alpha = 1 + \sqrt2$ and $\beta = 1 - \sqrt2$ are the roots of $x^2 = 2x + 1$. Multiply by $x^{n-2}$ and add the equations for $\alpha$ and $\beta$: $q_n = 2q_{n-1} + q_{n-2}$. With $q_0 = 2$ and $q_1 = 2$ all the terms are integers: $2, 2, 6, 14, 34, 82$. Since $|\beta| = \sqrt2 - 1 < \frac12$, $|\beta^n| < \frac12$ for $n \ge 1$, and since $\alpha^n = q_n - \beta^n$ with $q_n$ an integer, $q_n$ is the integer nearest to $\alpha^n$. For example $\alpha^5 = 41 + 29\sqrt2 = 82.012\ldots$ and $q_5 = 82$.

### Section 3.2: Recurrences with polynomial coefficients

**Exercise 3.2-1.** With $a_0 = 1$, the sum of $(n+2)a_{n+1}z^n$ is $A' + (A - 1)/z$ (since $n + 2 = (n+1) + 1$), and the sum of $(n+1)a_n z^n$ is $zA' + A$. So $A' + (A-1)/z = zA' + A$. Multiply by $z$: $z(1-z)A' + (1-z)A = 1$. For $A = 1 + \frac z2 + \frac{z^2}{3} + \frac{z^3}{4} + \frac{z^4}{5}$: $z(1-z)A' = \frac z2 + \frac{z^2}{6} + \frac{z^3}{12} + \frac{z^4}{20}$ and $(1-z)A = 1 - \frac z2 - \frac{z^2}{6} - \frac{z^3}{12} - \frac{z^4}{20}$. The sum is $1$ up to the order $z^4$.

**Exercise 3.2-2.** The sum of $(n+1)a_{n+1}z^n$ is $A'$ and the sum of $(n+2)a_n z^n$ is $zA' + 2A$. So $(1-z)A' = 2A$. The series $1/(1-z)^2$ has the derivative $2/(1-z)^3$, so $(1 - z)A' = 2/(1-z)^2 = 2A$, and $a_0 = 1$. By Theorem B this is the solution, and $a_n = n + 1$.

**Exercise 3.2-3.** The recurrence $s_n - s_{n-1} = n^2$ for $n \ge 1$ gives $(1 - z)A = \sum n^2 z^n$. Since $\theta\frac{1}{1-z} = \frac{z}{(1-z)^2}$ and $\theta \frac{z}{(1-z)^2} = \frac{z(1+z)}{(1-z)^3}$, this gives $A = \frac{z(1+z)}{(1-z)^4}$. The coefficient of $z^n$ is $\binom{n+2}{3} + \binom{n+1}{3}$. For $n = 5$: $35 + 20 = 55 = 1 + 4 + 9 + 16 + 25$.

**Exercise 3.2-4.** The sum of $2(n+1)u_{n+1}z^n$ is $2U'$ and the sum of $(2n+1)u_n z^n$ is $2zU' + U$. So $2(1-z)U' = U$, with $u_0 = 1$. The series $(1-z)^{-1/2}$ has constant term $1$ and derivative $\frac12(1-z)^{-3/2}$, so it satisfies this equation, and by Theorem B it is $U$. The recurrence gives $u_1 = \frac12$, $u_2 = \frac34 \cdot \frac12 = \frac38$ and $u_3 = \frac56 \cdot \frac38 = \frac{5}{16}$. Directly, $\binom63/64 = 20/64 = \frac{5}{16}$.

**Exercise 3.2-5.** The ratio $C_{n+1}/C_n = \frac{2(2n+1)}{n+2}$ gives $(n+2)C_{n+1} = 2(2n+1)C_n$. With $a_0 = 1$ the sum of $(n+2)C_{n+1}z^n$ is $A' + (A - 1)/z$ and the sum of $2(2n+1)C_nz^n$ is $4zA' + 2A$. So $A' + (A-1)/z = 4zA' + 2A$. Multiply by $z$: $z(1 - 4z)A' = (2z - 1)A + 1$. For $A = 1 + z + 2z^2 + 5z^3 + 14z^4 + 42z^5 + 132 z^6 + 429 z^7$ the constant terms are $0$ and $-C_0 + 1 = 0$. For $n \ge 1$ the coefficient of $z^n$ is $nC_n - 4(n-1)C_{n-1}$ on the left and $2C_{n-1} - C_n$ on the right, and the two are equal exactly when $(n+1)C_n = 2(2n-1)C_{n-1}$. The numbers satisfy this for $n = 1, \dots, 7$, for example $8 \cdot 429 = 26 \cdot 132$, so the coefficients agree up to $z^7$.

**Exercise 3.2-6.** By the equation $(1-4z)S' = 2S$ for the central binomial coefficients, $T = S^2$ satisfies $T' = 2SS' = \frac{4S^2}{1 - 4z} = \frac{4T}{1-4z}$. So $(1-4z)T' = 4T$ and $T(0) = 1$. The series $U = 1/(1-4z)$ has $U' = 4/(1-4z)^2$, so $(1-4z)U' = 4U$ and $U(0) = 1$. By Theorem B, $T = U$. The coefficient of $z^n$ in $S^2$ is $\sum_k \binom{2k}{k}\binom{2n-2k}{n-k}$, and in $U$ it is $4^n$.

**Exercise 3.2-7.** The coefficient of $z^n$ in $z^2A'$ is $(n-1)D_{n-1}$ (zero for $n = 0, 1$). The coefficient in $(1-z)A - 1/(1+z)$ is $D_n - D_{n-1} - (-1)^n$. The equation of the coefficients is $D_n = nD_{n-1} + (-1)^n$ for $n \ge 2$, and $0 = 0$ for $n = 0$ and $n = 1$ (since $D_0 - 1 = 0$ and $D_1 - D_0 + 1 = 0$). So the equation holds exactly when the recurrence holds. For $n = 4$: $3 \cdot D_3 = 6$ and $D_4 - D_3 - 1 = 9 - 2 - 1 = 6$. The values $D_n = 1, 0, 1, 2, 9, 44, 265$ satisfy the recurrence up to $n = 6$: $6 \cdot 44 + 1 = 265$.

**Exercise 3.2-8.** The ratio $b_{n+1}/b_n = \bigl(\frac{2(2n+1)}{n+1}\bigr)^2$ gives $(n+1)^2 b_{n+1} = 4(2n+1)^2 b_n$. The sum of the left side is $(zB')' = B' + zB''$. The right side is $4(2\theta + 1)^2 B = 4(4\theta^2 + 4\theta + 1)B$, and $\theta B = zB'$, $\theta^2 B = zB' + z^2B''$. So the sum is $16z^2B'' + 32zB' + 4B$. The equation is $B' + zB'' = 16z^2 B'' + 32zB' + 4B$, that is $z(1 - 16z)B'' + (1 - 32z)B' - 4B = 0$. With $B = 1 + 4z + 36z^2 + 400z^3 + 4900z^4 + \cdots$, $B' = 4 + 72z + 1200z^2 + 19600z^3 + \cdots$ and $B'' = 72 + 2400z + 58800z^2 + \cdots$, the coefficient at $z^1$ is $72 + (72 - 128) - 16 = 0$, at $z^2$ it is $2400 - 16 \cdot 72 + (1200 - 32 \cdot 72) - 4 \cdot 36 = 2400 - 1152 - 1104 - 144 = 0$, and at $z^3$ it is $58800 - 16 \cdot 2400 + (19600 - 32 \cdot 1200) - 4 \cdot 400 = 58800 - 38400 - 18800 - 1600 = 0$.

**Exercise 3.2-9.** Uniqueness in Theorem B does the work. The series $E(az)$ has the derivative $aE(az)$, since the coefficient of $z^{n-1}$ is $n a^n/n! = a \cdot a^{n-1}/(n-1)!$. It has the constant term $1$. By Theorem B with $p = 1$, $q = a$, it is the only series with $A' = aA$ and $a_0 = 1$. Let $P = E(az)E(bz)$. Then $P' = aE(az)E(bz) + bE(az)E(bz) = (a + b)P$ and $P(0) = 1$, so $P = E((a+b)z)$ by the same uniqueness.

### Section 3.3: Recurrences of convolution type

**Exercise 3.3-1.** $C_6 = C_0C_5 + C_1C_4 + C_2C_3 + C_3C_2 + C_4C_1 + C_5C_0 = 42 + 14 + 10 + 10 + 14 + 42 = 132$. Also $\binom{12}{6}/7 = 924/7 = 132$.

**Exercise 3.3-2.** Label the vertices of the pentagon $0, \dots, 4$. The edge $\{0, 4\}$ lies in one triangle with the third vertex $j \in \{1, 2, 3\}$. For $j = 1$ the rest is the quadrilateral $1, 2, 3, 4$ with two triangulations. For $j = 2$ the rest is the two triangles $\{0,1,2\}$ and $\{2,3,4\}$ with one. For $j = 3$ the rest is the quadrilateral $0,1,2,3$ with two. The total is $5$. The Dyck paths of length $6$ are $+{+}{+}{-}{-}{-}$, $+{+}{-}{+}{-}{-}$, $+{+}{-}{-}{+}{-}$, $+{-}{+}{+}{-}{-}$ and $+{-}{+}{-}{+}{-}$. Pair the triangulations with third vertex $j$ with the paths of the form $+\,P_1\,-\,P_2$ where $P_1$ has semilength $j - 1$: for $j = 1$ the paths $+{-}{+}{+}{-}{-}$ and $+{-}{+}{-}{+}{-}$, for $j = 2$ the path $+{+}{-}{-}{+}{-}$, and for $j = 3$ the paths $+{+}{-}{+}{-}{-}$ and $+{+}{+}{-}{-}{-}$.

**Exercise 3.3-3.** A Motzkin path of $n \ge 1$ steps starts with a level step, followed by a path of $n - 1$ steps, or it starts with $+1$ and has a first return to $0$ with the step $-1$, which gives $+\,P_1\,-\,P_2$ with $|P_1| + |P_2| = n - 2$. So $M_n = M_{n-1} + \sum_{k=0}^{n-2} M_kM_{n-2-k}$ and $M = 1 + zM + z^2M^2$. With $M_0, \dots, M_4 = 1, 1, 2, 4, 9$: $M_5 = 9 + (4 + 2 + 2 + 4) = 21$, $M_6 = 21 + (9 + 4 + 4 + 4 + 9) = 51$, $M_7 = 51 + (21 + 9 + 8 + 8 + 9 + 21) = 127$. For $n = 4$ the paths are $LLLL$, the six paths with one $U$ and one $D$ in the order $U$ before $D$ ($ULLD$, $ULDL$, $UDLL$, $LULD$, $LUDL$, $LLUD$) and the two paths $UDUD$ and $UUDD$, where $L$ is a level step. The total is $1 + 6 + 2 = 9$.

**Exercise 3.3-4.** Let the Schröder paths of length $2n$ use the steps $(1,1)$, $(1,-1)$ and $(2, 0)$ and stay at height $\ge 0$. By the first-step decomposition, either the first step is $(2, 0)$ followed by a path of length $2n - 2$, or the first step is $(1,1)$ with the first return to $0$ by the step $(1, -1)$, which gives $P_1$ and $P_2$ with the lengths adding to $2n - 2$. So $S_n = S_{n-1} + \sum_{k=0}^{n-1} S_kS_{n-1-k}$ and $S = 1 + zS + zS^2$. By Theorem C with $p = q = 1$ and $m = 1$, $S = 2/(1 - z + R)$ with $R^2 = 1 - 6z + z^2$. The recurrence gives $S_1 = 2$, $S_2 = 2 + 4 = 6$, $S_3 = 6 + 16 = 22$, $S_4 = 22 + 68 = 90$, and $S_5 = 90 + (90 + 44 + 36 + 44 + 90) = 394$.

**Exercise 3.3-5.** A Dyck path is a sequence of blocks, so counting by blocks gives powers of $zC$. From $C = 1 + zC^2$ this gives $C - zC^2 = 1$, so $C(1 - zC) = 1$ and $C = 1/(1 - zC)$. A block is $+\,P\,-$ with a Dyck path $P$. The generating function of one block is $zC$, so the paths with $k$ blocks have the generating function $(zC)^k = z^kC^k$. For the semilength $4$ the sum needs $[z^{4-k}]C^k$. For $k = 1$ it is $C_3 = 5$, for $k = 2$ it is $[z^2]C^2 = C_3 = 5$, for $k = 3$ it is $[z^1]C^3 = 3$, and for $k = 4$ it is $1$. The sum is $5 + 5 + 3 + 1 = 14 = C_4$.

**Exercise 3.3-6.** $\binom{2n}{n+1} = \binom{2n}{n}\cdot\frac{n}{n+1}$, because $\binom{2n}{n+1} = \frac{(2n)!}{(n+1)!(n-1)!} = \frac{n}{n+1}\cdot\frac{(2n)!}{n!\,n!}$. So $\binom{2n}{n} - \binom{2n}{n+1} = \binom{2n}{n}\frac{1}{n+1} = C_n$. For $n = 5$: $252 - 210 = 42$.

**Exercise 3.3-7.** Once the ratio $C_{n+1}/C_n$ is at least $2$, each step at least doubles $C_n$. The ratio is $\frac{2(2n+1)}{n+2}$, which is at least $2$ if and only if $4n + 2 \ge 2n + 4$, that is $n \ge 1$. Hence if $C_n \ge 2^{n-c}$ for some $n \ge 1$, then $C_{n+1} \ge 2C_n \ge 2^{n+1-c}$. With $c = 1$ the induction starts at $C_1 = 1 = 2^0$. With $c = 0$ it must start at $C_5 = 42 \ge 32$, since $C_1, \dots, C_4 = 1, 2, 5, 14$ lie below $2, 4, 8, 16$. For $n = 6$: $C_6 = 132 \ge 64 \ge 32$.

**Exercise 3.3-8.** The equation $C = 1 + zC^2$ gives $C^2 = (C - 1)/z$, whose coefficient of $z^n$ is $C_{n+1}$. For $C^3 = C \cdot C^2$ the coefficient of $z^n$ is $\sum_k C_k C_{n-k+1}$. For $n = 0, \dots, 4$ the sums are $1$, $2 + 1 = 3$, $5 + 2 + 2 = 9$, $14 + 5 + 4 + 5 = 28$ and $42 + 14 + 10 + 10 + 14 = 90$. The formula $\frac{3}{2n+3}\binom{2n+3}{n}$ gives $1$, $\frac35 \cdot 5 = 3$, $\frac37 \cdot 21 = 9$, $\frac39 \cdot 84 = 28$ and $\frac{3}{11}\cdot 330 = 90$.

**Exercise 3.3-9.** A binary tree with $n$ leaves where every inner node has two children has $n - 1$ inner nodes. By Theorem B the number is $C_{n-1}$. For $n = 5$ it is $C_4 = 14$. Equivalently, the series $A$ with $A = z + A^2$ equals $zC$, since $(zC)^2 + z = z(zC^2 + 1) = zC$, and the coefficient of $z^5$ in $zC$ is $C_4 = 14$.

**Exercise 3.3-10.** Removing the level steps of a Motzkin path leaves a Dyck path. A Motzkin path of $n$ steps has some number $2k$ of steps that are not level steps. Choose their positions in $\binom{n}{2k}$ ways. The level steps do not change the height, so the other $2k$ steps form a Dyck path of semilength $k$, in $C_k$ ways, and the choice is reversible. So $M_n = \sum_k \binom{n}{2k}C_k$. For $n = 4$: $1 + 6 \cdot 1 + 1 \cdot 2 = 9$. For $n = 5$: $1 + 10 \cdot 1 + 5 \cdot 2 = 21$.
