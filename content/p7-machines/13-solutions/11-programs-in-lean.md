---
title: Solutions to Chapter 11
sources: [Knu97]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 11: Programs in Lean

The code below uses the definitions of the three sections of the chapter, and Lean 4 accepts each block.

### Section 11.1: Definitions in Lean

**Exercise 11.1-1.** The value is $0 + 1 + \dots + 7 = 28$. Lean prints `28`.

**Exercise 11.1-2.** The factorial is defined by two equations, $0! = 1$ and $(n+1)! = (n+1) \cdot n!$.

```lean
def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n
#eval fact 6          -- 720
```

The value is $6 \cdot 5 \cdot 4 \cdot 3 \cdot 2 \cdot 1 = 720$.

**Exercise 11.1-3.** A node is one higher than the higher of its two subtrees.

```lean
def Tree.height : Tree → Nat
  | .leaf => 0
  | .node l _ r => max l.height r.height + 1
#eval ([5, 2, 8, 1].foldl Tree.insert Tree.leaf).height    -- 3
```

The longest path is $5, 2, 1$, with three nodes, so the height is $3$.

**Exercise 11.1-4.** The call gives the rectangle with width $3 + 2 = 5$ and height $4 + 2 = 6$, which is `{ w := 5, h := 6 }`, with area $30$.

**Exercise 11.1-5.** Induct on the tree; the size is built by the same recursion as the list. For `leaf` both sides are $0$, and `rfl` closes the goal. For `node l k r` the list is `l.toList ++ [k] ++ r.toList`. Its length is the sum of the three lengths, which is $|l| + 1 + |r|$ by the two hypotheses, and this is the size.

```lean
theorem Tree.toList_length (t : Tree) : t.toList.length = t.size := by
  induction t with
  | leaf => rfl
  | node l k r ihl ihr => simp [Tree.toList, Tree.size, ihl, ihr]; omega
```

**Exercise 11.1-6.** Induct on `xs`, since the sum recurses on the first argument only. For `[]` both sides are `sumList ys`. For `x :: xs` the left side is `x + sumList (xs ++ ys)`, which is `x + (sumList xs + sumList ys)` by the hypothesis, and the right side is `(x + sumList xs) + sumList ys`. The two are equal by the associativity of the sum.

```lean
def sumList : List Nat → Nat
  | [] => 0
  | x :: xs => x + sumList xs

theorem sumList_append (xs ys : List Nat) :
    sumList (xs ++ ys) = sumList xs + sumList ys := by
  induction xs with
  | nil => simp [sumList]
  | cons x xs ih => simp [sumList, ih]; omega
```

**Exercise 11.1-7.** The call `bad (n + 1)` has an argument that is larger than `n`. Lean looks for a measure that gets smaller in each call. It finds none, and it prints the message "fail to show termination". A function that does not stop on some input could be used to prove `False`, so Lean refuses it.

### Section 11.2: The while language in Lean

**Exercise 11.2-1.** With $x = 5$ the value is $3 + 4 \cdot 5 = 23$.

**Exercise 11.2-2.** The program is `t := x; x := y; y := t`.

```lean
def swapProg : Com :=
  seq (assign "t" (var "x")) (seq (assign "x" (var "y")) (assign "y" (var "t")))
def st2 : St := fun v => if v = "x" then 3 else if v = "y" then 8 else 0
#eval (swapProg.exec 10 st2).map (fun s => (s "x", s "y"))    -- some (8, 3)
```

The run gives $t = 3$, then $x = 8$, then $y = 3$.

**Exercise 11.2-3.** Each round multiplies `r` by `n` and then decreases `n`, while $0 < n$.

```lean
def factProg : Com :=
  seq (assign "r" (num 1))
    (loop (lt (num 0) (var "n"))
      (seq (assign "r" (mul (var "r") (var "n"))) (assign "n" (sub (var "n") (num 1)))))
#eval (factProg.exec 20 (start 5)).map (fun s => s "r")    -- some 120
```

The values of `(r, n)` at the head of the loop are $(1,5), (5,4), (20,3), (60,2), (120,1), (120,0)$. The last value gives $r = 120 = 5!$.

**Exercise 11.2-4.** Search the fuels in order with `List.find?`; the first fuel that gives a `some` is the least.

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| least fuel | 2 | 4 | 5 | 6 | 7 | 8 |

```lean
def minF (c : Com) (s : St) : Option Nat :=
  (List.range 80).find? (fun f => (c.exec f s).isSome)
#eval (List.range 6).map fun k => minF factProg (start (Int.ofNat k))
```

For $n \ge 1$ the least fuel is $n + 3$. The outer `seq` uses $1$ unit. The loop has $n$ rounds, and its body is a `seq` of two assignments, which needs $2$ units in the last round. So the loop needs $n + 2$ units, and the whole program needs $n + 3$. For $n = 0$ no round runs, and the program needs $2$ units.

**Exercise 11.2-5.** The first equation of `Com.exec` has the pattern `0, _, _`, so the value is `none` for every `c`. Lean needs the cases on `c` to see the equation that applies.

```lean
theorem exec_zero (c : Com) (s : St) : c.exec 0 s = none := by
  cases c <;> rfl
```

**Exercise 11.2-6.** Test $x < y$: if it holds, `m := y`, and otherwise `m := x`.

```lean
def maxProg : Com :=
  ite (lt (var "x") (var "y")) (assign "m" (var "y")) (assign "m" (var "x"))
def st3 (x y : Int) : St := fun v => if v = "x" then x else if v = "y" then y else 0
#eval (maxProg.exec 5 (st3 2 7)).map (fun s => s "m")    -- some 7
#eval (maxProg.exec 5 (st3 9 4)).map (fun s => s "m")    -- some 9
```

For $(2, 7)$ the test $2 < 7$ is true and $m = 7$. For $(9, 4)$ it is false and $m = 9$.

**Exercise 11.2-7.** Unfold both sides. The equation of `seq` with fuel $n + 2$ gives `(skip.exec (n+1) s).bind (c.exec (n+1))`. The command `skip` with fuel $n + 1$ returns `some s`, and `Option.bind` of `some s` is `c.exec (n+1) s`. Lean sees this by computing, so `rfl` is a proof.

```lean
theorem seq_skip (n : Nat) (c : Com) (s : St) :
    (seq skip c).exec (n + 2) s = c.exec (n + 1) s := rfl
```

**Exercise 11.2-8.** Take the shape of the factorial program, with an addition in place of the product.

```lean
def dbl : Com :=
  seq (assign "r" (num 0))
    (loop (lt (num 0) (var "n"))
      (seq (assign "n" (sub (var "n") (num 1))) (assign "r" (add (var "r") (num 2)))))
#eval (dbl.exec 20 (start 5)).map (fun s => s "r")    -- some 10
```

The values of `(r, n)` at the head of the loop are $(0,5), (2,4), (4,3), (6,2), (8,1), (10,0)$. The result is $r = 10 = 2 \cdot 5$.

### Section 11.3: Proofs by induction

**Exercise 11.3-1.** By hand, $\mathrm{sumTo}(5) = 15$, so $2 \cdot 15 = 30 = 5 \cdot 6$. In Lean, `example : 2 * sumTo 5 = 5 * (5 + 1) := by decide` is accepted, because Lean computes both sides.

**Exercise 11.3-2.** Reduce to sizes. By Exercise 11.1-5 the length of `toList t` is `size t`, for each tree. So the length of `toList (insert t k)` is `size (insert t k)`, which is `size t + 1` by `Tree.size_insert`, and `size t` is the length of `toList t`.

```lean
theorem toList_insert_length (t : Tree) (k : Nat) :
    (t.insert k).toList.length = t.toList.length + 1 := by
  rw [Tree.toList_length, Tree.toList_length, Tree.size_insert]
```

**Exercise 11.3-3.** What has been added plus what remains is constant. Let $m$ be the input; the invariant is $r + 2n = 2m$ and $0 \le n$. At the start $r = 0$ and $n = m$, so $0 + 2m = 2m$. If $0 < n$ and the body runs, the new $n$ is $n - 1$ and the new $r$ is $r + 2$, and $(r + 2) + 2(n - 1) = r + 2n$. When the test $0 < n$ is false and $0 \le n$, then $n = 0$ and $r = 2m$. The body step in Lean:

```lean
def DblInv (m : Int) (s : St) : Prop := s "r" + 2 * s "n" = 2 * m ∧ 0 ≤ s "n"

theorem dbl_body (m : Int) (k : Nat) (s s' : St) (hI : DblInv m s) (hb : 0 < s "n")
    (h : (seq (assign "n" (sub (var "n") (num 1)))
          (assign "r" (add (var "r") (num 2)))).exec k s = some s') :
    DblInv m s' := by
  cases k with
  | zero => simp [Com.exec] at h
  | succ k =>
    cases k with
    | zero => simp [Com.exec] at h
    | succ k =>
      simp only [Com.exec, Option.bind_some, Option.some.injEq] at h
      subst h
      obtain ⟨h1, h2⟩ := hI
      simp [St.set, AExp.eval, DblInv]
      omega
```

The hypothesis `hb` gives $1 \le n$, which is what `omega` needs to show $0 \le n - 1$.

**Exercise 11.3-4.** The theorem needs $n \ge 0$, and a negative $n$ refutes it. For $n = -3$ the test of the loop is $i < n$, that is $0 < -3$, and it is false. The loop does not run, and the program stops with $i = s = 0$. The run `(sumProg.exec 100 (start (-3))).map (fun s => (s "i", s "s"))` gives `some (0, 0)`. The claim $2s = n(n+1)$ would say $0 = 6$, so it is false.

**Exercise 11.3-5.** Take the invariant `fun _ => True`; the loop rule then still gives the exit test. The hypothesis of the loop rule holds for it, because `True` holds after each body. The conclusion of the rule has the second part `b.eval s' = false`.

```lean
theorem loop_post (b : BExp) (c : Com) (n : Nat) (s s' : St)
    (h : (Com.loop b c).exec n s = some s') : b.eval s' = false :=
  (loop_inv (fun _ => True) b c (fun _ _ _ _ _ _ => trivial) n s s' trivial h).2
```

**Exercise 11.3-6.** Induct on the fuel `n`, for all `c`, `s` and `s'`, and then take cases on `c`. For `skip` and `assign` the result does not depend on the fuel. For the other commands the result of fuel `n + 1` is built from results with fuel `n`, and the hypothesis `ih` raises each of them to fuel `n + 1`.

```lean
theorem exec_zero' (c : Com) (s : St) : c.exec 0 s = none := by
  cases c <;> rfl

theorem exec_mono : ∀ (n : Nat) (c : Com) (s s' : St),
    c.exec n s = some s' → c.exec (n + 1) s = some s' := by
  intro n
  induction n with
  | zero => intro c s s' h; simp [exec_zero'] at h
  | succ n ih =>
    intro c s s' h
    cases c with
    | skip => exact h
    | assign x a => exact h
    | seq c d =>
      simp only [Com.exec] at h ⊢
      cases hc : c.exec n s with
      | none => rw [hc] at h; simp at h
      | some s1 =>
        rw [hc] at h
        rw [ih c s s1 hc]
        exact ih d s1 s' (by simpa using h)
    | ite b c d =>
      simp only [Com.exec] at h ⊢
      by_cases hb : b.eval s = true
      · simp only [hb, ite_true] at h ⊢; exact ih c s s' h
      · simp only [hb] at h ⊢; exact ih d s s' h
    | loop b c =>
      simp only [Com.exec] at h ⊢
      by_cases hb : b.eval s = true
      · simp only [hb, ite_true] at h ⊢
        cases hc : c.exec n s with
        | none => rw [hc] at h; simp at h
        | some s1 =>
          rw [hc] at h
          rw [ih c s s1 hc]
          exact ih _ s1 s' (by simpa using h)
      · simp only [hb] at h ⊢; exact h
```

The fuel zero case is vacuous by Exercise 11.2-5. The name `exec_zero'` is used here only to keep the block free of the name of Exercise 11.2-5.

**Exercise 11.3-7.** Each insertion adds one to the size. The fold over `[a, b]` is `insert (insert t a) b`. By `Tree.size_insert` the size of the outer tree is the size of the inner tree plus $1$, and the size of the inner tree is `t.size + 1`. So the size is `t.size + 2`, which is `t.size + [a, b].length`.

```lean
example (t : Tree) (a b : Nat) :
    ([a, b].foldl Tree.insert t).size = t.size + [a, b].length := by
  simp [List.foldl, Tree.size_insert]
```

**Exercise 11.3-8.** An assignment stops with any positive fuel. With fuel $k + 3$ the `seq` of `bodyCom` calls the first assignment with fuel $k + 2$ and the second with fuel $k + 2$. Both give a `some`, so the whole body gives a `some`. Lean computes it.

```lean
theorem body_some (k : Nat) (s : St) : ∃ s', bodyCom.exec (k + 3) s = some s' :=
  ⟨_, rfl⟩
```
