---
title: Identities of the Fibonacci numbers
sources: [GKP94, Knu97]
reads_with: [GKP94:6.6]
requires: [P1, P2.2, P2.5, P2.6]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Identities of the Fibonacci numbers

### Statement

Most identities of the Fibonacci numbers have two proofs: an induction that uses the recurrence directly, and a calculation with powers of one matrix that carries the recurrence inside it. The section ends with an algorithm that turns the doubling formulas into a fast computation of $F_n$.

**Definition P2.10.1 (the Fibonacci numbers, TAOCP eqs. 1.2.8(1) and 1.2.8(2)).** The Fibonacci numbers are given by $F_0 = 0$, $F_1 = 1$ and $F_{n+2} = F_{n+1} + F_n$ for $n \ge 0$.

**Example P2.10.2.** The first values are
$$\begin{array}{c|ccccccccccc} n & 0 & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 \\ \hline F_n & 0 & 1 & 1 & 2 & 3 & 5 & 8 & 13 & 21 & 34 & 55 \end{array}$$
and $F_{11}, \dots, F_{20}$ are $89$, $144$, $233$, $377$, $610$, $987$, $1597$, $2584$, $4181$, $6765$. Also $F_{30} = 832040$.

**Example P2.10.3.** The numbers count the compositions of $n$ into $1$s and $2$s. For $n = 4$ the compositions are $1+1+1+1$, $1+1+2$, $1+2+1$, $2+1+1$ and $2+2$, so there are $5 = F_5$. The last part of a composition of $n$ is $1$ or $2$, so the count $c_n$ satisfies $c_n = c_{n-1} + c_{n-2}$, with $c_0 = 1$ and $c_1 = 1$. Hence $c_n = F_{n+1}$.

For sums, induction is all that is needed.

**Theorem P2.10.4 (sums of the first terms).** For every $n \ge 0$,
$$\sum_{k=0}^{n}F_k = F_{n+2} - 1, \qquad \sum_{k=1}^{n}F_k^2 = F_nF_{n+1}.$$

Lean: not stated.

*Proof.* Both are proved by induction on $n$: add one term and recognise the result by the recurrence. For the first sum, $n = 0$ gives $0 = F_2 - 1$. If the claim holds for $n$, then $\sum_{k=0}^{n+1}F_k = F_{n+2} - 1 + F_{n+1} = F_{n+3} - 1$. For the second, $n = 0$ gives $0 = F_0F_1$. If the claim holds for $n$, then $\sum_{k=1}^{n+1}F_k^2 = F_nF_{n+1} + F_{n+1}^2 = F_{n+1}(F_n + F_{n+1}) = F_{n+1}F_{n+2}$. $\square$

**Example P2.10.5.** For $n = 6$: $0 + 1 + 1 + 2 + 3 + 5 + 8 = 20 = F_8 - 1$, and $1 + 1 + 4 + 9 + 25 + 64 = 104 = 8 \cdot 13 = F_6F_7$. The second identity has a picture: a rectangle of sides $F_n$ and $F_{n+1}$ is the union of squares of the sides $F_1, \dots, F_n$.

The matrix form captures the recurrence once, and later identities follow from the rules for products and determinants.

**Theorem P2.10.6 (the matrix form, TAOCP eq. 1.2.8(5)).** Let $Q$ be the matrix with the rows $(1, 1)$ and $(1, 0)$. For every $n \ge 1$,
$$Q^n = \begin{pmatrix}F_{n+1} & F_n \\ F_n & F_{n-1}\end{pmatrix}.$$

Lean: not stated.

*Proof.* Multiplying by $Q$ is one step of the recurrence. For $n = 1$ the right side is $\begin{pmatrix}1 & 1\\1 & 0\end{pmatrix} = Q$. Suppose the formula holds for $n$. Then
$$Q^{n+1} = Q^n\,Q = \begin{pmatrix}F_{n+1} & F_n \\ F_n & F_{n-1}\end{pmatrix}\begin{pmatrix}1 & 1 \\ 1 & 0\end{pmatrix} = \begin{pmatrix}F_{n+1} + F_n & F_{n+1} \\ F_n + F_{n-1} & F_n\end{pmatrix} = \begin{pmatrix}F_{n+2} & F_{n+1} \\ F_{n+1} & F_n\end{pmatrix}. \ \square$$

**Example P2.10.7.** $Q^5 = \begin{pmatrix}8 & 5 \\ 5 & 3\end{pmatrix}$. The product $Q^3Q^2$ is $\begin{pmatrix}3 & 2\\2 & 1\end{pmatrix}\begin{pmatrix}2 & 1\\1 & 1\end{pmatrix} = \begin{pmatrix}8 & 5\\5 & 3\end{pmatrix}$, a first case of the addition law below.

The determinant gives a first consequence.

**Theorem P2.10.8 (Cassini's identity, TAOCP eq. 1.2.8(4)).** For every $n \ge 1$,
$$F_{n+1}F_{n-1} - F_n^2 = (-1)^n.$$

Lean: Mathlib `Int.fib_succ_mul_fib_pred_sub_fib_sq` for the integer-indexed Fibonacci numbers (proved in Mathlib).

*Proof.* Take the determinant of $Q^n$. The determinant of $Q$ is $-1$, and the determinant of a product is the product of the determinants. So $\det Q^n = (-1)^n$, and $\det Q^n = F_{n+1}F_{n-1} - F_n^2$ by the last theorem. $\square$

**Example P2.10.9.** For $n = 6$: $F_7F_5 - F_6^2 = 13 \cdot 5 - 64 = 1 = (-1)^6$. For $n = 7$: $21 \cdot 8 - 169 = -1$. The identity explains a puzzle of area: cut a $13 \times 13$ square into two right triangles and two trapezoids along the lengths $5$ and $8$, and put the pieces together as an $8 \times 21$ rectangle. The areas are $169$ and $168$, which differ by $1 = |F_7^2 - F_8F_6|$. The pieces do not fit exactly: they overlap in a thin region of area $1$ along the diagonal of the rectangle.

A product of two powers of $Q$ gives a law for the index of a sum.

**Theorem P2.10.10 (the addition law, TAOCP eq. 1.2.8(6)).** For all integers $m \ge 1$ and $n \ge 0$,
$$F_{m+n} = F_mF_{n+1} + F_{m-1}F_n.$$

Lean: Mathlib `Nat.fib_add`, in the equivalent form `fib (m + n + 1) = fib m * fib n + fib (m + 1) * fib (n + 1)` (proved in Mathlib).

*Proof.* For $n \ge 1$ compare the entries in the first row and the second column. The first row of $Q^m$ is $(F_{m+1}, F_m)$ and the second column of $Q^n$ is $(F_n, F_{n-1})^T$, so $F_{m+n} = F_{m+1}F_n + F_mF_{n-1}$. Exchange the roles of $m$ and $n$ to get $F_{m+n} = F_{n+1}F_m + F_nF_{m-1}$. This is the claim. For $n = 0$ the claim reads $F_m = F_mF_1 + F_{m-1}F_0 = F_m$. $\square$

**Example P2.10.11.** For $m = 5$ and $n = 4$: $F_9 = F_5F_5 + F_4F_4 = 25 + 9 = 34$. For $m = 7$ and $n = 6$: $F_{13} = F_7F_7 + F_6F_6 = 169 + 64 = 233$.

**Corollary P2.10.12 (doubling formulas).** For every $n \ge 1$,
$$F_{2n} = F_n(2F_{n+1} - F_n), \qquad F_{2n+1} = F_n^2 + F_{n+1}^2.$$

Lean: Mathlib `Nat.fib_two_mul` and `Nat.fib_two_mul_add_one` (proved in Mathlib).

*Proof.* Put $m = n$ in the addition law: $F_{2n} = F_nF_{n+1} + F_{n-1}F_n$, and $F_{n-1} = F_{n+1} - F_n$ gives the first formula. Put $m = n + 1$: $F_{2n+1} = F_{n+1}F_{n+1} + F_nF_n$. $\square$

**Example P2.10.13.** For $n = 6$: $F_{12} = 8 \cdot (26 - 8) = 144$ and $F_{13} = 64 + 169 = 233$. Two neighbouring values determine both $F_{12}$ and $F_{13}$.

Sums along the shallow diagonals of Pascal's triangle follow the same recurrence.

**Theorem P2.10.14 (the shallow diagonals of Pascal's triangle).** For every $n \ge 0$,
$$F_{n+1} = \sum_{k \ge 0}\binom{n-k}{k}.$$

Lean: Mathlib `Nat.fib_succ_eq_sum_choose` (proved in Mathlib).

*Proof.* The right side obeys the Fibonacci recurrence and starts like $F_{n+1}$. Let $s_n$ be the right side. Then $s_0 = 1$ and $s_1 = 1$. For $n \ge 2$, Pascal's rule gives $\binom{n-k}{k} = \binom{n-1-k}{k} + \binom{n-1-k}{k-1}$. The first terms add to $s_{n-1}$. In the second terms put $j = k - 1$: $\binom{n-2-j}{j}$, which add to $s_{n-2}$. So $s_n = s_{n-1} + s_{n-2}$, and the sequences $s_n$ and $F_{n+1}$ have the same start and the same rule. $\square$

**Example P2.10.15.** For $n = 6$: $\binom60 + \binom51 + \binom42 + \binom33 = 1 + 5 + 6 + 1 = 13 = F_7$. For $n = 9$: $1 + 8 + 21 + 20 + 5 = 55 = F_{10}$.

The recurrence needs $n - 1$ additions for $F_n$; the doubling formulas double the index in one step.

**Method (fast doubling).** Given an integer $n \ge 0$, it computes the pair $(F_n, F_{n+1})$ with $O(\log n)$ multiplications.

The idea is to read the bits of $n$ from the left and to keep the pair $(a, b) = (F_k, F_{k+1})$, where $k$ is the number that the bits read so far form. Reading one more bit turns $k$ into $2k$ or $2k+1$, and the doubling formulas give the new pair.

```
fast_doubling(n):
    a <- 0; b <- 1                      # (F_0, F_1), k = 0
    for each bit t of n, from the leading bit to the last:
        c <- a * (2*b - a)              # F_{2k}
        d <- a*a + b*b                  # F_{2k+1}
        if t = 0: (a, b) <- (c, d)      # k <- 2k
        else:     (a, b) <- (d, c + d)  # k <- 2k + 1
    return (a, b)
```

The run for $n = 13 = 1101_2$ shows the pair after each bit, with $k$ the number read so far.
$$\begin{array}{c|c|c|c|c} \text{bit} & c & d & (a, b) \text{ after the bit} & k \\ \hline \text{start} & & & (0, 1) & 0 \\ 1 & 0 & 1 & (1, 1) & 1 \\ 1 & 1 & 2 & (2, 3) & 3 \\ 0 & 2\cdot(6 - 2) = 8 & 4 + 9 = 13 & (8, 13) & 6 \\ 1 & 8\cdot(26 - 8) = 144 & 64 + 169 = 233 & (233, 377) & 13 \end{array}$$
The result is $F_{13} = 233$ and $F_{14} = 377$.

Correctness rests on an invariant: before each bit, $(a, b) = (F_k, F_{k+1})$ with $k$ the number formed by the bits already read. At the start $k = 0$ and $(a, b) = (F_0, F_1)$. The values $c$ and $d$ are $F_{2k}$ and $F_{2k+1}$ by the corollary, and the formula for $c$ also holds for $k = 0$, where it gives $0$. For the bit $0$ the new number is $2k$ and the new pair is $(F_{2k}, F_{2k+1}) = (c, d)$. For the bit $1$ the new number is $2k+1$ and the new pair is $(F_{2k+1}, F_{2k+2}) = (d, c + d)$. After the last bit, $k = n$. The loop runs $\lfloor\log_2n\rfloor + 1$ times, so it stops.

Each pass has $3$ multiplications, so the cost is $3(\lfloor\log_2n\rfloor + 1)$ multiplications. For $n = 13$ this is $12$. The numbers have about $0.69n$ bits, so for large $n$ the cost of a multiplication dominates the cost.

### Proof

Sums and shallow diagonals follow from the recurrence by induction; Cassini's identity, the addition law and the doubling formulas follow from the rules for powers of $Q$, where $Q^2 = Q + I$.

### Examples

**Example P2.10.16.** Cassini's identity gives a fast check of a table. In the table of the first values, $F_{10}F_8 - F_9^2 = 55 \cdot 21 - 34^2 = 1155 - 1156 = -1 = (-1)^9$.

**Example P2.10.17.** The matrix $Q^n$ has Fibonacci numbers as entries, and squaring it doubles the index. For $n = 8$: $Q^8 = \begin{pmatrix}34 & 21 \\ 21 & 13\end{pmatrix}$, and its square is $Q^{16} = \begin{pmatrix}34^2 + 21^2 & 34 \cdot 21 + 21 \cdot 13 \\ \cdot & 21^2 + 13^2\end{pmatrix} = \begin{pmatrix}1597 & 987 \\ 987 & 610\end{pmatrix}$, so $F_{17} = 1597$, $F_{16} = 987$ and $F_{15} = 610$.

### Exercises

Exercises 1 and 9 are for the hand: the recurrence, the addition law and a run of fast doubling. Exercises 2, 4 and 10 are inductions in the style of Theorem P2.10.4, and exercises 5 and 7 use the addition law or powers of $Q$. Exercise 6 combines the matrix with the binomial theorem. Exercise 3 extends the sequence to negative indices, and exercise 8 counts compositions to prove the shallow diagonals a second way.

1. [10] Compute $F_{21}, \dots, F_{25}$ with the recurrence and check $F_{25}$ with the addition law.
2. [M15] Prove that $F_1 + F_3 + \cdots + F_{2n-1} = F_{2n}$ and that $F_2 + F_4 + \cdots + F_{2n} = F_{2n+1} - 1$.
3. [M15] Run the recurrence backwards to define $F_{-n}$, and prove that $F_{-n} = (-1)^{n+1}F_n$.
4. [M15] Prove that $F_{n+1}^2 - F_{n-1}^2 = F_{2n}$ for $n \ge 1$.
5. [M25] Prove that $F_{3n} = F_{n+1}^3 + F_n^3 - F_{n-1}^3$ for $n \ge 1$.
6. [M20] Prove that $\sum_k\binom nkF_k = F_{2n}$ with the matrix $Q$.
7. [M22] Prove that $F_mF_{n+1} - F_{m+1}F_n = (-1)^nF_{m-n}$ for $m \ge n \ge 0$.
8. [M20] Prove that the number of compositions of $n$ into $1$s and $2$s with exactly $k$ parts equal to $2$ is $\binom{n-k}{k}$, and use it to give a second proof of the theorem on the shallow diagonals.
9. [10] Run the algorithm of fast doubling for $n = 10$ and list the pairs $(a, b)$.
10. [M20] Prove that $\sum_{k=1}^nkF_k = nF_{n+2} - F_{n+3} + 2$.

### Lean

Mathlib proves the recurrence, the addition law, both doubling formulas and the shallow diagonals, and Cassini's identity for integer indices. The matrix form and the sums of the first terms are not stated, and fast doubling has no Lean definition here.

### Notes and history

Leonardo of Pisa, called Fibonacci, put the rabbit problem in his *Liber abaci* (1202), and the numbers have carried his name since Edouard Lucas used it in the 1870s. Indian prosodists knew the sequence earlier, as the count of rhythms with short and long beats, which is the composition count of the second example. Robert Simson noted the identity of Cassini's type in 1753, and Giovanni Cassini found it in 1680. Lucas gave most of the identities of this section in the 1870s.

TAOCP gives the definition in eqs. 1.2.8(1) and 1.2.8(2), Cassini's identity in eq. 1.2.8(4), the matrix form in eq. 1.2.8(5) and the addition law in eq. 1.2.8(6). The proofs here are by induction and by the matrix. The method of fast doubling is a standard trick, and Section 4.6.3 of TAOCP, Volume 2, treats the related problem of fast powers.
