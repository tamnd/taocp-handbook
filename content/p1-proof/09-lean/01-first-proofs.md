---
title: First proofs in Lean
sources: [Vel19, LLM18]
reads_with: [Vel19:3.1, Vel19:3.2, LLM18:1.1]
requires: [P1.1, P1.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## First proofs in Lean

### Statement

A Lean proof is written in the shape of a theorem, and learning to read that shape is the first step. A theorem has the form
```text
theorem name (x : A) (h : P x) : Q x := by
  tactic
  tactic
```

The part before the colon lists the *hypotheses*, the part after it is the *statement*, and the lines after `by` are the *proof*. A proof is a list of *tactics*. Each tactic changes the *goal*, the statement that remains to be proved, or it closes the goal, and the proof is complete when no goal is left. A proposition `p : Prop` is a statement, and a proof of `p` is an object that the kernel checks. An implication `p → q` is proved by a function that turns a proof of `p` into a proof of `q`, and this is why the tactic that proves an implication is `intro`: it introduces the argument of that function.

Each tactic is one step of a proof in Chapter 3; the list gives the ones this chapter uses.

- `intro h` assumes the antecedent of an implication, or a variable of a `∀`, and names it `h`. Pattern syntax such as `intro ⟨hp, hq⟩` takes a conjunction apart.
- `exact t` closes the goal with the proof term `t`.
- `apply f` reduces a goal `q` to the goals for the hypotheses of `f : p → q`.
- `constructor` splits a goal `p ∧ q` or `p ↔ q` into two goals.
- `cases h with | inl hp => ... | inr hq => ...` splits a hypothesis `h : p ∨ q` into two cases. The same tactic takes a conjunction or an existence statement apart.
- `rcases h with ...` and `obtain ⟨x, hx⟩ := h` take apart a hypothesis `h : ∃ x, P x` and give the object `x` and the proof `hx`.
- `refine ⟨w, ?_⟩` proves an existence statement `∃ x, P x` with the witness `w`, and leaves the goal `P w`.
- `by_cases h : p` splits into the case where `p` holds and the case where it does not.
- `simp` rewrites with the simplification lemmas and closes easy goals.
- `omega` closes goals of linear arithmetic over the integers and the natural numbers, including `%` and `/` by a number.
- `decide` closes a goal by computing its truth value, when the goal is a statement about small numbers.
- `rfl`, `rw [h]`, `subst`, `have`, `show` and `exact absurd h h'` are the equality and bookkeeping tools.

The first three proofs are the smallest ones that use `intro`, `cases` and `exact`: the swap of a conjunction, the swap of a disjunction, and the contrapositive.

**Example P1.9.1 (conjunction, disjunction, implication).**
```lean
theorem and_swap' (p q : Prop) : p ∧ q → q ∧ p := by
  intro ⟨hp, hq⟩
  exact ⟨hq, hp⟩

theorem or_swap' (p q : Prop) : p ∨ q → q ∨ p := by
  intro h
  cases h with
  | inl hp => exact Or.inr hp
  | inr hq => exact Or.inl hq

theorem contra' (p q : Prop) : (p → q) → (¬q → ¬p) := by
  intro h hnq hp
  exact hnq (h hp)
```

The first proof assumes `p ∧ q`, takes it apart into `hp` and `hq`, and builds `q ∧ p` with the anonymous constructor `⟨hq, hp⟩`. The second proof has two cases, one for each side of the disjunction, and each case rebuilds the disjunction on the other side. The third proof assumes `p → q` as `h`, assumes `¬q` as `hnq`, and assumes `p` as `hp`. Three assumptions are possible because `¬p` means `p → False`, so after two uses of `intro` the goal is `False`, and `hnq (h hp)` reaches it. This is the proof by contrapositive of Chapter 3, step for step.

### Proof

When a tactic fails, or when the proof is lost, put the cursor after a tactic and read the state: the hypotheses above the line and the goal below it. A proof is the way from the state at the start to a state with no goal.

Some of the laws of logic cannot be proved by building a term from the hypotheses alone. The logic of Lean accepts a proof by cases on any statement `p`, with `by_cases h : p`, and the law of double negation; a proof that uses them is a classical proof. The De Morgan law $\lnot(p \land q) \to \lnot p \lor \lnot q$ needs them, and so does the proof by contradiction, which is `Classical.byContradiction`, whose argument is a proof of `False` from `¬p`. In Mathlib the tactic `by_contra` does the same.

The three theorems below are the De Morgan laws and double negation.

**Example P1.9.2 (De Morgan).**
```lean
theorem demorgan_or (p q : Prop) : ¬(p ∨ q) ↔ ¬p ∧ ¬q := by
  constructor
  · intro h
    exact ⟨fun hp => h (Or.inl hp), fun hq => h (Or.inr hq)⟩
  · intro ⟨hnp, hnq⟩ h
    cases h with
    | inl hp => exact hnp hp
    | inr hq => exact hnq hq

theorem demorgan_and (p q : Prop) : ¬(p ∧ q) → ¬p ∨ ¬q := by
  intro h
  by_cases hp : p
  · exact Or.inr (fun hq => h ⟨hp, hq⟩)
  · exact Or.inl hp

theorem dne (p : Prop) (h : ¬¬p) : p := Classical.byContradiction h
```

The first theorem is an equivalence, so `constructor` makes two goals, one for each direction. In the second direction the pattern `⟨hnp, hnq⟩` takes the conjunction apart and the next `intro h` assumes `p ∨ q`, so that the goal is `False`. The second theorem splits on `p` with `by_cases`: if `p` holds, then `q` must fail, since `p ∧ q` would contradict the hypothesis, and if `p` fails the left side of the conclusion holds. The third theorem is the law of double negation, and its proof is the proof by contradiction.

Quantifiers follow the same pattern. A statement `∀ n, P n` is a function that gives a proof of `P n` for each `n`, so a proof starts with `intro n`. A statement `∃ n, P n` is proved with a witness. The negation of a quantifier is exchanged as in Chapter 1.
```lean
example : ∃ n : Nat, n * n = 49 := ⟨7, by decide⟩

theorem not_exists' (P : Nat → Prop) : (¬∃ n, P n) ↔ ∀ n, ¬P n := by
  constructor
  · intro h n hn
    exact h ⟨n, hn⟩
  · intro h ⟨n, hn⟩
    exact h n hn
```

In the first line the witness is `7` and the proof of `7 * 7 = 49` is by `decide`. In the second theorem the first direction uses a hypothesis `h` that turns a witness into `False`, so a witness `n` with `hn` is fed to it, and the second direction takes the existence statement apart and applies the universal statement to its witness.

Arithmetic is where the machine saves the most work. The tactic `omega` proves the facts about divisibility and remainders that Chapter 3 proved by hand, and `decide` proves a fact about specific numbers by computation.
```lean
theorem sum_even (a b : Nat) (ha : ∃ k, a = 2 * k) (hb : ∃ k, b = 2 * k) :
    ∃ k, a + b = 2 * k := by
  obtain ⟨i, hi⟩ := ha
  obtain ⟨j, hj⟩ := hb
  exact ⟨i + j, by omega⟩

example (n : Nat) (h : n % 4 = 3) : n % 2 = 1 := by omega
example : 2 ^ 10 = 1024 := by decide
example : Nat.gcd 544 119 = 17 := by decide
example (x y : Nat) (h : x < y) : ¬ y ≤ x := by omega
```

The first theorem is the fact that the sum of two even numbers is even, with the definition of even as `∃ k, a = 2 * k`. The proof takes the two witnesses `i` and `j`, and gives `i + j` as a witness for the sum; the goal `a + b = 2 * (i + j)` follows from `hi` and `hj` by `omega`. The remaining lines are one-line facts: a remainder, a power, and the example of Chapter 5, `Nat.gcd 544 119 = 17`, which `decide` closes by computation.

### Examples

The tactic `omega` is limited to linear arithmetic: it does not multiply two variables. So a proof that the product of two odd numbers is odd must take the algebra apart by hand, as on paper: $(2i + 1)(2j + 1) = 2(2ij + i + j) + 1$.

**Example P1.9.3 (a product of odd numbers).**
```lean
theorem odd_mul (a b : Nat) (ha : ∃ k, a = 2 * k + 1) (hb : ∃ k, b = 2 * k + 1) :
    ∃ k, a * b = 2 * k + 1 := by
  obtain ⟨i, hi⟩ := ha
  obtain ⟨j, hj⟩ := hb
  refine ⟨2 * i * j + i + j, ?_⟩
  subst hi hj
  simp [Nat.mul_add, Nat.add_mul, Nat.mul_assoc]
  have h2 : i * (2 * j) = 2 * (i * j) := Nat.mul_left_comm i 2 j
  omega
```

The witness is `2 * i * j + i + j`, as on paper. The tactic `subst` replaces `a` and `b` by the formulas, `simp` expands the products, and `omega` finishes once it is given the one fact that `i * (2 * j) = 2 * (i * j)`, which `Nat.mul_left_comm` supplies.

A proof by cases can use as many cases as the problem has. On paper, Chapter 3 proved that a square leaves the remainder $0$ or $1$ on division by $4$ with two cases, $n$ even and $n$ odd. The Lean proof below uses four, one for each remainder of $n$, because the remainder is what the library lemma works with.

**Example P1.9.4 (the squares modulo 4).**
```lean
theorem sq_mod_four (n : Nat) : n * n % 4 = 0 ∨ n * n % 4 = 1 := by
  have h : n % 4 < 4 := Nat.mod_lt n (by decide)
  have e : n * n % 4 = (n % 4) * (n % 4) % 4 := Nat.mul_mod n n 4
  rw [e]
  generalize n % 4 = r at h
  rcases (by omega : r = 0 ∨ r = 1 ∨ r = 2 ∨ r = 3) with rfl | rfl | rfl | rfl <;> simp
```

The lemma `Nat.mul_mod` reduces the problem to the remainder `n % 4`, which has four values. The tactic `generalize` replaces `n % 4` by a variable `r` with `h : r < 4`, `omega` proves that `r` is one of $0, 1, 2, 3$, and `rcases` makes the four cases, each closed by `simp`.

**Example P1.9.5 (what the kernel rejects).** If one writes `exact hp` where `hq` is needed, Lean reports a type mismatch and shows the two statements. If a case of `cases` is missing, Lean reports an unsolved goal. These messages are the use of the tool: they point at the gap in the argument.

### Exercises

Exercises 1 to 6 are laws of logic from Chapter 3, each a few lines with `intro`, `exact` and `cases`. Exercises 7 and 10 ask which direction of an equivalence needs classical reasoning. Exercises 8 and 9 repeat the arithmetic of Examples P1.9.3 and P1.9.4 with other moduli.

1. [10] Prove `p ∧ q → p`.
2. [10] Prove `(p → q) → (q → r) → (p → r)`.
3. [12] Prove `p ∨ q → ¬p → q`.
4. [14] Prove `(¬p ∨ ¬q) → ¬(p ∧ q)`.
5. [14] Prove the distributive law `p ∧ (q ∨ r) ↔ (p ∧ q) ∨ (p ∧ r)`.
6. [15] Prove that, for a type `α` and predicates `p` and `q` on it, `(∀ x, p x ∧ q x) ↔ (∀ x, p x) ∧ (∀ x, q x)`.
7. [M18] Prove `(¬∀ n, P n) ↔ ∃ n, ¬P n` for a predicate `P` on `Nat`. Which direction needs classical reasoning?
8. [M20] Prove that the product of two numbers of the form `4 * k + 1` has this form.
9. [M22] Prove that `n * n % 3 = 0 ∨ n * n % 3 = 1` for all `n`.
10. [M25] Prove `(p → q) ↔ (¬q → ¬p)`, and say which direction needs classical reasoning.

### Lean

The core of Lean has the tactics of this section, and the library Mathlib adds many more. The ones used most are `by_contra` (proof by contradiction), `push_neg` (move a negation through quantifiers), `ring` (equalities of polynomials), `norm_num` (numerals), `linarith` and `nlinarith` (linear and some nonlinear inequalities), and `interval_cases` (a case for each value in a range). A file that uses them starts with `import Mathlib`; the statements of this chapter that use only the core need no import.

### Notes and history

The idea that a proof is a program, and a statement is a type, is the correspondence of Curry and Howard, from the 1930s to the 1960s, and it is the base of Lean, Coq and Agda. Lean was designed by Leonardo de Moura, and its fourth version, written with Sebastian Ullrich and in use since 2021, is the one of this chapter. The library Mathlib is the work of a large community. A formal proof does not replace a proof on paper, since the paper proof is the one that explains. It adds a check, and in a long argument the check is worth the cost.
