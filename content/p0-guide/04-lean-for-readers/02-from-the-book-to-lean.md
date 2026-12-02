---
title: From the book to a Lean statement
sources: [Knu97, ADKU24]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## From the book to a Lean statement

Each item of TAOCP that claims something gets a Lean statement, and the name of the statement is built from the number of the item, so the number alone leads you from the book to the code: equation (21) of Section 1.2.6 is `TAOCP.S1_2_6.eq21`. Once the names are clear, the real work of a translation is in the details of the statement, and three results followed into Lean show what those details are.

### The names

The Lean files of the project are in the repository `tamnd/taocp-lean`, under the root `TAOCP` (spec 06.8). The names follow the numbers of the book:

| Item in the book | Lean name |
|---|---|
| Section 1.2.6 | the namespace `TAOCP.S1_2_6` |
| equation (21) of Section 1.2.6 | `TAOCP.S1_2_6.eq21` |
| Theorem A of Section 5.1.4 | `TAOCP.S5_1_4.theoremA` |
| Algorithm E of Section 1.1 | the namespace `TAOCP.S1_1.E`, with the method `TAOCP.S1_1.E.method` |
| Program M of Section 1.3.2 | `TAOCP.S1_3_2.programM` |
| exercise 42 of Section 1.2.6 | the namespace `TAOCP.S1_2_6.Ex42` |
| part (a) of that exercise | `TAOCP.S1_2_6.Ex42.a` |

A section number such as 1.2.6 becomes `S1_2_6` in a name, because a dot in a Lean name already means something else.

A problem and its solution live in two files, so that a reader can see the problem without the proof, and so that the statement is fixed before anyone writes a proof. The file `TAOCP/Problems/S1_2_6/Ex42.lean` holds the docstring, the `answer` (when there is one) and the `statement`. The file `TAOCP/Solutions/S1_2_6/Ex42.lean` holds the proof, `theorem solved : statement`.

The docstring gives the exercise in the project's own words, with its number and its rating, and never copies the sentence of the book.

A statement can only be as general as the functions it is written with, and Knuth uses some that Mathlib lacks. These are defined in `TAOCP/Notation`; the most common ones are these:

| Lean | Knuth's notation | Book |
|---|---|---|
| `TAOCP.kmod x y` | $x \bmod y$ for real $x$ and $y$ | 1.2.4 |
| `TAOCP.binom r k` | $\binom{r}{k}$ for any $r$ and integer $k$ | 1.2.6 |
| `TAOCP.iverson P` | $[P]$, which is 1 when $P$ is true and 0 otherwise | 1.2.3 |
| `TAOCP.harmonicPow r n` | $H_n^{(r)}$ | 1.2.7 |
| `TAOCP.fibInt n` | $F_n$ for integer $n$ | 1.2.8 |
| `TAOCP.stirling1 n k`, `TAOCP.stirling2 n k` | the Stirling numbers | 1.2.6 |
| `TAOCP.eulerian n k` | the Eulerian numbers | 5.1.3 |

The binomial coefficient shows why the extra definitions are needed, and how they stay tied to Mathlib.

**Example P0.4.9.** Mathlib's `Nat.choose n k` takes two natural numbers, and for $n = 5$ and $k = 7$ it gives 0, as the book does. But Knuth also writes $\binom{-1}{3}$ and $\binom{1/2}{2}$, and these need `TAOCP.binom`. The value of `TAOCP.binom (-1 : ℚ) 3` is $(-1)(-2)(-3)/3! = -1$, and the value of `TAOCP.binom (1/2 : ℚ) 2` is $\frac12 \cdot (-\frac12)/2 = -\frac18$.

**Example P0.4.10.** For a negative lower index, `TAOCP.binom r k` is 0 whatever $r$ is; the lemma `TAOCP.binom_of_neg` says so. A second lemma, `TAOCP.binom_natCast`, makes the two definitions interchangeable where both apply: it says that `TAOCP.binom` and `Nat.choose` agree on natural numbers.

### First worked example: an identity of Section 1.2.6

Equation 1.2.6(21) is Vandermonde's convolution, which in the book holds for all real $r$ and $s$ and every integer $n$. The spec sketches its statement like this (spec 06.10):

```lean
/-- Vandermonde's convolution, 1.2.6-(21), for real upper indices. -/
theorem TAOCP.S1_2_6.eq21 (r s : ℝ) (n : ℤ) :
    ∑ᶠ k : ℤ, binom r k * binom s (n - k) = binom (r + s) n
```

Each part of the statement carries a decision about how general the claim is.

1. `(r s : ℝ)`: the upper indices are real numbers, not only natural numbers. A statement over `ℕ` would be weaker than the book, and the fidelity check F1 (Section 5.4) exists to catch that kind of weakening.
2. `(n : ℤ)`: the lower index is any integer. For $n < 0$ both sides are 0.
3. `∑ᶠ k : ℤ`: a sum over all integers $k$, which is Mathlib's `finsum`. It adds the terms that are not zero, provided there are finitely many of them. Here the term is 0 when $k < 0$ (because of the first factor) and when $k > n$ (because of the second), so only $k$ from 0 to $n$ count. This matches Knuth's convention that a sum over $k$ with no range runs over all integers.

Mathlib proves the case of natural numbers as `Nat.add_choose_eq`. The general statement is a separate theorem of the project, joined to the special case by a bridge lemma. Two cases show what the general form adds.

**Example P0.4.11.** Take $r = \frac12$, $s = 3$ and $n = 2$. The left side is $\binom{1/2}{0}\binom{3}{2} + \binom{1/2}{1}\binom{3}{1} + \binom{1/2}{2}\binom{3}{0} = 3 + \frac32 - \frac18 = \frac{35}{8}$, and the right side is $\binom{7/2}{2} = \frac{(7/2)(5/2)}{2} = \frac{35}{8}$. The upper indices are not integers, so this case lies outside what Mathlib's natural-number version covers.

**Example P0.4.12.** Take $r = 2$, $s = 3$ and $n = -1$. Every term of the left side has a factor $\binom{2}{k}$ with $k < 0$ or a factor $\binom{3}{-1-k}$ with $-1-k < 0$, so the left side is 0. The right side is $\binom{5}{-1} = 0$. This is the edge case in which the sum has no nonzero term at all.

### Second worked example: Algorithm 1.1E

Algorithm 1.1E is Euclid's algorithm. The file `TAOCP/V1/S1_1.lean` writes it with the command `knuth_algorithm`, in the step format of the book:

```lean
knuth_algorithm E (m n : ℕ) : ℕ requires 0 < m ∧ 0 < n where
  var r : ℕ := 0
  E1 "Divide." r := m % n
  E2 "Test the remainder." if r = 0 then halt n
  E3 "Shift." m := n; n := r; goto E1
```

Each line after `var` is one step of the book, and the command turns the lines into a machine in the namespace `TAOCP.S1_1.E`. A state of the machine pairs a step label (`E1`, `E2`, `E3` or `done`) with a store holding the variables $m$, $n$ and $r$ and the output `result`. The computational method is `TAOCP.S1_1.E.method`; its first state for inputs $m$ and $n$ is `TAOCP.S1_1.E.start m n`, and `TAOCP.S1_1.E.run x k` is the state reached after $k$ steps from the state `x`.

A machine can be run, but the reader wants to know what it computes, and that is the theorem `TAOCP.S1_1.E.correct`:

```lean
theorem correct (m n : ℕ) (hn : 0 < n) (h : method.Terminates (start m n)) :
    output (start m n) h = Nat.gcd m n
```

For natural numbers $m$ and $n$ with $0 < n$, if the computation from $m$ and $n$ stops, then its output is $\gcd(m, n)$. The proof `h` that the computation stops is an argument because the output is defined only for a computation that stops. Termination is a separate theorem, `TAOCP.S1_1.E.terminates`: it says that `E.method` is an algorithm, meaning that from each input satisfying the requirement the computation reaches `done`. A third theorem, `TAOCP.S1_1.E.steps_start`, counts the steps: $3T - 1$, where $T$ is the number of times step E1 runs.

**Example P0.4.13.** A run by hand shows all three theorems at work. Start with $m = 255$ and $n = 105$. The steps are E1 ($r = 45$), E2, E3 ($m = 105$, $n = 45$), E1 ($r = 15$), E2, E3 ($m = 45$, $n = 15$), E1 ($r = 0$), E2. After 8 steps the state is at `done` with store $m = 45$, $n = 15$, $r = 0$ and `result` $= 15$. Here $T = 3$, so $3T - 1 = 8$, and indeed $\gcd(255, 105) = 15$. In Lean, `#eval TAOCP.S1_1.E.run (TAOCP.S1_1.E.start 255 105) 8` prints this state.

**Example P0.4.14.** The hypotheses of a theorem need not be those of the algorithm. The command demands $0 < m$ and $0 < n$, as the book does, so the method accepts only such inputs, while the theorem `correct` needs only $0 < n$. That one cannot go: without it, step E1 would compute $m \bmod 0$; in Lean `m % 0 = m`, so the step does not fail, but the book does not define the algorithm for that input and no theorem may claim anything about it.

### Third worked example: a problem file

An exercise that asks for a value needs one more thing than a theorem: the value itself, written so that the claim about it can be stated. A problem file of kind K3 does this; the one below is an illustration for this guide and is not a node of the map.

```lean
import TAOCP.Notation

/-!
# Illustration (K3)
Find a closed form for the sum of `k * C(n, k)` over `k` from 0 to `n`.
-/
namespace TAOCP.Demo.SumKChoose

/-- The closed form `n 2^(n-1)`, written as `n 2^n / 2` to avoid
truncated subtraction. -/
def answer (n : ℕ) : ℚ := n * 2 ^ n / 2

def statement : Prop :=
  ∀ n : ℕ, (∑ k ∈ Finset.range (n + 1), (k : ℚ) * n.choose k) = answer n

end TAOCP.Demo.SumKChoose
```

The file contains no proof; that goes to `TAOCP/Solutions/...` as `theorem solved : statement`. Three details each remove a doubt that the reader would otherwise have to settle. The sum is over `range (n + 1)`, so $k$ goes from 0 to $n$. The terms are cast to `ℚ`, so no subtraction is truncated. And the answer is written as $n2^n/2$ in `ℚ`, which is $n2^{n-1}$ for $n \ge 1$ and 0 for $n = 0$.

**Example P0.4.15.** For $n = 3$ the sum is $0 + 3 + 6 + 3 = 12$, and `answer 3` is $3 \cdot 8 / 2 = 12$.

**Example P0.4.16.** The edge case $n = 0$ shows why the form over `ℚ` was chosen. Had `answer` been written as `n * 2 ^ (n - 1)` over `ℕ`, then `answer 0` would be $0 \cdot 2^0 = 0$, which is also right. But the reader would have to check that by hand, whereas the form over `ℚ` needs no check. Details of this kind are what the fidelity battery examines (Section 5.4).
