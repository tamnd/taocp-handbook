---
title: Proofs by induction
sources: [Knu97]
reads_with: []
requires: [P1, P7.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Proofs by induction

### Statement

A run shows that a program works on one input; a theorem must hold for all of them, and for values built by constructors the tool that reaches all of them is induction. This section proves theorems about the programs of sections 1 and 2 in that way. The inductive types of section 1 have an induction principle, and the tactic `induction` uses it: it asks for one proof for each constructor, and the proof of a constructor with a smaller part may use the claim for that part. The section ends with a proof that the sum program of section 2 is correct.

**Definition P7.11.18 (induction on a natural number).** To prove `P n` for all `n : Nat`, prove `P 0` (the case `zero`) and prove `P (n + 1)` from `P n` (the case `succ`, with the hypothesis called `ih`). The tactic is `induction n with | zero => ... | succ n ih => ...`.

**Example P7.11.19.** The sum $0 + 1 + \dots + n$ satisfies $2 \cdot \mathrm{sumTo}(n) = n(n+1)$. For $n = 0$ both sides are $0$. For the step, $2\,\mathrm{sumTo}(n+1) = 2\,\mathrm{sumTo}(n) + 2(n+1) = n(n+1) + 2(n+1) = (n+1)(n+2)$. In Lean:

```lean
theorem sumTo_formula (n : Nat) : 2 * sumTo n = n * (n + 1) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [sumTo]
    rw [Nat.mul_add, ih]
    simp [Nat.mul_add, Nat.add_mul, Nat.mul_comm]
    omega
```

The step uses the equation of `sumTo` (`simp only [sumTo]`), the hypothesis `ih` (`rw [..., ih]`), and a normal form of the products. The last call of `omega` closes a linear goal. A proof that Lean accepts is a proof of the statement for every $n$. The reader of the handbook can also run `#eval (List.range 8).map (fun n => decide (2 * sumTo n = n * (n + 1)))` and see eight times `true`, which is a test and not a proof.

**Definition P7.11.20 (induction on a tree).** To prove `P t` for every tree `t`, prove `P leaf`, and prove `P (node l k r)` from `P l` and `P r`. The tactic `induction t with | leaf => ... | node l k r ihl ihr => ...` has the two hypotheses `ihl` and `ihr`.

**Example P7.11.21.** The insertion of one key adds one node. For `leaf`, the tree `insert leaf k` is `node leaf k leaf` of size $0 + 1 + 0 = 1$. For `node l m r`, the key goes to the left or to the right. In both cases one subtree grows by $1$ by the hypothesis, and the size of the whole tree grows by $1$.

```lean
theorem Tree.size_insert (t : Tree) (k : Nat) : (t.insert k).size = t.size + 1 := by
  induction t with
  | leaf => rfl
  | node l m r ihl ihr =>
    simp only [Tree.insert]
    split <;> simp [Tree.size, ihl, ihr] <;> omega
```

The tactic `split` makes two goals, one for each branch of the `if`. The call `<;>` applies the next tactic to both goals.

**Definition P7.11.22 (induction on a list).** To prove `P xs` for every list, prove `P []` and prove `P (x :: xs)` from `P xs`. When the claim talks about a fold with a start value that changes, the claim must hold for every start value. The tactic `induction xs generalizing t` keeps `t` free.

**Example P7.11.23.** Fold the insertion over a list `xs` into a tree `t`. The size grows by the length of the list. For `[]` nothing changes. For `x :: xs` the first insertion adds $1$ (the theorem above), and the claim for `xs` adds the length of `xs`.

```lean
theorem size_foldl_insert (xs : List Nat) (t : Tree) :
    (xs.foldl Tree.insert t).size = t.size + xs.length := by
  induction xs generalizing t with
  | nil => rfl
  | cons x xs ih => simp [List.foldl, ih, Tree.size_insert]; omega
```

With `t = leaf` and `xs = [5, 2, 8, 1]` the size is $0 + 4 = 4$, as the `#eval` of section 1 printed.

### The correctness of a loop

A loop may run any number of rounds, so a proof cannot follow them one by one; as in chapter 9, it finds a property that each round keeps. This property, the *invariant* `I`, is a property of states. If `I` holds before a round and the test holds, then `I` holds after the body. Then `I` holds when the loop stops, and the test is false.

**Theorem P7.11.24 (the loop rule for `exec`).** Let `I` be a property of states, `b` a test and `c` a command. Suppose that for every fuel `n` and all states `s`, `s'`, if `I s`, `b` is true in `s` and `c.exec n s = some s'`, then `I s'`. Then for every fuel `n` and all states `s`, `s'`, if `I s` and `(loop b c).exec n s = some s'`, then `I s'` and `b` is false in `s'`.

```lean
theorem loop_inv (I : St → Prop) (b : BExp) (c : Com)
    (hbody : ∀ n s s', I s → b.eval s = true → c.exec n s = some s' → I s') :
    ∀ n s s', I s → (Com.loop b c).exec n s = some s' → I s' ∧ b.eval s' = false := by
  intro n
  induction n with
  | zero => intro s s' _ h; simp [Com.exec] at h
  | succ n ih =>
    intro s s' hI h
    simp only [Com.exec] at h
    by_cases hb : b.eval s = true
    · simp only [hb, ite_true] at h
      cases hc : c.exec n s with
      | none => rw [hc] at h; simp at h
      | some s1 =>
        rw [hc] at h
        exact ih s1 s' (hbody n s s1 hI hb hc) h
    · simp only [hb] at h
      cases h
      exact ⟨hI, by simpa using hb⟩
```

The proof is an induction on the fuel, which bounds the number of rounds, and it has to be made for all `s` and `s'` at once, because the second run of the loop starts from a different state.

*Proof.* Induct on the fuel `n`, with the cases `zero` and `succ`. With fuel $0$ the loop returns `none`, so the hypothesis is false. With fuel $n + 1$ the loop first evaluates the test. If the test is false, the loop returns `s` itself, so `s' = s`, `I s'` is the hypothesis `hI` and the test is false. If the test is true, the body runs in `s` with fuel `n`. If it returns `none`, the whole loop returns `none`, which is not `some s'`. If it returns `some s1`, then `I s1` holds by `hbody`, and the loop runs again from `s1` with fuel `n`. The hypothesis `ih` gives the claim for that second run, which ends in `s'`. $\blacksquare$

The theorem is the loop rule of chapter 9, and it gives partial correctness: it says nothing when the loop does not stop, because then `exec` returns `none` for every fuel. The proof of termination is a different task, and chapter 10 treats it.

**Example P7.11.25 (the invariant of the sum program).** The loop rule needs an invariant, and for the sum program it is the formula of Example P7.11.19. At the head of the loop of `sumProg` with input $n$, three facts hold. First, $2s = i(i+1)$. Second, $0 \le i \le n$. Third, the variable `n` still has its input value. The first fact is true at the start ($i = s = 0$) and it is kept: after `i := i + 1` and `s := s + i` the new `s` is $s + (i+1)$ and the new `i` is $i + 1$, and $2(s + i + 1) = i(i+1) + 2(i+1) = (i+1)(i+2)$.

```lean
def SumInv (m : Int) (s : St) : Prop :=
  2 * s "s" = s "i" * (s "i" + 1) ∧ 0 ≤ s "i" ∧ s "i" ≤ m ∧ s "n" = m

def bodyCom : Com :=
  seq (assign "i" (add (var "i") (num 1))) (assign "s" (add (var "s") (var "i")))

theorem body_step (m : Int) (n : Nat) (s s' : St) (hI : SumInv m s) (hb : s "i" < m)
    (h : bodyCom.exec n s = some s') : SumInv m s' := by
  cases n with
  | zero => simp [Com.exec] at h
  | succ n =>
    cases n with
    | zero => simp [bodyCom, Com.exec] at h
    | succ n =>
      simp only [bodyCom, Com.exec, Option.bind_some, Option.some.injEq] at h
      subst h
      obtain ⟨h1, h2, h5, h3⟩ := hI
      simp [St.set, AExp.eval, SumInv]
      constructor
      · generalize s "i" = i at *
        generalize s "s" = t at *
        simp only [Int.mul_add, Int.add_mul, Int.mul_one, Int.one_mul] at *
        omega
      · simp [h3]
        omega
```

The body needs fuel $2$ at least, so the two first cases of fuel show that the run is `none`. The call `generalize` replaces the values of the variables by new names `i` and `t`, so that `omega` sees only numbers. The products of `i` with itself stay as they are, and they are the same on both sides of the equation, which is why the linear call of `omega` closes it.

**Theorem P7.11.26 (correctness of `sumProg`).** Let $n \ge 0$. If `sumProg` run from `start n` stops with the state `s'`, then $2 \cdot s'(\mathtt{s}) = n(n+1)$.

```lean
theorem exec_seq (n : Nat) (c d : Com) (s : St) :
    (seq c d).exec (n + 1) s = (c.exec n s).bind (d.exec n) := rfl

theorem exec_assign (n : Nat) (x : Var) (a : AExp) (s : St) :
    (assign x a).exec (n + 1) s = some (s.set x (a.eval s)) := rfl

theorem sumProg_correct (n : Int) (fuel : Nat) (s' : St) (h0 : 0 ≤ n)
    (h : sumProg.exec fuel (start n) = some s') :
    2 * s' "s" = n * (n + 1) := by
  match fuel, h with
  | 0, h => simp [Com.exec] at h
  | 1, h => simp [sumProg, Com.exec] at h
  | 2, h => simp [sumProg, Com.exec] at h
  | k + 3, h =>
    rw [sumProg, exec_seq, exec_assign, Option.bind_some, exec_seq, exec_assign,
      Option.bind_some] at h
    have key := loop_inv (SumInv n) (lt (var "i") (var "n")) bodyCom
      (fun m s s1 hI hb hc => body_step n m s s1 hI (by
        have := hI.2.2.2
        have hb' : s "i" < s "n" := of_decide_eq_true hb
        omega) hc) (k + 1) _ s'
      (by simp [St.set, start, AExp.eval, SumInv, h0]) h
    obtain ⟨⟨h1, _, h7, h4⟩, h2⟩ := key
    have h5 : ¬ s' "i" < n := by simpa [BExp.eval, AExp.eval, h4] using h2
    have h6 : s' "i" = n := by omega
    rw [h1, h6]
```

The idea is to run the two assignments, which establish the invariant, and then apply the loop rule; when the loop ends, the false test and the bound $i \le n$ force $i = n$.

*Proof.* With fuel $0$, $1$ or $2$ the program returns `none` before the loop, so the hypothesis is false. With fuel $k + 3$, the two assignments run and leave the state `i = 0`, `s = 0`, `n` unchanged. This state satisfies `SumInv n` because $0 = 0 \cdot 1$, $0 \le 0 \le n$ and `n` is `n`. The loop rule with the invariant `SumInv n` gives `SumInv n s'` and a false test in `s'`, that is $\neg (i < n)$. With $i \le n$ from the invariant this gives $i = n$. Then $2s = i(i+1) = n(n+1)$. $\blacksquare$

The theorem has the hypothesis $n \ge 0$. For $n = -3$ the loop does not run, and the program stops with $i = s = 0$, which gives $0$ on the left and $(-3)(-2) = 6$ on the right. Without the hypothesis the theorem is false, and the proof uses it at the start, to show $0 \le n$ in the invariant.

### Examples

A run shows the invariant at work. Take $n = 4$. The values of `(i, s)` at the head of the loop are $(0,0), (1,1), (2,3), (3,6), (4,10)$. The check $2s = i(i+1)$ gives $0 = 0$, $2 = 2$, $6 = 6$, $12 = 12$ and $20 = 20$. The last state has $i = n = 4$ and $2s = 20 = 4 \cdot 5$.

A test is not a proof. A test by `#eval` for $n = 0, \dots, 100$ of the claim of the theorem can pass, and it still proves nothing for $n = 101$. The proof by the loop rule covers all $n$ at once.

### Exercises

1. [10] Check the formula `sumTo_formula` for $n = 5$ by hand, and by `decide`.
2. [15] Prove that `Tree.toList (Tree.insert t k)` has length one more than `Tree.toList t`. Use Exercise 11.1-5 and the theorem `Tree.size_insert`.
3. [M20] The program `dbl` is `r := 0` followed by `while 0 < n do (n := n - 1; r := r + 2)`. State an invariant `DblInv m s` that gives $r = 2m$ at the end, and prove that the body keeps it.
4. [15] Show that `sumProg_correct` is false for $n = -3$ by a run.
5. [M20] Prove that a loop that stops has a false test: `(Com.loop b c).exec n s = some s'` implies `b.eval s' = false`. Use `loop_inv` with the invariant `True`.
6. [M25] Prove that more fuel does not change a result: if `c.exec n s = some s'` then `c.exec (n + 1) s = some s'`, for every command `c`.
7. [20] Prove `size_foldl_insert` again, but for the list `xs = [a, b]` only, by two uses of `Tree.size_insert`.
8. [15] Prove that `bodyCom.exec (k + 3) s` is a `some`, for every `k` and every state `s`.

### Lean

The proofs of this section use only the core library of Lean 4, and no declaration of the project `taocp-lean`. The loop rule here has a counterpart in the MIX logic of the project, `TAOCP.MIX.Triple.loop` in `TAOCP/MIX/Logic/Hoare.lean`: there the invariant has an index `k`, the variant is `k`, and the rule also gives the time of the loop. Chapter 12 reads it. The proofs of this section are complete: the blocks contain no `sorry`, and Lean accepted them.

### Notes and history

The method of the invariant is due to Floyd and Hoare, and chapter 9 gives its history. The proof of this section follows the shape of the proof of a loop in *Functional Programming in Lean* and in the semantics chapters of Apt, de Boer and Olderog, with an evaluator with fuel in place of a relation. A proof assistant forces the full list of side conditions: the hypothesis $n \ge 0$ and the fact that `n` does not change are easy to forget on paper.
