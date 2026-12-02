---
title: Variants and termination
sources: [Vel19, LLM18]
reads_with: [LLM18:6.3, LLM18:6.4, Vel19:6.1]
requires: [P1.5, P1.7]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Variants and termination

### Statement

An invariant says what is true if a loop stops, and the loop *while $i \ne 10$ do $i \gets i + 2$* shows how little that is. What rules out an endless loop is a quantity that cannot keep falling. A natural number is the obvious example, since a natural number cannot fall forever, and Chapter 7 generalized this to any well-founded set.

**Definition P1.8.15 (variant).** Let a loop *while $B$ do $S$* have an invariant $I$. A *variant* is a function $\mu$ from states to a well-founded set $(W, \prec)$ such that, for every state $s$ with $I(s)$ and $B(s)$ true, the state $s'$ after one pass has $\mu(s') \prec \mu(s)$. In most loops $W = \mathbb N$ and $\prec$ is $<$.

The proof that a variant forces the loop to stop is by contradiction, and the contradiction is an infinite descending chain.

**Theorem P1.8.16 (termination).** If a loop has an invariant $I$ that holds initially and a variant $\mu$, then the loop exits after a finite number of passes.

*Proof.* Suppose that the loop makes an infinite number of passes, with states $s_0, s_1, s_2, \dots$. By the invariant principle $I(s_k)$ holds for all $k$, and $B(s_k)$ holds since pass $k + 1$ runs. By the definition of a variant, $\mu(s_{k+1}) \prec \mu(s_k)$ for all $k$, which is an infinite descending chain in $W$. There is no such chain, since $W$ is well-founded (Chapter 7). $\square$

When $W = \mathbb N$ the proof gives a bound as well: if $\mu(s_0) = V$ and each pass lowers $\mu$ by at least $1$ without going below $0$, then the loop makes at most $V$ passes.

**Definition P1.8.17 (total correctness).** A loop is *totally correct* for the precondition $P$ and the postcondition $Q$ if every run that starts in a state where $P$ holds exits, and $Q$ holds at the exit. So total correctness is partial correctness (Section 1) plus termination (this section). The proof has therefore four checks: initialization, maintenance, use at exit, and the fall of the variant.

The variant needs the invariant. A pass may lower a quantity only while the state is of the right kind, and the invariant says which kind of state occurs. For example, the quantity $n$ falls in the loop *while $n \ne 0$ do $n \gets n - 1$* only if $n \ge 0$ at the start. For $n = -1$ the loop never exits.

**Example P1.8.18 (the loops of Section 1).** The loops of Section 1 have these variants.

- The sum loop (*while $i \le n$*, $i \gets i + 1$): $\mu = n + 1 - i$. The invariant gives $i \le n + 1$, so $\mu \ge 0$. A pass lowers it by $1$. For $n = 10$ it makes $10$ passes.
- The power loop: $\mu = e$. A pass takes $e > 0$ to $\lfloor e/2 \rfloor < e$.
- The multiplication loop: $\mu = y$. A pass runs only when $y > 0$, and gives $y - 1$ or $y / 2$.
- The division loop: $\mu = r$. A pass takes $r \ge n > 0$ to $r - n < r$, and keeps $r \ge 0$.
- The square root loop: $\mu = n - a^2$. The invariant gives $a^2 \le n$, so $\mu \ge 0$, and a pass raises $a$, so $\mu$ falls.
- Euclid's loop of Chapter 5: $\mu = n$. A pass takes $(m, n)$ to $(n, m \bmod n)$ with $m \bmod n < n$.

In the sum, division and square root loops it is the invariant that keeps $\mu$ from going negative; in the power and multiplication loops $e$ and $y$ are natural numbers to begin with.

**Example P1.8.19 (a loop that ends for some starts only).** The loop *while $n \ne 0$ do $n \gets n - 2$* has the invariant "$n \equiv N \pmod 2$", where $N$ is the start. At exit $n = 0$, so $N$ is even, and partial correctness for the postcondition "$N$ is even" holds. The loop exits iff $N$ is even and $N \ge 0$. For an odd $N$ the values $N, N - 2, \dots$ never reach $0$. The natural quantity $n$ is not a variant, since it is not bounded below when $N < 0$ or $N$ is odd. The loop is totally correct for the precondition "$N$ is a natural number and $N$ is even".

When one counter falls slowly and another is reset, no single natural number may fall at every pass, and a pair compared lexicographically does the work.

**Definition P1.8.20 (lexicographic variant).** A pair $(\mu_1, \mu_2) \in \mathbb N \times \mathbb N$ falls in the lexicographic order if $\mu_1$ falls, or $\mu_1$ stays and $\mu_2$ falls. By the theorem of Chapter 7 the lexicographic order on $\mathbb N \times \mathbb N$ is well-founded, so such a pair is a variant in the sense of Definition P1.8.15.

**Example P1.8.21 (a counter that is reset).** The loop is: while $x > 0$ or $y > 0$: if $y > 0$ then $y \gets y - 1$, else $x \gets x - 1$ and $y \gets 10$. The quantity $x + y$ does not fall in the second case (it rises from $x$ to $x + 9$). The pair $(x, y)$ falls in the lexicographic order: in the first case $x$ stays and $y$ falls, and in the second $x$ falls. From $(2, 3)$ the loop makes $25$ passes: $3$ passes bring $y$ to $0$, and then each of the two values of $x$ takes one pass to reset and $10$ more to count down, so $3 + 11 + 11 = 25$.

### Proof

To find a variant, look for a quantity that is a natural number, that falls at each pass, and that is bounded below because of the invariant. The distance between a counter and its limit, as in $n + 1 - i$, is the commonest choice, and the exit test often names the quantity: a test $r \ge n$ points to $r$, and a test $y > 0$ points to $y$. If no quantity falls at every pass, try a pair or a triple in the lexicographic order, with the slowest counter first.

A variant proves that the number of passes is finite, and when it is a natural number it also bounds that number. The bound can be weak. For Euclid's loop on $(1147, 851)$ the variant is $n = 851$ at the start, and the loop makes only $4$ passes. A finer analysis gives a better bound, but the proof of termination does not need it.

A variant outside $\mathbb N$ can be easier to find, as in this loop: while $x > 0$: if $y > 0$ then $y \gets y - 1$, else $x \gets x - 1$ and $y \gets x$. The pair $(x, y)$ falls in the lexicographic order, so the loop ends. The start $(x, y) = (n, n)$ takes $n(n + 3)/2$ passes, for example $9$ passes for $n = 3$, so the number of passes is not bounded by the first value of either counter. A natural variant exists too: $x(x + 3)/2 + y$ falls by $1$ when $y$ falls and by $2$ when $x$ falls. But it is found only after the passes are counted, while the pair needs no count. In general, when each state has one next state and the loop ends from every start, the number of passes left is a natural variant. A set other than $\mathbb N$ is truly needed only when a step may choose among infinitely many next states, as in Exercise 7.3-9.

The Collatz process marks the limit of the method. It is the loop: while $n \ne 1$: if $n$ is even then $n \gets n / 2$, else $n \gets 3n + 1$. The invariant "$n \ge 1$" holds, and it is not known whether the loop exits for every start. No variant is known either, and the obvious candidates fail: $n$ itself rises from $7$ to $22$ in one pass, and the number of binary digits rises from $3$ to $5$ with it. The loop exits from $7$ after $16$ passes, from $27$ after $111$ passes, and from $97$ after $118$ passes. Among the starts below $10000$ the start $6171$ takes the largest number of passes, which is $261$. A proof of termination for all $n$ would need a variant that nobody has found, so the question is open. That is the reason to separate partial correctness from total correctness: a loop for which only the first is known can be useful, and cannot be called an algorithm until the second is shown.

The same argument covers recursion without a loop. A recursive function ends when its arguments have a measure and each recursive call is on arguments of smaller measure. Chapter 7 proved the termination of Ackermann's function by the lexicographic order, and Chapter 6 used the length of a list.

### Examples

**Example P1.8.22 (halving).** The loop is: while $n > 1$: $n \gets \lceil n / 2 \rceil$. For $n \ge 2$ one has $\lceil n/2 \rceil < n$, so $\mu = n$ is a variant and the loop exits with $n = 1$. The number of passes is $\lceil \log_2 N \rceil$ for the start $N \ge 2$, which is the number of binary digits of $N - 1$. For $N = 13$ the values are $13, 7, 4, 2, 1$, four passes, and $\lceil \log_2 13 \rceil = 4$. A proof is Exercise 7.

**Example P1.8.23 (the subtractive Euclid algorithm).** The loop is: while $a \ne b$: if $a > b$ then $a \gets a - b$, else $b \gets b - a$. The invariant is $a, b \ge 1$ and $\gcd(a, b) = \gcd(A, B)$ for the start $(A, B)$. The variant is $a + b$, which falls by $\min(a, b) \ge 1$. At exit $a = b$ and $\gcd(a, a) = a$. For $(1147, 851)$ the loop makes $10$ passes and gives $37$, for $(544, 119)$ it makes $8$ passes and gives $17$, and for $(100, 1)$ it makes $99$ passes. This loop is slow when one number is much larger than the other, and Euclid's loop, which subtracts many times in one division, repairs this.

**Example P1.8.24 (a variant that is a multiset).** Let a state be a finite list of natural numbers. A pass takes one number $k \ge 1$ from the list and replaces it by any finite number of copies of $k - 1$. The sum of the list can rise, and the length can rise. The loop still ends, but the proof needs a variant in a larger well-founded set: the vector $(c_K, c_{K-1}, \dots, c_1)$ where $c_j$ is the number of entries equal to $j$ and $K$ is the largest entry at the start, in the lexicographic order. A pass lowers some $c_k$ by one and raises only $c_{k-1}$, which comes later. This is the idea of the nested counters above.

### Exercises

Exercises 1 to 5 are hand work: finding variants, running the Collatz and reset loops, and checking the counts of the text. Exercises 6 and 7 prove two loops of the section, and Exercises 8 and 9 prove the bound that a natural variant gives and the count for the loop whose variant is a pair. Exercise 10 asks why the two obvious quantities fail for the Collatz loop.

1. [10] Give a variant for each loop of Section 1: the sum loop, the power loop, the doubling loop and the division loop.
2. [12] Prove that the power loop for $n \ge 1$ makes exactly $\lfloor \log_2 n \rfloor + 1$ passes, using the variant $e$, and check $n = 13$.
3. [14] For the loop *while $n \ne 0$ do $n \gets n - 2$* give the invariant, the postcondition for the case where it exits, and the condition on the start under which it is totally correct.
4. [14] Run the Collatz loop from $n = 7$, $n = 9$ and $n = 12$, and count the passes.
5. [15] For the loop with the counter reset, from $(x, y) = (2, 3)$, list how many passes each value of $x$ takes, and check the total of $25$.
6. [M18] Prove the subtractive Euclid algorithm: invariant, variant, and the answer. Find the number of passes for $(48, 36)$.
7. [M20] Prove that the loop *while $n > 1$ do $n \gets \lceil n / 2 \rceil$* makes $\lceil \log_2 N \rceil$ passes from $N \ge 2$. Hint: the number of binary digits of $n - 1$ is that number, and $\lceil n/2 \rceil - 1 = \lfloor (n - 1)/2 \rfloor$.
8. [M22] Prove the bound: if each pass lowers a natural variant by at least $1$, the loop makes at most $\mu(s_0)$ passes. Show that the bound is exact for the sum loop and weak for Euclid's loop on $(1147, 851)$.
9. [M25] Prove that the loop with $y$ reset to $x$ ends, and that it takes $n(n + 3)/2$ passes from $(n, n)$.
10. [M20] Show that neither $n$ nor the number of binary digits of $n$ is a variant for the Collatz loop, by exhibiting a pass that raises each of them.

### Lean

Lean accepts a recursive function only together with a proof that it ends, and that proof is a variant in the sense of this section. The clause `termination_by` names the measure, and the clause `decreasing_by` supplies the proof that the measure falls at each call when Lean cannot find it. Behind the clauses is the theory of well-founded recursion, the type `WellFounded`. A loop with a state is written as a function with the state as arguments, and a loop that never ends is rejected.

### Notes and history

The proof of termination by a quantity that falls is already present in the argument that Euclid's algorithm ends. In the literature on the correctness of programs, which grew in the 1960s and 1970s, such a quantity is called a variant function or a bound function, and the distinction between partial and total correctness comes from the same years. The problem of Collatz was posed in 1937 and has been checked by computer for all starts up to a very large bound, but it is not solved. The loops of this section are small, and the method scales to long programs only with the help of a machine, which is the aim of the Lean files of the project.
