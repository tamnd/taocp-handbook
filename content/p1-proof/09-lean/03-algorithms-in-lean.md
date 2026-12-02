---
title: Algorithms and invariants in Lean
sources: [Vel19, LLM18]
reads_with: [LLM18:6.1, LLM18:6.2, Vel19:6.4]
requires: [P1.5, P1.8]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Algorithms and invariants in Lean

### Statement

Chapter 8 proved loops correct with an invariant and a variant, and both have a counterpart in Lean once the loop is written as a function. A loop that changes the variables $r, b, e$ and ends when $e = 0$ is a function whose arguments are the variables, and whose recursive call has the new values. Lean accepts such a function only if it ends, and it asks for the *variant* of Chapter 8: the clause `termination_by` names a quantity of the arguments, and the quantity must fall at each call. When Lean cannot prove the fall, the clause `decreasing_by` gives the proof.

Euclid's algorithm is the first case. The variant is `n`, and the fall is the fact `m % n < n` for `n > 0`, which is the lemma `Nat.mod_lt`.

**Example P1.9.10 (Algorithm 1.1E).**
```lean
def euclid (m n : Nat) : Nat :=
  if n = 0 then m else euclid n (m % n)
termination_by n
decreasing_by exact Nat.mod_lt _ (Nat.pos_of_ne_zero (by assumption))
```

The evaluation `#eval euclid 544 119` prints `17` and `#eval euclid 1147 851` prints `37`, the answers of Chapters 5 and 8. The tactic `decide` cannot prove `euclid 544 119 = 17`: a function defined by well-founded recursion, as every function with a variant is, does not reduce when `decide` evaluates the statement in the kernel. So `#eval`, which runs compiled code, is the tool for a test. (The library's `Nat.gcd` is computed by a routine built into the kernel, which is why `decide` closes the example of Section 1.)

A test is not a proof, and the theorem that follows says that the function computes the gcd of the library. The proof is the proof of Chapter 8: strong induction on the variant `n`, with the key lemma of Chapter 5, which is `Nat.gcd_rec` in core: `Nat.gcd_rec m n : Nat.gcd m n = Nat.gcd (n % m) m`.
```lean
theorem euclid_eq_gcd (n : Nat) : ∀ m, euclid m n = Nat.gcd m n := by
  induction n using Nat.strongRecOn with
  | _ n ih =>
    intro m
    by_cases h : n = 0
    · subst h
      simp [euclid]
    · rw [euclid]
      simp [h]
      rw [ih (m % n) (Nat.mod_lt _ (Nat.pos_of_ne_zero h)) n]
      rw [Nat.gcd_comm m n, Nat.gcd_rec n m]
      exact Nat.gcd_comm _ _
```

In the case `n = 0` the function returns `m`, and `Nat.gcd m 0 = m`. In the other case `rw [euclid]` unfolds one call, the simplifier removes the test, and the hypothesis `ih` applies to the smaller second argument `m % n`. The two last rewrites turn `gcd n (m % n)` into `gcd m n`, by `Nat.gcd_comm` and `Nat.gcd_rec`.

### Proof

The invariant principle of Chapter 8 can be stated in Lean once and for all, for any state and any step function, so that for each later loop only the initialization and the maintenance remain to be proved. The function `run step s0 k` is the state after `k` passes.
```lean
def run {S : Type} (step : S → S) (s0 : S) : Nat → S
  | 0 => s0
  | k + 1 => step (run step s0 k)

theorem invariant_principle {S : Type} (step : S → S) (I : S → Prop) (s0 : S)
    (init : I s0) (maint : ∀ s, I s → I (step s)) : ∀ k, I (run step s0 k) := by
  intro k
  induction k with
  | zero => exact init
  | succ k ih => exact maint _ ih
```

The theorem says that an invariant that holds at the start and is kept by a pass holds after each number of passes. The proof is the induction of Chapter 8: the base case is the initialization, and the step is the maintenance.

The sum loop of Exercise 1 of Section 8.1, which adds $1 + 2 + \cdots$, shows how the principle is used. Its state is `(s, i)`, its step is `sumStep`, and the invariant `2 * s + i = i * i` is kept by a pass.

**Example P1.9.11 (the sum loop).**
```lean
def sumStep (s : Nat × Nat) : Nat × Nat := (s.1 + s.2, s.2 + 1)

theorem sumLoop_inv (k : Nat) :
    2 * (run sumStep (0, 1) k).1 + (run sumStep (0, 1) k).2 = (run sumStep (0, 1) k).2 * (run sumStep (0, 1) k).2 := by
  apply invariant_principle sumStep (fun s => 2 * s.1 + s.2 = s.2 * s.2) (0, 1)
  · rfl
  · intro s hs
    simp only [sumStep] at *
    simp [Nat.add_mul, Nat.mul_add]
    omega
```

The proof applies the principle with the invariant written as a function. The first goal is the initialization, closed by `rfl`, since $2 \cdot 0 + 1 = 1 \cdot 1$. The second goal is the maintenance. After ten passes, `#eval run sumStep (0, 1) 10` prints `(55, 11)`, and the invariant gives $2 \cdot 55 + 11 = 121 = 11^2$.

The power loop of Chapter 8 becomes a function with an accumulator `r`, the form in which a loop is naturally written in Lean. Its variant is `e`, and the fall is the fact `e / 2 < e` for `e > 0`, which `omega` proves.
```lean
def powLoop (r b e : Nat) : Nat :=
  if e = 0 then r
  else if e % 2 = 1 then powLoop (r * b) (b * b) (e / 2)
  else powLoop r (b * b) (e / 2)
termination_by e
decreasing_by all_goals omega

theorem sq_pow (b k : Nat) : (b * b) ^ k = b ^ (2 * k) := by
  rw [Nat.pow_mul, Nat.pow_two]

theorem powLoop_correct (e : Nat) : ∀ r b, powLoop r b e = r * b ^ e := by
  induction e using Nat.strongRecOn with
  | _ e ih =>
    intro r b
    by_cases h : e = 0
    · subst h; simp [powLoop]
    · obtain ⟨k, hk⟩ : ∃ k, e / 2 = k := ⟨_, rfl⟩
      have hlt : k < e := by omega
      rw [powLoop]
      by_cases hodd : e % 2 = 1
      · have he : e = 2 * k + 1 := by omega
        have hp : b ^ e = b * (b * b) ^ k := by
          rw [sq_pow, he, Nat.pow_succ, Nat.mul_comm]
        simp [h, hodd, hk, ih k hlt, hp, Nat.mul_assoc]
      · have he : e = 2 * k := by omega
        have hp : b ^ e = (b * b) ^ k := by
          rw [sq_pow, he]
        simp [h, hodd, hk, ih k hlt, hp]
```

The theorem is the invariant $r\, b^e = x^n$ of Chapter 8, stated for the function in place of a loop: the value of the function from the state `(r, b, e)` is `r * b ^ e`. The proof is by strong induction on `e`, because the recursive call has `e / 2`. It carries out the checks of Chapter 8. The case `e = 0` is the use at exit. The two other cases are the maintenance, for odd and for even `e`, and in each the lemma `sq_pow` rewrites `(b * b) ^ k` as `b ^ (2 * k)`. The command `#eval powLoop 1 3 13` prints `1594323`.

### Examples

**Example P1.9.12 (reading the project's file for Algorithm 1.1E).** The project is a Lean library for TAOCP. Its file for Section 1.1 states Algorithm 1.1E in the form of the book, with the steps E1, E2, E3, as the method `TAOCP.S1_1.E.method`. It proves `TAOCP.S1_1.E.terminates` (the algorithm stops for all positive inputs), `TAOCP.S1_1.E.correct` (the output is `Nat.gcd m n`) and `TAOCP.S1_1.E.count_E1` (step E1 runs `euclidSteps m n` times). The bound `TAOCP.S1_1.E.euclidSteps_le` says that this number is at most `n`, which is the variant argument of Chapter 8. Its proof by strong induction on `n` has the same shape as the proof of `euclid_eq_gcd` above, with `Nat.mod_lt` giving the fall of the variant.

**Example P1.9.13 (reading the project's file for Section 1.2.1).** The file for Section 1.2.1 states the extended algorithm with the steps E1 to E4, and a label `done` for the end. It defines the predicate `AlgInv m n`, which gives one clause for each label. These clauses are the numbered assertions of Chapter 8. It proves `algInv_step`, which says that a step takes a state that satisfies the assertions to a state that satisfies them (the step condition of the method of assertions), and `inductiveAssertions`, the induction on the number of steps (the invariant principle). It defines a variant `phi`, with the theorem `phi_step_lt` that it falls at each step that is not at E1 or at the end, and the theorem `halts_of_algInv`, which says that the algorithm stops from every state that satisfies the assertions. The two final theorems are `algorithmE_halts`, the termination for every input with `n > 0`, and `algorithmE_correct`, which says that at the end `d = gcd(m, n)` and `am + bn = d`. All these names are in the namespace `TAOCP.S1_2_1`. The four pieces of the proof of Chapter 8, the invariant principle, the assertions, the variant and the conclusion, each have a theorem in the file.

The demand for a variant cuts both ways: Lean refuses a loop that never ends, and also a loop whose end nobody can prove.

**Example P1.9.14 (a function that Lean rejects).** The function `def bad (n : Nat) : Nat := bad (n + 1)` is refused: Lean reports that it cannot show that the recursion ends. The refusal is correct, since the loop never stops. The same message appears for the Collatz process, for which no variant is known, unless the definition is given a bound on the number of passes.

### Exercises

Exercises 1 and 2 run and define loops, and compare their output with the numbers of Chapters 5 and 8. Exercises 3 and 5 prove small facts about the functions of the text, and Exercise 6 is the key lemma of Chapter 5 in Lean. Exercises 4, 7 and 8 define and prove two loops of Chapter 8 and a recurrence, and Exercises 9 and 10 apply the invariant principle to Euclid's algorithm on pairs and prove the principle of induction of TAOCP.

1. [10] Evaluate `euclid 2024 1024` and `powLoop 1 2 10` with `#eval`, and compare with Chapters 5 and 8.
2. [12] Define `divLoop n q r` that subtracts `n` from `r` while `0 < n` and `n ≤ r`, and adds one to `q`, with `termination_by r`, and evaluate `divLoop 7 0 100`.
3. [14] Prove that `(run sumStep (0, 1) k).2 = k + 1`.
4. [14] Define the multiplication by doubling `mulLoop z x y` of Chapter 8 and prove `mulLoop z x y = z + x * y`.
5. [15] Prove `euclid m 0 = m` and, for `n ≠ 0`, `euclid m n = euclid n (m % n)`.
6. [M18] Prove the key lemma of Chapter 5 in the form `Nat.gcd n (m % n) = Nat.gcd m n`, using `Nat.gcd_rec`.
7. [M20] Define the loop for the integer square root, with the variant `n - a`, and prove that `a * a ≤ n` implies `r * r ≤ n < (r + 1) * (r + 1)` for the result `r`.
8. [M22] Define `hanoi : Nat → Nat` by `hanoi 0 = 0` and `hanoi (n + 1) = 2 * hanoi n + 1`, and prove `hanoi n + 1 = 2 ^ n`.
9. [M25] Define the state step `eStep` of Euclid's algorithm on pairs, and prove with the invariant principle that `gcd` of the pair is the same after each number of steps.
10. [M25] Prove the principle of induction of TAOCP in the form of the project: if `P 1` and for each `n ≥ 1` the truths of `P 1` to `P n` give `P (n + 1)`, then `P n` for all `n ≥ 1`. Use strong induction.

### Lean

The proofs of this section use `Nat.gcd`, `Nat.gcd_rec`, `Nat.gcd_comm`, `Nat.mod_lt`, `Nat.pos_of_ne_zero` and `Nat.strongRecOn`, all in the core library, together with the clauses `termination_by` and `decreasing_by`. The lemma `Nat.gcd_eq_gcd_ab` of Mathlib gives the identity of Bezout of Chapter 5, and the project's extended algorithm proves it from the algorithm itself.

### Notes and history

McCarthy and Painter proved a small compiler correct by hand in 1967, and in 1972 Milner and Weyhrauch checked that proof by machine in the system LCF. Such proofs are now routine in the systems Coq, Isabelle and Lean. The project of this book reads TAOCP itself as a specification: it gives each section of TAOCP a Lean file that states the algorithms and theorems of the section. The volume P1 ends here, at the point where the reader can read these files. The next volumes of the guide use the same tools for the sums, the recurrences and the counting of the first volume of TAOCP.
