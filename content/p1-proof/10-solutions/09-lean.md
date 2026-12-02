---
title: Solutions to Chapter 9
sources: [Vel19, LLM18]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Solutions to Chapter 9: Proofs in Lean

The proofs below are in Lean 4 with its core library alone, no Mathlib. A block without output closes all its goals. A definition given in an earlier block is not repeated.

### Section 9.1: First proofs

**Exercise 9.1-1.** Break the pair with a pattern and return the first part.
```lean
theorem s1_1 (p q : Prop) : p ∧ q → p := by
  intro ⟨hp, _⟩
  exact hp
```

**Exercise 9.1-2.** Assume the three hypotheses in turn, and apply the second function to the result of the first.
```lean
theorem s1_2 (p q r : Prop) : (p → q) → (q → r) → (p → r) := by
  intro hpq hqr hp
  exact hqr (hpq hp)
```

**Exercise 9.1-3.** Split the disjunction. The left case contradicts `¬p` and the right case is the goal.
```lean
theorem s1_3 (p q : Prop) : p ∨ q → ¬p → q := by
  intro h hnp
  cases h with
  | inl hp => exact absurd hp hnp
  | inr hq => exact hq
```

**Exercise 9.1-4.** Assume the pair `p ∧ q`, then split the hypothesis. Each case refutes one half of the pair.
```lean
theorem s1_4 (p q : Prop) : (¬p ∨ ¬q) → ¬(p ∧ q) := by
  intro h ⟨hp, hq⟩
  cases h with
  | inl hnp => exact hnp hp
  | inr hnq => exact hnq hq
```

**Exercise 9.1-5.** Prove the two directions with `constructor`. Each direction splits a disjunction and rebuilds a pair or a sum.
```lean
theorem s1_5 (p q r : Prop) : p ∧ (q ∨ r) ↔ (p ∧ q) ∨ (p ∧ r) := by
  constructor
  · intro ⟨hp, h⟩
    cases h with
    | inl hq => exact Or.inl ⟨hp, hq⟩
    | inr hr => exact Or.inr ⟨hp, hr⟩
  · intro h
    cases h with
    | inl h => exact ⟨h.1, Or.inl h.2⟩
    | inr h => exact ⟨h.1, Or.inr h.2⟩
```

**Exercise 9.1-6.** The forward direction projects with `.1` and `.2` at each `x`. The backward direction builds the pair for the given `x`.
```lean
theorem s1_6 (α : Type) (p q : α → Prop) :
    (∀ x, p x ∧ q x) ↔ (∀ x, p x) ∧ (∀ x, q x) := by
  constructor
  · intro h
    exact ⟨fun x => (h x).1, fun x => (h x).2⟩
  · intro ⟨hp, hq⟩ x
    exact ⟨hp x, hq x⟩
```

**Exercise 9.1-7.** The direction from `∃ n, ¬P n` to `¬∀ n, P n` is constructive: the witness `n` and the claim `P n` give a contradiction. The direction from `¬∀ n, P n` to `∃ n, ¬P n` needs classical reasoning, here `Classical.byContradiction`. If no `n` with `¬P n` existed, each `P n` would hold by a second use of the same principle, which contradicts the hypothesis.
```lean
theorem s1_7 (P : Nat → Prop) : (¬∀ n, P n) ↔ ∃ n, ¬P n := by
  constructor
  · intro h
    apply Classical.byContradiction
    intro hne
    apply h
    intro n
    apply Classical.byContradiction
    intro hn
    exact hne ⟨n, hn⟩
  · intro ⟨n, hn⟩ h
    exact hn (h n)
```

**Exercise 9.1-8.** Expanding the product by hand gives the witness. Write the numbers as $4i + 1$ and $4j + 1$. Then $(4i+1)(4j+1) = 16ij + 4i + 4j + 1 = 4(4ij + i + j) + 1$, so the witness is `4 * i * j + i + j`. After the expansion, `omega` finishes, with the fact `i * (4 * j) = 4 * (i * j)` given as a hypothesis, since `omega` does not multiply two unknowns. For example, $5 \cdot 9 = 45 = 4 \cdot 11 + 1$.
```lean
theorem s1_8 (a b : Nat) (ha : ∃ k, a = 4 * k + 1) (hb : ∃ k, b = 4 * k + 1) :
    ∃ k, a * b = 4 * k + 1 := by
  obtain ⟨i, hi⟩ := ha
  obtain ⟨j, hj⟩ := hb
  refine ⟨4 * i * j + i + j, ?_⟩
  subst hi hj
  simp [Nat.mul_add, Nat.add_mul, Nat.mul_assoc]
  have h4 : i * (4 * j) = 4 * (i * j) := Nat.mul_left_comm i 4 j
  omega
```

**Exercise 9.1-9.** Reduce to the residue `r = n % 3` by `Nat.mul_mod`. Then `r` is one of $0, 1, 2$, and the squares $0, 1, 4$ have the residues $0, 1, 1$ modulo $3$.
```lean
theorem s1_9 (n : Nat) : n * n % 3 = 0 ∨ n * n % 3 = 1 := by
  have h : n % 3 < 3 := Nat.mod_lt n (by decide)
  have e : n * n % 3 = (n % 3) * (n % 3) % 3 := Nat.mul_mod n n 3
  rw [e]
  generalize n % 3 = r at h
  rcases (by omega : r = 0 ∨ r = 1 ∨ r = 2) with rfl | rfl | rfl <;> simp
```

**Exercise 9.1-10.** The forward direction is constructive: from `p → q`, `¬q` and `p`, the pair gives `q` and a contradiction. The backward direction needs classical reasoning, because from `¬q → ¬p` and `p` it must conclude `q` by refuting `¬q`.
```lean
theorem s1_10 (p q : Prop) : (p → q) ↔ (¬q → ¬p) := by
  constructor
  · intro h hnq hp
    exact hnq (h hp)
  · intro h hp
    apply Classical.byContradiction
    intro hnq
    exact h hnq hp
```

### Section 9.2: Induction in Lean

**Exercise 9.2-1.** The step has `double (k + 1) = double k + 2`, and the hypothesis `double k = 2 * k` finishes it with `omega`.
```lean
def double : Nat → Nat
  | 0 => 0
  | n + 1 => double n + 2

theorem s2_1 (n : Nat) : double n = 2 * n := by
  induction n with
  | zero => rfl
  | succ k ih => simp only [double, ih]; omega
```

**Exercise 9.2-2.** Induct on `n`. The step rewrites `m + (k + 1)` as `(m + k) + 1`, unfolds `pow2`, and uses the hypothesis with a reordering of factors.
```lean
def pow2 : Nat → Nat
  | 0 => 1
  | n + 1 => 2 * pow2 n

theorem s2_2 (m n : Nat) : pow2 (m + n) = pow2 m * pow2 n := by
  induction n with
  | zero => simp [pow2]
  | succ k ih =>
    show pow2 ((m + k) + 1) = pow2 m * pow2 (k + 1)
    simp only [pow2]
    rw [ih, Nat.mul_left_comm]
```

**Exercise 9.2-3.** The step has `pow2 (k + 1) = 2 * pow2 k` and the hypothesis `k < pow2 k`, which says $k + 1 \le \text{pow2}\ k$. Then $2\, \text{pow2}\ k \ge 2k + 2 > k + 1$, which `omega` sees.
```lean
theorem s2_3 (n : Nat) : n < pow2 n := by
  induction n with
  | zero => decide
  | succ k ih => simp only [pow2]; omega
```

**Exercise 9.2-4.** Strong induction on `n`. The four base cases $12, 13, 14, 15$ are $4 \cdot 3$, $4 \cdot 2 + 5$, $4 + 5 \cdot 2$ and $5 \cdot 3$. For $n \ge 16$, the number $n - 4 \ge 12$ is smaller, so it has the form $4a + 5b$, and $n = 4(a + 1) + 5b$.
```lean
theorem s2_4 (n : Nat) (h : 12 ≤ n) : ∃ a b, n = 4 * a + 5 * b := by
  induction n using Nat.strongRecOn with
  | _ n ih =>
    by_cases h1 : n = 12
    · exact ⟨3, 0, by omega⟩
    by_cases h2 : n = 13
    · exact ⟨2, 1, by omega⟩
    by_cases h3 : n = 14
    · exact ⟨1, 2, by omega⟩
    by_cases h4 : n = 15
    · exact ⟨0, 3, by omega⟩
    obtain ⟨a, b, hab⟩ := ih (n - 4) (by omega) (by omega)
    exact ⟨a + 1, b, by omega⟩
```

**Exercise 9.2-5.** The lemma `app_length` of the text is the key. The step of `rev` appends `[x]` to `rev xs`, which adds one to the length.
```lean
def app : List α → List α → List α
  | [], ys => ys
  | x :: xs, ys => x :: app xs ys

theorem app_length (xs ys : List α) : (app xs ys).length = xs.length + ys.length := by
  induction xs with
  | nil => simp [app]
  | cons x xs ih => simp [app, ih]; omega

def rev : List α → List α
  | [] => []
  | x :: xs => app (rev xs) [x]

theorem s2_5 (xs : List α) : (rev xs).length = xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp [rev, app_length, ih]
```

**Exercise 9.2-6.** The step has $n(n + 1) + 2(n + 1) = (n + 1)(n + 2)$, which `simp` expands and `omega` closes after the products are distributed.
```lean
def evenSum : Nat → Nat
  | 0 => 0
  | n + 1 => evenSum n + 2 * (n + 1)

theorem s2_6 (n : Nat) : evenSum n = n * (n + 1) := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [evenSum, ih]
    simp [Nat.add_mul, Nat.mul_add]
    omega
```

**Exercise 9.2-7.** The mirror swaps the two subtrees after mirroring them. In the node case the hypotheses for both subtrees turn the goal into a fact that `simp` closes. For the leaf count the sum is the same in either order, which `omega` knows.
```lean
inductive Tree where
  | leaf : Tree
  | node : Tree → Tree → Tree

def Tree.mirror : Tree → Tree
  | leaf => leaf
  | node l r => node r.mirror l.mirror

def Tree.leaves : Tree → Nat
  | leaf => 1
  | node l r => l.leaves + r.leaves

theorem s2_7 (t : Tree) : t.mirror.mirror = t := by
  induction t with
  | leaf => rfl
  | node l r ihl ihr => simp [Tree.mirror, ihl, ihr]

theorem s2_7b (t : Tree) : t.mirror.leaves = t.leaves := by
  induction t with
  | leaf => rfl
  | node l r ihl ihr => simp [Tree.mirror, Tree.leaves, ihl, ihr]; omega
```

**Exercise 9.2-8.** The statement `fib n ≤ 2 ^ n` alone does not give the step, since `fib (k + 2)` needs both `fib k` and `fib (k + 1)`. The pair form carries both. In the step, $F_{k+2} = F_k + F_{k+1} \le 2^k + 2^{k+1} \le 2^{k+2}$, with the powers of two written in terms of `2 ^ k` for `omega`.
```lean
def fib : Nat → Nat
  | 0 => 0
  | 1 => 1
  | n + 2 => fib n + fib (n + 1)

theorem s2_8 (n : Nat) : fib n ≤ 2 ^ n ∧ fib (n + 1) ≤ 2 ^ (n + 1) := by
  induction n with
  | zero => decide
  | succ k ih =>
    refine ⟨ih.2, ?_⟩
    show fib (k + 2) ≤ 2 ^ (k + 2)
    have h : fib (k + 2) = fib k + fib (k + 1) := rfl
    have hp : 2 ^ (k + 2) = 2 * 2 ^ (k + 1) := by rw [Nat.pow_succ, Nat.mul_comm]
    have hq : 2 ^ (k + 1) = 2 * 2 ^ k := by rw [Nat.pow_succ, Nat.mul_comm]
    omega
```

**Exercise 9.2-9.** Strong induction on the given witness `n`. If a smaller `k` has `P k`, the hypothesis `ih` gives the least element from `k`. If not, then `n` is the least, since a smaller `k` with `P k` would be a smaller witness.
```lean
theorem s2_9 (P : Nat → Prop) (h : ∃ n, P n) : ∃ m, P m ∧ ∀ k, P k → m ≤ k := by
  obtain ⟨n, hn⟩ := h
  induction n using Nat.strongRecOn with
  | _ n ih =>
    by_cases hs : ∃ k, k < n ∧ P k
    · obtain ⟨k, hk, hPk⟩ := hs
      exact ih k hk hPk
    · refine ⟨n, hn, ?_⟩
      intro k hk
      apply Classical.byContradiction
      intro hlt
      exact hs ⟨k, by omega, hk⟩
```

**Exercise 9.2-10.** Prove first that `app xs ys = xs ++ ys` by induction on `xs`. The second claim follows by induction on `xs`, with the first as a rewrite.
```lean
theorem app_eq (xs ys : List α) : app xs ys = xs ++ ys := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp [app, ih]

theorem s2_10 (xs : List α) : rev xs = xs.reverse := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp [rev, ih, app_eq]
```

### Section 9.3: Algorithms and invariants

In this section the loops are functions, and a proof about a loop is a proof by induction about the function. The blocks share definitions: `run` and `invariant_principle` first appear in Exercise 9.3-3, and Exercise 9.3-9 uses them.

**Exercise 9.3-1.** Two `#eval` commands run the loops and print `8` and `1024`. The first agrees with Chapter 5, where $\gcd(2024, 1024) = 8$ in five divisions, and the second with Chapter 8, where $2^{10} = 1024$.
```lean
def euclid (m n : Nat) : Nat :=
  if n = 0 then m else euclid n (m % n)
termination_by n
decreasing_by exact Nat.mod_lt _ (Nat.pos_of_ne_zero (by assumption))

def powLoop (r b e : Nat) : Nat :=
  if e = 0 then r
  else if e % 2 = 1 then powLoop (r * b) (b * b) (e / 2)
  else powLoop r (b * b) (e / 2)
termination_by e
decreasing_by all_goals omega

#eval euclid 2024 1024

#eval powLoop 1 2 10
```

**Exercise 9.3-2.** The variant is `r`, and it falls by `n` when `0 < n ≤ r`. For `n = 7` and `r = 100` the output is `(14, 2)`, since $100 = 14 \cdot 7 + 2$. The guard `0 < n` is needed for the termination proof: with `n = 0` the variant would not fall.
```lean
def divLoop (n q r : Nat) : Nat × Nat :=
  if 0 < n ∧ n ≤ r then divLoop n (q + 1) (r - n) else (q, r)
termination_by r
decreasing_by omega

#eval divLoop 7 0 100
```

The invariant of Chapter 8 is `n * q + r = m` and `r ≥ 0`. As a theorem about the function, with strong induction on `r`:
```lean
theorem s3_2 (n : Nat) (hn : 0 < n) (r : Nat) :
    ∀ q, n * (divLoop n q r).1 + (divLoop n q r).2 = n * q + r ∧ (divLoop n q r).2 < n := by
  induction r using Nat.strongRecOn with
  | _ r ih =>
    intro q
    rw [divLoop]
    by_cases h : 0 < n ∧ n ≤ r
    · simp only [h, and_self, ↓reduceIte]
      have := ih (r - n) (by omega) (q + 1)
      rw [Nat.mul_succ] at this
      omega
    · have hr : r < n := Classical.byContradiction fun hc => h ⟨hn, by omega⟩
      simp [h, hr]
```

**Exercise 9.3-3.** The first component of `sumStep` adds, and the second counts. The second component is `k + 1` after `k` steps by induction on `k`.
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

def sumStep (s : Nat × Nat) : Nat × Nat := (s.1 + s.2, s.2 + 1)

theorem s3_3 (k : Nat) : (run sumStep (0, 1) k).2 = k + 1 := by
  induction k with
  | zero => rfl
  | succ k ih => simp [run, sumStep, ih]
```

**Exercise 9.3-4.** The variant is `y`. In the odd case `y - 1 < y`, and in the even case `y / 2 < y`, both with `y > 0`. The proof is by strong induction on `y`, for all `z` and `x`. The odd case writes `y = t + 1` and the even case writes `y = 2 * t`.
```lean
def mulLoop (z x y : Nat) : Nat :=
  if y = 0 then z
  else if y % 2 = 1 then mulLoop (z + x) x (y - 1)
  else mulLoop z (2 * x) (y / 2)
termination_by y
decreasing_by all_goals omega

#eval mulLoop 0 37 25

theorem s3_4 (y : Nat) : ∀ z x, mulLoop z x y = z + x * y := by
  induction y using Nat.strongRecOn with
  | _ y ih =>
    intro z x
    rw [mulLoop]
    by_cases h : y = 0
    · simp [h]
    · by_cases ho : y % 2 = 1
      · simp only [h, ho, ↓reduceIte]
        rw [ih (y - 1) (by omega)]
        obtain ⟨t, rfl⟩ : ∃ t, y = t + 1 := ⟨y - 1, by omega⟩
        simp [Nat.mul_add]
        omega
      · simp only [h, ho, ↓reduceIte]
        rw [ih (y / 2) (by omega)]
        obtain ⟨t, rfl⟩ : ∃ t, y = 2 * t := ⟨y / 2, by omega⟩
        have h2 : 2 * t / 2 = t := by omega
        rw [h2]
        have e : 2 * x * t = x * (2 * t) := by rw [Nat.mul_assoc, Nat.mul_left_comm]
        omega
```

The evaluation prints `925`, which is $37 \cdot 25$.

**Exercise 9.3-5.** Both are one unfolding of the definition: `rw [euclid]` and then `simp` with the hypothesis `n ≠ 0` for the second.
```lean
theorem s3_5a (m : Nat) : euclid m 0 = m := by
  rw [euclid]; simp

theorem s3_5b (m n : Nat) (h : n ≠ 0) : euclid m n = euclid n (m % n) := by
  rw [euclid]; simp [h]
```

**Exercise 9.3-6.** Rewrite both gcds with `Nat.gcd_comm`, apply `Nat.gcd_rec`, and finish with `Nat.gcd_comm`. No hypothesis on `n` is needed, since the lemma holds for `n = 0` as well: both sides are then `m`.
```lean
theorem s3_6 (m n : Nat) : Nat.gcd n (m % n) = Nat.gcd m n := by
  rw [Nat.gcd_comm m n, Nat.gcd_rec n m]
  exact Nat.gcd_comm _ _
```

**Exercise 9.3-7.** The variant is `n - a`. When $(a + 1)^2 \le n$ it falls, because $a + 1 \le (a + 1)^2 \le n$ by `Nat.le_mul_self`. The theorem is by strong induction on the variant, with the invariant $a^2 \le n$ as the hypothesis. At the exit, the failed test gives $n < (a + 1)^2$.
```lean
def sqrtLoop (n a : Nat) : Nat :=
  if (a + 1) * (a + 1) ≤ n then sqrtLoop n (a + 1) else a
termination_by n - a
decreasing_by
  have : a + 1 ≤ (a + 1) * (a + 1) := Nat.le_mul_self _
  omega

#eval sqrtLoop 1000 0

theorem s3_7 (n : Nat) : ∀ a, a * a ≤ n → (sqrtLoop n a) * (sqrtLoop n a) ≤ n ∧ n < (sqrtLoop n a + 1) * (sqrtLoop n a + 1) := by
  intro a
  induction h : n - a using Nat.strongRecOn generalizing a with
  | _ d ih =>
    intro ha
    rw [sqrtLoop]
    by_cases hc : (a + 1) * (a + 1) ≤ n
    · simp only [hc, ↓reduceIte]
      have : a + 1 ≤ (a + 1) * (a + 1) := Nat.le_mul_self _
      exact ih (n - (a + 1)) (by omega) (a + 1) rfl hc
    · simp only [hc, ↓reduceIte]
      exact ⟨ha, by omega⟩
```

The evaluation prints `31`.

**Exercise 9.3-8.** The step doubles and adds one, and $2(2^k - 1) + 1 = 2^{k+1} - 1$. Stated without subtraction, the claim is `hanoi n + 1 = 2 ^ n`, and the step has `Nat.pow_succ` and `omega`.
```lean
def hanoi : Nat → Nat
  | 0 => 0
  | n + 1 => 2 * hanoi n + 1

theorem s3_8 (n : Nat) : hanoi n + 1 = 2 ^ n := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [hanoi]
    rw [Nat.pow_succ]
    omega
```

**Exercise 9.3-9.** The invariant is `Nat.gcd s.1 s.2 = Nat.gcd M N`. It holds at the start by `rfl`. In a step with `s.2 = 0` the state does not change. Otherwise the step is the key lemma of Chapter 5 again.
```lean
def eStep (s : Nat × Nat) : Nat × Nat := if s.2 = 0 then s else (s.2, s.1 % s.2)

theorem s3_9 (M N k : Nat) : Nat.gcd (run eStep (M, N) k).1 (run eStep (M, N) k).2 = Nat.gcd M N := by
  apply invariant_principle eStep (fun s => Nat.gcd s.1 s.2 = Nat.gcd M N) (M, N)
  · rfl
  · intro s hs
    by_cases h : s.2 = 0
    · simp [eStep, h] at *
      exact hs
    · simp only [eStep, h, ↓reduceIte]
      rw [← hs]
      rw [Nat.gcd_comm s.1 s.2, Nat.gcd_rec s.2 s.1]
      exact Nat.gcd_comm _ _
```

**Exercise 9.3-10.** Strong induction on `n`. If `n = 1` use the first hypothesis. Otherwise write `n = m + 1` with `m ≥ 1`, and the second hypothesis applies, with each `k ≤ m` covered by `ih`, since `k < n`.
```lean
theorem s3_10 (P : Nat → Prop) (ha : P 1)
    (hb : ∀ n, 1 ≤ n → (∀ k, 1 ≤ k → k ≤ n → P k) → P (n + 1)) : ∀ n, 1 ≤ n → P n := by
  intro n hn
  induction n using Nat.strongRecOn with
  | _ n ih =>
    by_cases h1 : n = 1
    · subst h1; exact ha
    · obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
      exact hb m (by omega) (fun k hk hkm => ih k (by omega) hk)
```
