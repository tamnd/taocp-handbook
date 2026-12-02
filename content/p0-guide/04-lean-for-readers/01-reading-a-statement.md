---
title: Enough Lean to read a statement
sources: [ADKU24, AvMa24]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Enough Lean to read a statement

A Lean statement is a sentence of mathematics with nothing left to the reader's judgment. Where a book writes "for $n\ge1$" and trusts you to know that $n$ is an integer, Lean states the type of each variable, the range of each sum and the meaning of each symbol. The result is longer, but it can be read mechanically, and the few constructions below cover most of what you will meet.

### Types

Every object in Lean has a type, and the type decides what operations mean. The types of numbers that the project uses most are these:

| Lean | Meaning |
|---|---|
| `ℕ` | the natural numbers 0, 1, 2, ... |
| `ℤ` | the integers |
| `ℚ` | the rational numbers |
| `ℝ` | the real numbers |
| `ℂ` | the complex numbers |
| `Bool` | the two values `true` and `false` |
| `Prop` | the type of statements |

The notation `(n : ℕ)` says that $n$ is a natural number, and `(x : ℝ)` says that $x$ is a real number. A numeral such as `(3 : ℚ)` is the rational number 3: the same symbol 3 can live in several types, and Lean always knows which one is meant.

The type matters most for subtraction and division, which behave differently in different types.

**Example P0.4.1.** In `ℕ`, subtraction cannot go below 0, so `3 - 5 = 0`; in `ℤ`, `3 - 5 = -2`. Division in `ℕ` rounds down: `7 / 2 = 3`. This is the first thing to check when a statement about binomial coefficients contains $n - k$. The project writes such statements over `ℤ` or `ℚ`, or it says why the subtraction cannot go below 0 (spec 06.1).

**Example P0.4.2.** In Lean, division by zero gives zero: `(5 : ℚ) / 0 = 0`. This is a convention, not a theorem of arithmetic: it makes division defined everywhere, so that a statement needs no side condition $y \ne 0$ merely to make sense. It also makes Knuth's rule $x \bmod 0 = x$ come out by itself: the project defines `TAOCP.kmod x y` as $x - y\lfloor x/y \rfloor$, and for $y = 0$ this is $x - 0 = x$.

### Functions

A function from `ℕ` to `ℚ` has the type `ℕ → ℚ`. Lean applies a function by writing the argument after it, separated by a space: `f n`, not `f(n)`, and `f m n` for two arguments. Some functions are written after their argument with a dot: `n.choose k` is $\binom{n}{k}$ and `n.factorial` is $n!$.

**Example P0.4.3.** Mathlib defines the harmonic numbers as a function `harmonic : ℕ → ℚ`, so `harmonic 3` is $H_3 = 1 + \frac12 + \frac13 = \frac{11}{6}$.

**Example P0.4.4.** A function of Mathlib can be narrower than Knuth's. `Nat.fib 10` is the Fibonacci number $F_{10} = 55$, but `Nat.fib` takes only natural numbers, so the project adds `TAOCP.fibInt : ℤ → ℤ` for Knuth's $F_n$ with negative $n$.

### Theorems

A theorem has a name, its variables, a colon and the claim:

```lean
theorem Nat.sum_range_choose (n : ℕ) :
    (∑ m ∈ Finset.range (n + 1), n.choose m) = 2 ^ n
```

Read it as: "For every natural number $n$, the sum of $\binom{n}{m}$ over $m$ from 0 to $n$ is $2^n$." Variables that stand before the colon are quantified over all their values. The proof comes after `:=` or `by`; the handbook usually leaves it out, because the statement is what a reader needs.

### Quantifiers and connectives

A claim with more than one clause is built from the logical words of an ordinary proof, and Lean has one symbol for each.

| Lean | Meaning |
|---|---|
| `∀ n, P n` | for every $n$, $P(n)$ |
| `∃ n, P n` | there is an $n$ with $P(n)$ |
| `P ∧ Q` | $P$ and $Q$ |
| `P ∨ Q` | $P$ or $Q$ |
| `¬P` | not $P$ |
| `P → Q` | if $P$ then $Q$ |
| `P ↔ Q` | $P$ if and only if $Q$ |

**Example P0.4.5.** Mathlib has the theorem `Nat.exists_infinite_primes (n : ℕ) : ∃ p, n ≤ p ∧ Nat.Prime p`. It reads: "for every $n$, there is a prime $p$ with $n \le p$". Since $n$ is arbitrary, this says that there are infinitely many primes.

**Example P0.4.6.** A hypothesis appears as the left side of an arrow. The statement `∀ n : ℕ, 0 < n → n.factorial ≥ n` reads: "for every natural number $n$, if $n > 0$ then $n! \ge n$".

### Sums and products

A sum is written `∑ i ∈ s, f i`, where `s` is a finite set, and a product is written the same way with `∏`. The set `Finset.range n` is $\{0, 1, \ldots, n-1\}$, so it stops before $n$.

```lean
theorem Finset.sum_range_id_mul_two (n : ℕ) :
    (∑ i ∈ Finset.range n, i) * 2 = n * (n - 1)
```

The left side is the sum $0 + 1 + \cdots + (n-1)$ doubled, and the claim is that it equals $n(n-1)$. The subtraction $n - 1$ is taken in `ℕ`, so for $n = 0$ it is $0$ and both sides are 0.

**Example P0.4.7.** A small case is the quickest check that you have read a statement correctly. For $n = 5$, the left side is $(0+1+2+3+4) \cdot 2 = 20$ and the right side is $5 \cdot 4 = 20$.

**Example P0.4.8.** The commonest slip in translating a sum is its range. Knuth writes sums such as $\sum_{1 \le k \le n} a_k$. In Lean this is `∑ k ∈ Finset.Icc 1 n, a k`, where `Finset.Icc 1 n` is the set $\{1, \ldots, n\}$. Always check the range of a sum: `range n` starts at 0 and stops before $n$, while `Icc 1 n` starts at 1 and stops at $n$.
