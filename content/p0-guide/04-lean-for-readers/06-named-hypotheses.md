---
title: Named hypotheses and proved-mod
sources: [ADKU24]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-opus-5-5
reviewed_by: []
---
## Named hypotheses and proved-mod

Some proofs need a published result that nobody has written in Lean yet. Examples are general theorems of complex analysis that the analysis of an algorithm uses. The project does not stop and wait for them. It also does not add them as axioms. It states each one as a named hypothesis, and the theorems that use it take it as an assumption. This section explains how that works and what the status `proved-mod` means.

### A hypothesis, not an axiom

A named hypothesis is a definition of a statement, of type `Prop`, in the file `TAOCP/Library/Hypotheses.lean` (spec 09.2). Its docstring gives the source in the literature. A theorem that needs it takes a proof of it as a hypothesis:

```lean
/-- Source: a published paper or book, cited in full. -/
def Hyp.someResult : Prop := ∀ n : ℕ, ...

theorem foo (h : Hyp.someResult) : ... := ...
```

This is different from an axiom in three ways. First, the hypothesis is in the statement of `foo`, so every reader sees it. Second, `#print axioms foo` stays clean, because nothing new was assumed globally. Third, when somebody later proves `Hyp.someResult` in Lean, the proof of `foo` applied to that proof gives the result with no hypothesis, and nothing else changes.

**Example P0.4.28.** Bertrand's postulate says that for every $n \ge 1$ there is a prime $p$ with $n < p \le 2n$. Suppose that Lean did not have it. Then the project would write

```lean
/-- Bertrand's postulate. Source: Chebyshev (1852). -/
def Hyp.bertrand : Prop :=
  ∀ n : ℕ, n ≠ 0 → ∃ p, Nat.Prime p ∧ n < p ∧ p ≤ 2 * n
```

A theorem that needs a prime between $n$ and $2n$ would take `(h : Hyp.bertrand)`. In fact Mathlib proves this statement as `Nat.exists_prime_lt_and_le_two_mul`, also known as `Nat.bertrand`. So the project does not need this hypothesis. The example only shows the shape.

**Example P0.4.29.** For $n = 10$ the postulate gives a prime in $(10, 20]$: there are four of them, 11, 13, 17 and 19. For $n = 1$ it gives $p = 2$.

### What proved-mod means

A node is `proved-mod` when its proof is clean and one of two things holds (spec 08.3):

1. The proof takes a named hypothesis.
2. The proof uses another node of the map that is not proved yet.

In both cases the result is proved "modulo" something: if the missing part holds, then the result holds. The site and the handbook print the hypotheses under the result, each with its source, and they name each unproved node that the proof uses (spec 14.3).

**Example P0.4.30.** Suppose that the proof of a node in Section 1.2.10 uses an identity of Section 1.2.7, and that identity is `stated` but not yet `proved`. Then the node of 1.2.10 is `proved-mod`, and its page names the identity of 1.2.7. When the identity becomes `proved`, the node of 1.2.10 becomes `proved` with no change to its own proof.

**Example P0.4.31.** A K4 exercise asks for an asymptotic form. Its proof uses a transfer theorem from analytic combinatorics in a general form that Mathlib lacks. The node is `proved-mod`. Its page prints the transfer theorem in words, cites its source, and links to the row of the table of black boxes (Chapter 6).

### How many hypotheses

The project keeps the list short. Each hypothesis is a row of the table of black boxes, and each row is a task: somebody should prove it in Lean, ideally for Mathlib. The first expected rows are analytic results used by the HM exercises (spec 09.2). Chapter 6 shows the table.
