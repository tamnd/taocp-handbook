---
title: Enough Lean to read a statement
sources: [ADKU24, AvMa24]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-opus-5-5
reviewed_by: []
---
## Enough Lean to read a statement

A Lean statement is a precise sentence of mathematics. It is longer than the sentence of a book, because it says everything: the type of each variable, the range of each sum, the meaning of each symbol. This section gives the parts that you meet most often.

### Types

Every object in Lean has a type. The types of numbers that the project uses most are these:

| Lean | Meaning |
|---|---|
| `ℕ` | the natural numbers 0, 1, 2, ... |
| `ℤ` | the integers |
| `ℚ` | the rational numbers |
| `ℝ` | the real numbers |
| `ℂ` | the complex numbers |
| `Bool` | the two values `true` and `false` |
| `Prop` | the type of statements |

The notation `(n : ℕ)` means "$n$ is a natural number". The notation `(x : ℝ)` means "$x$ is a real number". A number such as `(3 : ℚ)` is the rational number 3. The same symbol 3 can live in several types, and Lean always knows which one is meant.

**Example P0.4.1.** In `ℕ`, subtraction cannot go below 0. So `3 - 5 = 0` in `ℕ`. In `ℤ`, `3 - 5 = -2`. Division in `ℕ` rounds down: `7 / 2 = 3`. These rules matter when you read a statement about binomial coefficients, where $n - k$ appears. The project writes such statements over `ℤ` or `ℚ`, or it says why the subtraction cannot go below 0 (spec 06.1).

**Example P0.4.2.** In Lean, division by zero gives zero: `(5 : ℚ) / 0 = 0`. This is a convention, not a theorem of arithmetic. It makes Knuth's rule $x \bmod 0 = x$ come out by itself: the project defines `TAOCP.kmod x y` as $x - y\lfloor x/y \rfloor$, and for $y = 0$ this is $x - 0 = x$.

### Functions

A function from `ℕ` to `ℚ` has the type `ℕ → ℚ`. You apply a function by writing its argument after it, with a space: `f n`, not `f(n)`. A function of two arguments is written `f m n`. Several functions are written after their argument with a dot: `n.choose k` is $\binom{n}{k}$ and `n.factorial` is $n!$.

**Example P0.4.3.** Mathlib defines the harmonic numbers as a function `harmonic : ℕ → ℚ`. So `harmonic 3` is $H_3 = 1 + \frac12 + \frac13 = \frac{11}{6}$.

**Example P0.4.4.** `Nat.fib 10` is the Fibonacci number $F_{10} = 55$. The project adds `TAOCP.fibInt : ℤ → ℤ` for Knuth's $F_n$ with negative $n$, because Mathlib's function takes only natural numbers.

### Theorems

A theorem has a name, its variables, a colon, and the claim:

```lean
theorem Nat.sum_range_choose (n : ℕ) :
    (∑ m ∈ Finset.range (n + 1), n.choose m) = 2 ^ n
```

Read it like this: "For every natural number $n$, the sum of $\binom{n}{m}$ over $m$ from 0 to $n$ is $2^n$." The variables before the colon are quantified for all values. The proof comes after `:=` or `by`, and the handbook usually does not show it.

### Quantifiers and connectives

| Lean | Meaning |
|---|---|
| `∀ n, P n` | for every $n$, $P(n)$ |
| `∃ n, P n` | there is an $n$ with $P(n)$ |
| `P ∧ Q` | $P$ and $Q$ |
| `P ∨ Q` | $P$ or $Q$ |
| `¬P` | not $P$ |
| `P → Q` | if $P$ then $Q$ |
| `P ↔ Q` | $P$ if and only if $Q$ |

**Example P0.4.5.** Mathlib has the theorem `Nat.exists_infinite_primes (n : ℕ) : ∃ p, n ≤ p ∧ Nat.Prime p`. Read: "for every $n$, there is a prime $p$ with $n \le p$". This says that there are infinitely many primes.

**Example P0.4.6.** The statement `∀ n : ℕ, 0 < n → n.factorial ≥ n` reads: "for every natural number $n$, if $n > 0$ then $n! \ge n$". The arrow after a hypothesis is "if ... then".

### Sums and products

A sum is written `∑ i ∈ s, f i`, where `s` is a finite set. The set `Finset.range n` is $\{0, 1, \ldots, n-1\}$. It does not contain $n$. A product is written in the same way with `∏`.

```lean
theorem Finset.sum_range_id_mul_two (n : ℕ) :
    (∑ i ∈ Finset.range n, i) * 2 = n * (n - 1)
```

This is the sum $0 + 1 + \cdots + (n-1)$, times 2. It equals $n(n-1)$. The subtraction $n - 1$ is in `ℕ`, so for $n = 0$ it is $0$, and both sides are 0.

**Example P0.4.7.** For $n = 5$, the left side is $(0+1+2+3+4) \cdot 2 = 20$ and the right side is $5 \cdot 4 = 20$.

**Example P0.4.8.** Knuth writes sums such as $\sum_{1 \le k \le n} a_k$. In Lean this is `∑ k ∈ Finset.Icc 1 n, a k`, where `Finset.Icc 1 n` is the set $\{1, \ldots, n\}$. A reader must check the range of each sum: `range n` starts at 0 and stops before $n$, `Icc 1 n` starts at 1 and stops at $n$.
