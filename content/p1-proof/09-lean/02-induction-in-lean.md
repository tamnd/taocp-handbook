---
title: Induction in Lean
sources: [Vel19, LLM18]
reads_with: [Vel19:6.1, Vel19:6.3, LLM18:5.1, LLM18:6.1]
requires: [P1.4, P1.5, P1.6]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Induction in Lean

### Statement

Induction needs something to induct on, and in Lean that something is a recursive definition. A function on the natural numbers is defined by cases on the form of the argument, as in Chapter 6: the two cases are `0` and `n + 1`, and the recursive call is on `n`. Lean accepts the definition because the argument gets smaller, and in a proof it uses the same equations to unfold the definition.
```lean
def sumTo : Nat → Nat
  | 0 => 0
  | n + 1 => sumTo n + (n + 1)
```

The tactic `induction n with` is the principle of Chapter 4. It makes two goals: the base case `zero` and the step `succ k ih`, in which `ih` is the induction hypothesis for `k` and the goal is the statement for `k + 1`.

The first theorem says that twice the sum of the first $n$ numbers is $n(n+1)$. The proof follows Chapter 4: the base case holds by computation, and the step unfolds `sumTo`, uses the hypothesis and finishes with arithmetic.

**Example P1.9.6 (the sum of the first $n$ numbers).**
```lean
theorem sumTo_formula (n : Nat) : 2 * sumTo n = n * (n + 1) := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [sumTo]
    rw [Nat.mul_add, ih]
    simp [Nat.mul_add, Nat.add_mul, Nat.mul_comm]
    omega
```

After `simp only [sumTo]` the goal mentions `sumTo k + (k + 1)`. The rewrite with `Nat.mul_add` and `ih` replaces `2 * sumTo k` by `k * (k + 1)`. The last lines expand the products, and `omega` treats `k * k` as an unknown number and finishes the linear part.

**Example P1.9.7 (the sum of the odd numbers).** The sum of the first $n$ odd numbers is $n^2$ (Chapter 4).
```lean
def oddSum : Nat → Nat
  | 0 => 0
  | n + 1 => oddSum n + (2 * n + 1)

theorem oddSum_sq (n : Nat) : oddSum n = n * n := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [oddSum, ih]
    simp [Nat.add_mul, Nat.mul_add]
    omega
```

### Proof

Plain induction gives the hypothesis only for the number just before; strong induction gives it for all smaller numbers, which a proof needs when the step goes back by more than one. In Lean it is `induction n using Nat.strongRecOn with | _ n ih => ...`, where `ih : ∀ m, m < n → P m`. In Mathlib the same principle is called `Nat.strong_induction_on`, and that is the name the project's files use.

The postage proof of Chapter 5 is the standard example. For stamps of $3$ and $5$, every amount $n \ge 8$ has the form $3a + 5b$. The proof has three base cases, $8$, $9$ and $10$, and a step that goes back by $3$, which lands on an amount that is at least $8$ and smaller than $n$.
```lean
theorem stamps (n : Nat) (h : 8 ≤ n) : ∃ a b, n = 3 * a + 5 * b := by
  induction n using Nat.strongRecOn with
  | _ n ih =>
    by_cases h8 : n = 8
    · exact ⟨1, 1, by omega⟩
    by_cases h9 : n = 9
    · exact ⟨3, 0, by omega⟩
    by_cases h10 : n = 10
    · exact ⟨0, 2, by omega⟩
    obtain ⟨a, b, hab⟩ := ih (n - 3) (by omega) (by omega)
    exact ⟨a + 1, b, by omega⟩
```

The proof uses `by_cases` for the three base cases $8, 9, 10$, and gives the witnesses `(1, 1)`, `(3, 0)` and `(0, 2)`. In the other case, `n - 3 ≥ 8` and `n - 3 < n`, so the hypothesis `ih` gives `a` and `b` for `n - 3`, and `omega` closes the goal for `n` with `a + 1` and `b`. The two `by omega` after `ih (n - 3)` prove the two side conditions `n - 3 < n` and `8 ≤ n - 3`.

Lists and trees are not numbers, and for them the right form is structural induction: for a recursive type, `induction` makes one goal for each constructor, and the goal for a constructor with recursive arguments has a hypothesis for each. Lists have the constructors `nil` and `cons`. The functions of Chapter 6 are defined in the same way, and the definitions below are written out so that the proofs are the ones of Chapter 6, although the standard library has `List.append` and `List.reverse`.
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
```

The theorem `app_length` says that the length of an append is the sum of the lengths. The laws of the reverse are proved by the same method, and they have to be proved in an order: the facts about `app` first, then the reverse of an append, and last the reverse of a reverse.
```lean
theorem app_nil (xs : List α) : app xs [] = xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp [app, ih]

theorem app_assoc (xs ys zs : List α) : app (app xs ys) zs = app xs (app ys zs) := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp [app, ih]

theorem rev_app (xs ys : List α) : rev (app xs ys) = app (rev ys) (rev xs) := by
  induction xs with
  | nil => simp [app, rev, app_nil]
  | cons x xs ih => simp [app, rev, ih, app_assoc]

theorem rev_rev (xs : List α) : rev (rev xs) = xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp [rev, rev_app, ih, app]
```

In the proof of `rev_app` the base case is `rev (app [] ys) = app (rev ys) (rev [])`, which needs `app_nil` because `rev []` is `[]`. The step uses the hypothesis for `xs` and the associativity of `app`. The final theorem `rev_rev` follows from `rev_app`. This is the order of Chapter 6: the lemmas first, then the theorem.

A recursive type that is not in the library is declared with `inductive`, and the same tactic proves its theorems. The binary trees below have the fact of Chapter 6 that a tree has one more leaf than it has nodes.
```lean
inductive Tree where
  | leaf : Tree
  | node : Tree → Tree → Tree

def Tree.size : Tree → Nat
  | leaf => 0
  | node l r => l.size + r.size + 1

def Tree.leaves : Tree → Nat
  | leaf => 1
  | node l r => l.leaves + r.leaves

theorem leaves_size (t : Tree) : t.leaves = t.size + 1 := by
  induction t with
  | leaf => rfl
  | node l r ihl ihr => simp [Tree.leaves, Tree.size, ihl, ihr]; omega
```

The induction has the base case `leaf`, where `1 = 0 + 1`, and the case `node l r` with two hypotheses `ihl` and `ihr`, one for each subtree.

### Examples

The first example is a failure, and it explains why `rev_app` is stated at all.

**Example P1.9.8 (the choice of the induction).** The proof of `rev_rev` could not start by induction on `xs` alone with `rev (rev xs) = xs` as the statement and no lemma, since the step needs `rev (app (rev xs) [x])`, which is the reverse of an append. The lemma `rev_app`, the law of Chapter 6 for the reverse of an append, is the more general statement that makes the step work. In Lean the failure appears as a goal that no `simp` closes, and the cure is to state the lemma that the goal asks for.

**Example P1.9.9 (the principle from the project).** The project's file for Section 1.2.1 proves the principle of induction in the form of TAOCP. If $P(1)$ holds, and for every $n \ge 1$ the truth of $P(1), \dots, P(n)$ gives $P(n + 1)$, then $P(n)$ holds for all $n \ge 1$. The theorem is `TAOCP.S1_2_1.principleOfInduction`, and its proof is by strong induction, as in Exercise 10 of Section 3.

### Exercises

Exercises 1 to 3 define a function on the natural numbers and prove one property of it, in the manner of `sumTo`. Exercise 4 is a strong induction like the postage proof, and Exercise 5 is a structural induction on lists. Exercises 6 to 8 go further: a sum formula, binary trees, and the Fibonacci numbers, where a pair of statements is proved together. Exercises 9 and 10 reach the well-ordering principle and the agreement of the text's definitions with the library's.

1. [10] Define `double : Nat → Nat` by `double 0 = 0` and `double (n + 1) = double n + 2`, and prove `double n = 2 * n`.
2. [12] Define `pow2 : Nat → Nat` by `pow2 0 = 1` and `pow2 (n + 1) = 2 * pow2 n`, and prove `pow2 (m + n) = pow2 m * pow2 n`.
3. [14] Prove `n < pow2 n` for all `n`.
4. [14] Prove that every `n ≥ 12` has the form `4 * a + 5 * b`.
5. [15] Prove that `(rev xs).length = xs.length` for the `rev` of the text.
6. [M18] Define `evenSum` with `evenSum 0 = 0` and `evenSum (n + 1) = evenSum n + 2 * (n + 1)`, and prove `evenSum n = n * (n + 1)`.
7. [M20] Define the mirror of a binary tree and prove that the mirror of the mirror is the tree, and that the mirror has the same number of leaves.
8. [M22] Define the Fibonacci numbers `fib` by `fib 0 = 0`, `fib 1 = 1` and `fib (n + 2) = fib n + fib (n + 1)`, and prove `fib n ≤ 2 ^ n`. Hint: prove the pair `fib n ≤ 2 ^ n ∧ fib (n + 1) ≤ 2 ^ (n + 1)` by ordinary induction.
9. [M25] Prove the well-ordering principle: if `P` holds for some natural number, there is a least `m` with `P m`.
10. [M25] Prove that the `app` of the text agrees with the list append `++` of the library, and that `rev xs = xs.reverse`.

### Lean

The proofs of this section use the core lemmas `Nat.mul_add`, `Nat.add_mul`, `Nat.mul_comm`, `Nat.mul_left_comm` and `Nat.pow_succ`, the tactics `induction`, `simp`, `omega` and `by_cases`, and `Nat.strongRecOn`, which is in core (Mathlib also has `Nat.strong_induction_on`). For sums over a range, Mathlib has the notation `∑ i ∈ Finset.range n, f i` and the lemma `Finset.sum_range_succ`, with which the proof of the formula for $\sum i$ is shorter than the one for `sumTo`, since no definition has to be written.

### Notes and history

The tactic `induction` is the tactic form of the recursor that Lean generates for every inductive type. The recursor is the rule of structural induction of Chapter 6, and the kernel checks each use. The theorems of this section are small, and they are the ones that every library has. The library of the project goes further, to the theorems of TAOCP Section 1.2, and the next section reads a part of it.
