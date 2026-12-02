---
title: Strong induction
sources: [Vel19, LLM18]
reads_with: [Vel19:6.4, LLM18:5.1, LLM18:5.2, LLM18:6.1]
requires: [P1.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Strong induction

### Statement

Try to prove by ordinary induction that every integer $n \ge 2$ is a product of primes. The hypothesis $P(k)$ says that $k$ is a product of primes, and the step must show it for $k + 1$. But if $k + 1$ is composite, it is $ab$ for two numbers that are usually far below $k$, and the hypothesis says nothing about them. What the proof needs is the claim for all smaller numbers at once. Strong induction supplies exactly that, by letting the step assume every earlier case.

**Theorem P1.5.1 (the principle of strong induction).** Let $P(n)$ be a statement about the natural number $n$, and let $a$ be a natural number. If for every $k \ge a$ the following is true,

$$\text{if } P(j) \text{ holds for every } j \text{ with } a \le j < k, \text{ then } P(k) \text{ holds,}$$

then $P(n)$ holds for every $n \ge a$.

Lean: `Nat.strong_induction_on` and the tactic `induction n using Nat.strong_induction_on with | _ n ih => ...` (Mathlib); `Nat.strongRecOn` is the same principle for definitions.

For $k = a$ there is no $j$ with $a \le j < a$, so the hypothesis is empty and the condition says that $P(a)$ is true outright. A proof by strong induction may therefore have no separate base case, but it often has one, since the argument for the least values is often a special one. The proof has two parts: *let $k \ge a$ and assume $P(j)$ for all $a \le j < k$*, and *prove $P(k)$*. The assumption is the *strong induction hypothesis*.

Strong induction proves nothing that ordinary induction cannot, because it reduces to it by a stronger claim in the sense of Section 4.2: that all cases up to $n$ hold.

**Theorem P1.5.2 (strong induction from weak induction).** The principle of strong induction follows from the principle of induction of Chapter 4.

*Proof.* The idea is to apply weak induction not to $P$ but to the statement that $P$ holds up to $n$, because that statement is exactly the hypothesis that the strong step wants. Assume the step of the principle of strong induction. Let $Q(n)$ be the statement "$P(j)$ for all $j$ with $a \le j \le n$", for $n \ge a - 1$ (for $n = a - 1$ the statement is empty and true). Base: $Q(a - 1)$ is true. Step: assume $Q(k)$ for some $k \ge a - 1$, that is, $P(j)$ for all $a \le j \le k$. This is the hypothesis of the principle for the number $k + 1$, so $P(k + 1)$ holds, and with $Q(k)$ this is $Q(k + 1)$. By induction $Q(n)$ holds for all $n \ge a - 1$, so $P(n)$ holds for all $n \ge a$. $\square$

The two principles therefore have the same strength: weak induction is the special case of strong induction that uses only $P(k - 1)$.



**Example P1.5.3 (postage).** Claim: every amount of $12$ or more can be paid with stamps of $4$ and $5$. Strong induction with $a = 12$. The amounts $12 = 3 \cdot 4$, $13 = 2 \cdot 4 + 5$, $14 = 4 + 2 \cdot 5$ and $15 = 3 \cdot 5$ are the base cases, four of them because the step goes back by $4$. For $k \ge 16$ the amount $k - 4 \ge 12$ can be paid by the hypothesis, and one more stamp of $4$ pays $k$. The claim is best possible: the sums that fewer than three stamps give are $0, 4, 5, 8, 9, 10$ below $12$, so the amounts $1, 2, 3, 6, 7, 11$ cannot be paid, and in particular $11$ cannot.

In the binary representation, subtracting the largest power of $2$ leaves a number far below $k - 1$.

**Example P1.5.4 (the binary representation).** Claim: every integer $n \ge 1$ is a sum of distinct powers of $2$. Let $k \ge 1$ and assume the claim for every $j$ with $1 \le j < k$. If $k = 1 = 2^0$, it is done. Otherwise let $2^m$ be the largest power of $2$ with $2^m \le k$. If $k = 2^m$, it is done. If not, $r = k - 2^m$ satisfies $1 \le r < 2^m$ (since $k < 2^{m+1}$), and $r < k$. By the hypothesis, $r$ is a sum of distinct powers of $2$, all below $2^m$, since their sum is below $2^m$. Adding $2^m$ gives $k$. For $k = 100 = 64 + 32 + 4$.



**Theorem P1.5.5 (a prime divisor).** Every integer $n \ge 2$ has a prime divisor.

*Proof.* A *prime* is an integer $p \ge 2$ whose only positive divisors are $1$ and $p$. The idea is that a composite number has a proper divisor, which is smaller and so has a prime divisor by the hypothesis. Let $k \ge 2$ and assume the claim for every $j$ with $2 \le j < k$. If $k$ is prime, then $k$ divides $k$. If not, then $k = ab$ with $1 < a < k$ and $1 < b < k$. By the hypothesis, $a$ has a prime divisor $p$, and $p \mid a \mid k$. $\square$

**Theorem P1.5.6 (existence of a prime factorization).** Every integer $n \ge 2$ is a product of primes, with a prime counted as a product of one factor.

Lean: `Nat.exists_prime_and_dvd` gives the prime divisor (Mathlib); the list of prime factors is `Nat.primeFactorsList`, formerly `Nat.factors`.

*Proof.* Here the hypothesis is used twice, once for each factor, and both factors are smaller than $k$. Let $k \ge 2$ and assume the claim for all $j$ with $2 \le j < k$. If $k$ is prime, the product has one factor. If not, $k = ab$ with $1 < a, b < k$, and by the hypothesis $a$ and $b$ are products of primes. The product of the two lists is a list for $k$. $\square$

**Example P1.5.7.** $360 = 2 \cdot 2 \cdot 2 \cdot 3 \cdot 3 \cdot 5$ and $2023 = 7 \cdot 17 \cdot 17$. A proof by weak induction would need $P(k)$ to give the factorization of the factors $a$ and $b$ of $k$, which are not $k - 1$.



**Example P1.5.8 (a recurrence that refers to half).** Let $T(1) = 1$ and $T(n) = T(\lfloor n/2 \rfloor) + 1$ for $n \ge 2$. Claim: $T(n) = \lfloor \log_2 n \rfloor + 1$, which is the number of digits of $n$ in base $2$. Let $k \ge 2$ and assume the claim for $1 \le j < k$. Since $\lfloor k/2 \rfloor < k$, $T(k) = \lfloor \log_2 \lfloor k/2 \rfloor \rfloor + 2$. If $2^m \le k < 2^{m+1}$, then $2^{m-1} \le \lfloor k/2 \rfloor < 2^m$, so $\lfloor \log_2 \lfloor k/2 \rfloor \rfloor = m - 1$ and $T(k) = m + 1 = \lfloor \log_2 k \rfloor + 1$. For $n = 1000$, $T = 10$, the number of binary digits of $1000$.

### Proof

The principle itself was proved above, so what remains is how to write a proof that uses it. The steps are these.

1. Say that the induction is strong, with the statement $P(n)$ and the first value $a$.
2. Let $k \ge a$ be arbitrary and assume $P(j)$ for all $a \le j < k$.
3. Prove $P(k)$, with cases if needed: a case for the small $k$ that has no usable $j$, and a case for the larger $k$ that reduces to smaller values.
4. Check that each smaller value used is at least $a$ and less than $k$.

The usual error is at step 4. A proof that uses $P(k - 2)$ for all $k$ is valid only for $k - 2 \ge a$, and the cases $k = a$ and $k = a + 1$ need their own proof. The postage example has four base cases for this reason: the step uses $k - 4$, so the first four values must be done by hand.

### Examples



**Example P1.5.9 (every $n \ge 12$ with stamps of $3$ and $7$).** Strong induction with the base cases $12 = 4 \cdot 3$, $13 = 2 \cdot 3 + 7$ and $14 = 2 \cdot 7$. For $k \ge 15$ the amount $k - 3 \ge 12$ can be paid by the hypothesis, and one more stamp of $3$ pays $k$. The step goes back by $3$, so there are three base cases. The amounts that cannot be paid are $1, 2, 4, 5, 8, 11$.

**Example P1.5.10 (Zeckendorf's representation).** Claim: every integer $n \ge 1$ is a sum of Fibonacci numbers with distinct indices at least $2$. Let $k \ge 1$ and assume the claim for $1 \le j < k$. Let $F_m$ be the largest Fibonacci number with $m \ge 2$ and $F_m \le k$. If $k = F_m$, done. Otherwise $r = k - F_m \ge 1$, and $k < F_{m+1}$ gives $r < F_{m+1} - F_m = F_{m-1}$, so the numbers of the representation of $r$ have indices at most $m - 2$, and $F_m$ can be added with a different index. For $k = 100$, the largest is $F_{11} = 89$, and $100 = 89 + 8 + 3$.

**Example P1.5.11 (a false proof).** Claim: every integer $n \ge 2$ is even. Strong induction: let $k \ge 2$, and assume the claim for $2 \le j < k$. Write $k = (k - 2) + 2$, a sum of two even numbers. The step is false for $k = 3$, since $k - 2 = 1 < 2$, and for $k = 2$ there is no base case. The claim is false for $n = 3$.

### Exercises

Exercises 1 to 3 repeat the postage and binary arguments, 4 to 8 use the principle on primes, recurrences and Fibonacci numbers, 9 relates the two principles in both directions, and 10 finds the case at which a false proof breaks.

1. [10] Show that every amount of $12$ or more can be paid with stamps of $4$ and $5$, and list the amounts that cannot.
2. [12] Show that every amount of $12$ or more can be paid with stamps of $3$ and $7$, and list the amounts that cannot.
3. [14] Prove that every integer $n \ge 1$ is a sum of distinct powers of $2$, and write $75$ in this form.
4. [14] Prove that every integer $n \ge 2$ has a prime divisor, and find the least prime divisor of $2023$ and of $30031$.
5. [15] Prove that every integer $n \ge 2$ is a product of primes, and write $1001$ and $1024$ as products of primes.
6. [16] Let $T(1) = 1$ and $T(n) = T(\lfloor n/2 \rfloor) + 1$. Prove that $T(n) = \lfloor \log_2 n \rfloor + 1$ for $n \ge 1$, and find $T(1000)$.
7. [M20] Prove that every integer $n \ge 1$ is a sum of Fibonacci numbers with distinct indices at least $2$, and write $100$ in this form.
8. [M20] Prove that the number of prime factors of $n \ge 2$, counted with multiplicity, is at most $\log_2 n$.
9. [M22] Show that strong induction follows from weak induction by the statement $Q(n)$ of the text, and show that weak induction follows from strong induction.
10. [M25] Find the error: "Claim: every integer $n \ge 2$ is even. Proof: for $k \ge 2$, $k = (k - 2) + 2$ is a sum of two even numbers by the hypothesis." Say which cases of the step fail.

### Lean

In Lean a proof by strong induction has the hypothesis for every smaller number in the context. Mathlib has the existence of a prime divisor of any number other than $1$, and the least prime divisor with a proof that it is prime; a factorization such as $2023 = 7 \cdot 17^2$ is checked by evaluation, which confirms one case only.

### Notes and history

Strong induction is also called *complete induction* or *course-of-values induction*. The binary representation is in the work of Leibniz of 1703 (*Explication de l'arithmétique binaire*). The representation of Zeckendorf is from 1972, and Lekkerkerker found it in 1952. The existence of a prime factorization is in Book VII of Euclid, and its uniqueness is the subject of Section 3. TAOCP Section 1.2.1 allows the proof of $P(n)$ to use all of $P(1), \dots, P(n - 1)$, which is the strong form.
