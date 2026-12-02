---
title: Named hypotheses and proved-mod
sources: [ADKU24]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Named hypotheses and proved-mod

Some proofs need a published result that nobody has yet written in Lean, such as a general theorem of complex analysis that the analysis of an algorithm uses. The project neither waits for such a result nor adds it as an axiom. It states the result as a named hypothesis, and each theorem that uses it takes it as an assumption, in plain view, so that the reader always knows what is borrowed.

### A hypothesis, not an axiom

A named hypothesis is the definition of a statement, of type `Prop`, in the file `TAOCP/Library/Hypotheses.lean` (spec 09.2). Its docstring gives the source in the literature. A theorem that needs it takes a proof of it as a hypothesis:

```lean
/-- Source: a published paper or book, cited in full. -/
def Hyp.someResult : Prop := ∀ n : ℕ, ...

theorem foo (h : Hyp.someResult) : ... := ...
```

This differs from an axiom in three ways. The hypothesis stands in the statement of `foo`, so every reader sees it. The command `#print axioms foo` stays clean, because nothing was assumed globally. And when somebody later proves `Hyp.someResult` in Lean, applying `foo` to that proof gives the result with no hypothesis, and nothing else changes.

**Example P0.4.28.** A familiar theorem shows the shape of a named hypothesis. Bertrand's postulate says that for every $n \ge 1$ there is a prime $p$ with $n < p \le 2n$. If Lean did not have it, the project would write

```lean
/-- Bertrand's postulate. Source: Chebyshev (1852). -/
def Hyp.bertrand : Prop :=
  ∀ n : ℕ, n ≠ 0 → ∃ p, Nat.Prime p ∧ n < p ∧ p ≤ 2 * n
```

and a theorem that needs a prime between $n$ and $2n$ would take `(h : Hyp.bertrand)`. In fact Mathlib proves this statement as `Nat.exists_prime_lt_and_le_two_mul`, also known as `Nat.bertrand`, so the project needs no such hypothesis. The example shows only the shape.

**Example P0.4.29.** A hypothesis should be tested on small cases like any other statement. For $n = 10$ the postulate gives a prime in $(10, 20]$, and there are four of them: 11, 13, 17 and 19. For $n = 1$ it gives $p = 2$.

### What proved-mod means

A proof that borrows a published result is complete except for what it borrows, and the status says so. A node is `proved-mod` when its proof is clean and one of two things holds (spec 08.3):

1. The proof takes a named hypothesis.
2. The proof uses another node of the map that is not yet proved.

In both cases the result is proved "modulo" something: if the missing part holds, so does the result. The site and the handbook print the hypotheses under the result, each with its source, and name each unproved node that the proof uses (spec 14.3).

**Example P0.4.30.** The second case arises inside TAOCP itself. Suppose that the proof of a node in Section 1.2.10 uses an identity of Section 1.2.7, and that the identity is `stated` but not yet `proved`. Then the node of 1.2.10 is `proved-mod`, and its page names the identity of 1.2.7. When the identity becomes `proved`, the node of 1.2.10 becomes `proved` with no change to its own proof.

**Example P0.4.31.** The first case, a named hypothesis, is the one to expect in the analysis of algorithms. A K4 exercise asks for an asymptotic form, and its proof uses a transfer theorem from analytic combinatorics in a general form that Mathlib lacks. The node is `proved-mod`. Its page states the transfer theorem in words, cites its source, and links to the row of the table of black boxes (Chapter 6).

### How many hypotheses

Every hypothesis makes the results that use it conditional, so the project keeps the list short. Each hypothesis is a row of the table of black boxes, and each row is a task: somebody should prove it in Lean, ideally for Mathlib. The first rows to expect are analytic results used by the HM exercises (spec 09.2). Chapter 6 shows the table.
