---
title: The while language in Lean
sources: [Knu97]
reads_with: []
requires: [P1, P7.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The while language in Lean

### Statement

To prove a program correct, a program must be a value that a theorem can talk about. This section therefore writes a small imperative language as an inductive type and gives it an evaluator. The language has the shape that chapter 8 describes: integer expressions, tests, assignment, sequence, a conditional and a loop. The section defines its own copy, so that it runs without the other chapter.

**Definition P7.11.9 (state).** A *state* maps each variable name to an integer. In Lean, `abbrev Var := String` and `abbrev St := Var → Int`. The state `s.set x v` is the state `s` with the value of `x` changed to `v`. All other variables keep their value.

**Example P7.11.10.** Let `s0` be the state in which `n` is $6$ and every other variable is $0$. Then `s0.set "i" 4` has `i` equal to $4$, `n` equal to $6$ and `s` equal to $0$. A second `set` of `i` replaces the first value.

```lean
abbrev Var := String
abbrev St := Var → Int

def St.set (s : St) (x : Var) (v : Int) : St :=
  fun y => if y = x then v else s y

theorem St.set_same (s : St) (x : Var) (v : Int) : (s.set x v) x = v := by
  simp [St.set]

theorem St.set_other (s : St) {x y : Var} (v : Int) (h : y ≠ x) :
    (s.set x v) y = s y := by
  simp [St.set, h]
```

The first theorem says that a variable that was just set has the new value, and the second says that the other variables do not change. Every later proof uses these two facts about assignment; `simp` proves both once the definition is unfolded.

**Definition P7.11.11 (syntax).** The *expressions* `AExp` are the numbers `num`, the variables `var`, and the sum, difference and product of two expressions. The *tests* `BExp` are `lt` (less than), `eq` (equal) and `not`. The *commands* `Com` are `skip`, `assign x a`, `seq c d` (first `c`, then `d`), `ite b c d` (if `b` then `c` else `d`) and `loop b c` (while `b` do `c`).

**Example P7.11.12.** The command `assign "x" (add (var "x") (num 1))` is the text `x := x + 1`. The command `loop (lt (num 0) (var "n")) (assign "n" (sub (var "n") (num 1)))` is the text `while 0 < n do n := n - 1`.

```lean
inductive AExp where
  | num : Int → AExp
  | var : Var → AExp
  | add : AExp → AExp → AExp
  | sub : AExp → AExp → AExp
  | mul : AExp → AExp → AExp

inductive BExp where
  | lt : AExp → AExp → BExp
  | eq : AExp → AExp → BExp
  | not : BExp → BExp

inductive Com where
  | skip : Com
  | assign : Var → AExp → Com
  | seq : Com → Com → Com
  | ite : BExp → Com → Com → Com
  | loop : BExp → Com → Com
```

The language uses the word `loop` and not `while`, because `while` is a keyword of Lean.

Expressions and tests have no side effects, so their evaluation is a plain recursion.

**Definition P7.11.13 (evaluation of expressions).** The value of an expression in a state is defined by recursion on the expression. A number is its own value, a variable has the value that the state gives, and an operation applies the operation to the values of the two parts. A test is evaluated in the same way and gives a `Bool`.

**Example P7.11.14.** In the state with `x` equal to $5$, the expression $3 + 4 \cdot x$ has the value $3 + 20 = 23$. The test $x < 3$ is false in the same state.

```lean
def AExp.eval (s : St) : AExp → Int
  | .num n => n
  | .var x => s x
  | .add a b => a.eval s + b.eval s
  | .sub a b => a.eval s - b.eval s
  | .mul a b => a.eval s * b.eval s

def BExp.eval (s : St) : BExp → Bool
  | .lt a b => decide (a.eval s < b.eval s)
  | .eq a b => decide (a.eval s = b.eval s)
  | .not b => !(b.eval s)
```

A loop may fail to stop, but a function of Lean must stop, so commands cannot simply be run by a recursive function. The remedy is to hand the function a budget.

**Definition P7.11.15 (execution with fuel).** The function `Com.exec n c s` takes a number `n` of *fuel*. It returns `some s'` when the command `c` run in the state `s` stops with the state `s'` after using at most `n` units of fuel, and `none` when the fuel is not enough. Each command except `skip` and `assign` passes `n - 1` to its parts. With no fuel, every command gives `none`.

**Example P7.11.16.** The command `skip` with fuel $1$ returns the state it got. The command `skip` with fuel $0$ returns `none`, and so does every other command with fuel $0$.

```lean
def Com.exec : Nat → Com → St → Option St
  | 0, _, _ => none
  | _ + 1, .skip, s => some s
  | _ + 1, .assign x a, s => some (s.set x (a.eval s))
  | n + 1, .seq c d, s => (c.exec n s).bind (d.exec n)
  | n + 1, .ite b c d, s => if b.eval s then c.exec n s else d.exec n s
  | n + 1, .loop b c, s =>
      if b.eval s then (c.exec n s).bind ((Com.loop b c).exec n) else some s
```

The function `Option.bind` passes on a `none` and applies the next function to a `some`. So a `seq` that fails in its first part fails as a whole. The loop equation is the rule "test, run the body, then run the loop again", with one unit of fuel for each round. A loop of $k$ rounds needs about $k$ units of fuel more than its body does.

**Example P7.11.17 (the sum program).** The program below computes $0 + 1 + \dots + n$ in the variable `s`. Run on $n = 6$ with fuel $100$ it ends with `i` equal to $6$ and `s` equal to $21$. With fuel $5$ it returns `none`. Run on $n = 0$ it ends with `i` and `s` equal to $0$.

```lean
open AExp BExp Com

def sumProg : Com :=
  seq (assign "i" (num 0))
  (seq (assign "s" (num 0))
    (loop (lt (var "i") (var "n"))
      (seq (assign "i" (add (var "i") (num 1)))
           (assign "s" (add (var "s") (var "i"))))))

def start (n : Int) : St := fun x => if x = "n" then n else 0

#eval (sumProg.exec 100 (start 6)).map (fun s => (s "i", s "s"))   -- some (6, 21)
#eval (sumProg.exec 5 (start 6)).map (fun s => (s "i", s "s"))     -- none
#eval (sumProg.exec 100 (start 0)).map (fun s => (s "i", s "s"))   -- some (0, 0)
```

The loop runs six rounds for $n = 6$. The values of `(i, s)` at the head of the loop are $(0,0), (1,1), (2,3), (3,6), (4,10), (5,15), (6,21)$, and the test $6 < 6$ is false at the last one. The last value $s = 21$ is $6 \cdot 7 / 2$. With fuel $5$ the six rounds are not possible, and the result is `none`.

### Examples

The fuel needed by the sum program can be read off exactly. Let $f(n)$ be the least fuel for which `sumProg` stops on `start n`. A run of Lean for $n = 0, 1, \dots, 7$ gives $3, 5, 6, 7, 8, 9, 10, 11$, and for $n = -3$ it gives $3$. So $f(n) = n + 4$ for $n \ge 1$, and $f(n) = 3$ for $n \le 0$. The two assignments and the `seq` nodes use $3$ units before the loop test is reached, and each round of the loop uses one more.

A conditional program is the absolute value, which is the command `ite (lt (var "x") (num 0)) (assign "x" (sub (num 0) (var "x"))) skip`. With `x` equal to $-4$ the test is true and `x` becomes $0 - (-4) = 4$. With `x` equal to $9$ the test is false and `x` stays $9$.

### Exercises

1. [10] Give the value of `(add (num 3) (mul (num 4) (var "x"))).eval s` when `s "x"` is $5$.
2. [15] Write the command `swapProg` that exchanges `x` and `y` through a variable `t`. Run it on `x = 3`, `y = 8`.
3. [15] Write a program for $n!$ with a loop that multiplies `r` by `n` and decreases `n`. Run it on $n = 5$.
4. [15] Give the least fuel for which the factorial program stops, for $n = 0, 1, \dots, 5$.
5. [10] Prove `c.exec 0 s = none` for every command `c` and every state `s`.
6. [15] Write the command `maxProg` that puts the larger of `x` and `y` in `m`, with `ite`. Run it on $(x, y) = (2, 7)$ and on $(9, 4)$.
7. [15] Prove `(seq skip c).exec (n + 2) s = c.exec (n + 1) s`.
8. [20] Write a program that computes $2n$ in `r` by adding $2$ in a loop, and run it on $n = 5$.

### Lean

The definitions of this section are written for this chapter and are not in the project `taocp-lean`. The project has a model of a real machine, the MIX of chapter 3, in the same style: the function `TAOCP.MIX.State.run` takes a number of steps and a state, and it is defined by recursion on the number, as `Com.exec` is defined by recursion on the fuel. Section 12.1 reads it. The fuel of `Com.exec` counts the depth of the evaluation. The count of the steps of `State.run` is the number of instructions run. It is not the time of the program: the time is the field `time` of the state, to which each step adds the time of its instruction.

### Notes and history

The use of fuel is a common way to define a partial function in a language where every function must stop. A second way is a relation `Exec c s s'` defined as an inductive predicate, which is the big-step semantics of chapter 8. Exercise 11.3-6 proves that the fuel form is monotone in the fuel, which is the first step to show that the two forms agree on the programs that stop.
