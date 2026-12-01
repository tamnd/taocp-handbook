---
title: Solutions to Chapter 4
sources: [Vel19, LLM18]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Solutions to Chapter 4: Mathematical induction

### Section 4.1: The principle of induction

**Exercise 4.1-1.** Base: $1 = 1 \cdot 2/2$. Step: $k(k + 1)/2 + (k + 1) = (k + 1)(k + 2)/2$. For $n = 100$ the sum is $100 \cdot 101/2 = 5050$.

**Exercise 4.1-2.** Base: $2 = 1 \cdot 2$. Step: $k(k + 1) + 2(k + 1) = (k + 1)(k + 2)$.

**Exercise 4.1-3.** Base: $4^0 - 1 = 0$. Step: if $4^k - 1 = 3m$, then $4^{k+1} - 1 = 4(3m + 1) - 1 = 3(4m + 1)$. For $6^n$: $6^0 - 1 = 0$, and if $6^k - 1 = 5m$ then $6^{k+1} - 1 = 6(5m + 1) - 1 = 5(6m + 1)$.

**Exercise 4.1-4.** Base: $1 = 2^1 - 1$. Step: $2^{k+1} - 1 + 2^{k+1} = 2^{k+2} - 1$. A complete binary tree with levels $0$ to $9$ has $1 + 2 + \cdots + 2^9 = 2^{10} - 1 = 1023$ nodes.

**Exercise 4.1-5.** Base: $2^0 = 1 \ge 1$. Step: $2^{k+1} = 2 \cdot 2^k \ge 2k + 2 \ge k + 2$. For the factorial, base $1! = 1 \ge 2^0$. Step: $(k + 1)! = (k + 1) k! \ge 2 \cdot 2^{k-1} = 2^k$, since $k + 1 \ge 2$.

**Exercise 4.1-6.** Base: $1 \cdot 2 = 2 = 0 \cdot 4 + 2$. Step: $(k - 1)2^{k+1} + 2 + (k + 1)2^{k+1} = 2k \cdot 2^{k+1} + 2 = k 2^{k+2} + 2$, which is the formula for $k + 1$.

**Exercise 4.1-7.** Base: $2 = 1 \cdot 2 \cdot 3/3$. Step: $k(k + 1)(k + 2)/3 + (k + 1)(k + 2) = (k + 1)(k + 2)(k + 3)/3$.

**Exercise 4.1-8.** Base: $8^0 - 1 = 0$. Step: $8^{k+1} - 1 = 8(8^k - 1) + 7$, a sum of two multiples of $7$. For $n^3 - n$: $n = 0$ gives $0$. Step: $(k + 1)^3 - (k + 1) = (k^3 - k) + 3k(k + 1)$. The product $k(k + 1)$ is even, so $3k(k + 1)$ is a multiple of $6$, and $k^3 - k$ is a multiple of $6$ by the hypothesis.

**Exercise 4.1-9.** The proof is in the text: $(1 + x)^{k+1} \ge (1 + x)(1 + kx) = 1 + (k + 1)x + kx^2 \ge 1 + (k + 1)x$, where the first step multiplies the hypothesis by $1 + x \ge 0$. For $x = -4$ and $n = 3$: $(1 + x)^3 = -27 < -11 = 1 + 3x$. The step fails because $1 + x = -3 < 0$ reverses the inequality when it is multiplied.

**Exercise 4.1-10.** The step claims that $3 \cdot 2^k + 30 \le 2^{k+1} + 10$. This is $2^k + 20 \le 0$, which is false for every $k$. So the step is wrong. The claim holds for $n = 0, 1, 2$ ($1 < 11$, $3 < 12$, $9 < 14$) and fails at $n = 3$, where $27 > 18$.

### Section 4.2: Stronger claims and recurrences

**Exercise 4.2-1.** $F_{13} = 233$ and $F_{14} = 377$. Also $F_{15} = 610$, and $F_{15} F_{13} - F_{14}^2 = 142130 - 142129 = 1 = (-1)^{14}$.

**Exercise 4.2-2.** Base: $1/2 = 1 - 1/2$. Step: $1 - 1/(k + 1) + 1/((k + 1)(k + 2)) = 1 - 1/(k + 2)$. For $n = 99$ the sum is $1 - 1/100 = 99/100$.

**Exercise 4.2-3.** Base: $1 = 1 \cdot 2 \cdot 3/6$. Step: $k(k + 1)(2k + 1)/6 + (k + 1)^2 = (k + 1)(2k^2 + k + 6k + 6)/6 = (k + 1)(2k^2 + 7k + 6)/6 = (k + 1)(k + 2)(2k + 3)/6$, which is the formula for $k + 1$.

**Exercise 4.2-4.** Base: $F_1 = 1 = F_2$. Step: $F_{2k} + F_{2k+1} = F_{2k+2}$, and $F_{2k+1}$ is the new term $F_{2(k+1)-1}$.

**Exercise 4.2-5.** Base cases: $F_1 = 1 \le 1$ and $F_2 = 1 \le 5/3$. Step: assume the bound for $k$ and $k + 1$. Then $F_{k+2} \le (5/3)^k + (5/3)^{k-1} = (5/3)^{k-1} \cdot 8/3$, and $8/3 = 24/9 \le 25/9 = (5/3)^2$. So $F_{k+2} \le (5/3)^{k+1}$.

**Exercise 4.2-6.** The values are $2, 3, 5, 9, 17$, which suggest $a_n = 2^n + 1$. Base: $a_0 = 2$ and $a_1 = 3$. Step: $3(2^{k+1} + 1) - 2(2^k + 1) = 6 \cdot 2^k - 2 \cdot 2^k + 3 - 2 = 2^{k+2} + 1$.

**Exercise 4.2-7.** The proof of the identity is in the text. If $d$ divides $F_{n+1}$ and $F_n$, then $d$ divides $F_{n+1}F_{n-1} - F_n^2 = (-1)^n$, so $d = 1$ (for $d > 0$).

**Exercise 4.2-8.** Fix $m \ge 1$ and induct on $n$ with two base cases. For $n = 0$: $F_m = F_m F_1 + F_{m-1} F_0$. For $n = 1$: $F_{m+1} = F_m F_2 + F_{m-1} F_1 = F_m + F_{m-1}$. Step: assume the identity for $n$ and for $n + 1$. Add the two equations $F_{m+n+1} = F_m F_{n+2} + F_{m-1} F_{n+1}$ and $F_{m+n} = F_m F_{n+1} + F_{m-1} F_n$ to get $F_{m+n+2} = F_m (F_{n+2} + F_{n+1}) + F_{m-1}(F_{n+1} + F_n) = F_m F_{n+3} + F_{m-1} F_{n+2}$, the identity for $n + 2$.

**Exercise 4.2-9.** The claim and proof are in the text. The claim "the sum is less than $2$" does not go by induction: from the hypothesis that the sum up to $k$ is less than $2$ one gets only that the sum up to $k + 1$ is less than $2 + 1/(k + 1)^2$, and the step does not give a bound by $2$. The stronger claim gives the room $1/k$ that the new term needs.

**Exercise 4.2-10.** The proof for $F_{3n}$ is in the text. For the identity: $F_{n+4} = F_{n+3} + F_{n+2} = 2F_{n+2} + F_{n+1} = 2(F_{n+1} + F_n) + F_{n+1} = 3F_{n+1} + 2F_n$. With $n = 4m$: $F_{4m+4} = 3F_{4m+1} + 2F_{4m}$. By induction on $m$, $3 \mid F_{4m}$: the base is $F_0 = 0$, and if $3 \mid F_{4m}$ then both terms are multiples of $3$.

### Section 4.3: Induction on other quantities

**Exercise 4.3-1.** The proof is in the text. The subsets of $\{1, \dots, 8\}$ with an even number of elements correspond one-to-one with those with an odd number, by adding or removing the element $1$. So half of the $2^8 = 256$ subsets are even: $128$.

**Exercise 4.3-2.** The pairs: the count follows from the handshake example with $n$ people. For a convex polygon with $n$ sides, each pair of vertices is a side or a diagonal, and there are $n$ sides, so the diagonals number $n(n - 1)/2 - n = n(n - 3)/2$. For $n = 6$ this is $9$.

**Exercise 4.3-3.** After the passes $1$ to $5$ the pairs $(s, t)$ are $(1, 3)$, $(4, 5)$, $(9, 7)$, $(16, 9)$, $(25, 11)$.

**Exercise 4.3-4.** Base: $x = 1 = 2^0$. Step: $x = 2^k$ becomes $2 \cdot 2^k = 2^{k+1}$. The body $x \gets x + x$ gives $x + x = 2x$, so it is the same statement.

**Exercise 4.3-5.** The proof is in the text. For $20$ lines the greatest number of regions is $(400 + 20 + 2)/2 = 211$.

**Exercise 4.3-6.** Base: for $n = 1$ the integers are $1, \dots, 9$, and $9 \cdot 10^0 = 9$. Step: each integer of $k + 1$ digits is an integer of $k$ digits followed by a digit $0$ to $9$, and the correspondence is one-to-one. So the count is $10 \cdot 9 \cdot 10^{k-1} = 9 \cdot 10^k$.

**Exercise 4.3-7.** The proof is in the text. The number $123456789$ has the digit sum $45$, a multiple of $9$. The number $1048576$ has the digit sum $1 + 0 + 4 + 8 + 5 + 7 + 6 = 31$, and $31 = 3 \cdot 9 + 4$, so the remainder is $4$. This agrees with $2^6 = 64 \equiv 1$ and $2^{20} = 2^{18} \cdot 4 \equiv 4$.

**Exercise 4.3-8.** Base: with one player there are $0$ matches. Step: let there be $k + 1 \ge 2$ players. Play one match. The loser leaves, and $k$ players remain. By the hypothesis the rest of the tournament has $k - 1$ matches, so the total is $1 + (k - 1) = k = (k + 1) - 1$.

**Exercise 4.3-9.** A board of side $3$ has $9 - 1 = 8$ cells and a board of side $6$ has $36 - 1 = 35$ cells after the removal, and neither number is a multiple of $3$. Pieces of three cells cannot cover them. For the side $4$, number the rows and columns $1$ to $4$ and remove the cell $(1, 1)$. The center piece covers $(2, 3)$, $(3, 2)$ and $(3, 3)$. The four quadrants are each a $2 \times 2$ square minus one cell, and each is one piece: $\{(1, 2), (2, 1), (2, 2)\}$, $\{(1, 3), (1, 4), (2, 4)\}$, $\{(3, 1), (4, 1), (4, 2)\}$ and $\{(3, 4), (4, 3), (4, 4)\}$. The count is $5 = (16 - 1)/3$.

**Exercise 4.3-10.** The step fails for $k = 1$, going from one person to two. The two groups of $k = 1$ person that are obtained by removing one person each share no person, so the argument that the groups share a person does not hold. The step is valid for $k \ge 2$, and the base $n = 1$ does not lead to $n = 2$.
