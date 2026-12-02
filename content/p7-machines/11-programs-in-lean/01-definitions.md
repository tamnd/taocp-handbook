---
title: Definitions in Lean
sources: [Knu97]
reads_with: []
requires: [P1, P7.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Definitions in Lean

### Statement

A Lean file is a list of commands. The commands of this section are `def` (define a value or a function), `structure` (define a record), `inductive` (define a type by its constructors), `theorem` and `example` (state something to prove) and `#eval` (run an expression).

**Definition P7.11.1 (function).** A *function* is defined by `def name (arguments) : result type := body`. The type of a number is `Nat` for a natural number and `Int` for an integer. The application of a function `f` to `x` is written `f x`, with a space and without brackets.

**Example P7.11.2.** The function `double` takes a natural number to twice its value. The second block defines the sum $0 + 1 + \dots + n$ by recursion on `n`, with one equation for each form of `n`.

```lean
def double (n : Nat) : Nat := 2 * n
#eval double 21          -- 42

def sumTo : Nat → Nat
  | 0 => 0
  | n + 1 => sumTo n + (n + 1)
#eval sumTo 10                           -- 55
#eval (List.range 6).map sumTo           -- [0, 1, 3, 6, 10, 15]
```

The recursive example has the two equations $\mathrm{sumTo}(0) = 0$ and $\mathrm{sumTo}(n+1) = \mathrm{sumTo}(n) + (n+1)$. A pattern `n + 1` matches every natural number that is not zero, and it names the predecessor `n`. Lean accepts the definition because the argument of the recursive call, `n`, is smaller than the argument `n + 1`. A definition that Lean cannot show to stop is refused, since a function that ran forever would let false statements be proved.

A structure passes several values around as one.

**Definition P7.11.3 (structure).** A *structure* groups named fields. `structure Point where x : Int  y : Int` defines the type `Point` with the two fields. The value `⟨1, 2⟩` has two fields in the order of the definition, and `p.x` is the field `x` of `p`. A function `Point.add` defined in the namespace `Point` can be called as `p.add q`.

**Example P7.11.4.** The first structure is a point with a sum; the second is a rectangle whose functions read its fields.

```lean
structure Point where
  x : Int
  y : Int
  deriving Repr

def Point.add (p q : Point) : Point := ⟨p.x + q.x, p.y + q.y⟩
#eval Point.add ⟨1, 2⟩ ⟨3, -5⟩           -- { x := 4, y := -3 }

structure Rect where
  w : Nat
  h : Nat
  deriving Repr

def Rect.area (r : Rect) : Nat := r.w * r.h
def Rect.grow (r : Rect) (k : Nat) : Rect := ⟨r.w + k, r.h + k⟩
#eval (Rect.grow ⟨3, 4⟩ 2).area          -- 30
```

The line `deriving Repr` asks Lean to write the code that prints a value of the type. A rectangle of width $3$ and height $4$ grows to $5 \times 6$, which has area $30$.

Lists, trees and the commands of a language are built from smaller pieces of the same kind, and an inductive type describes them.

**Definition P7.11.5 (inductive type).** An *inductive type* is defined by a list of constructors. Each constructor builds a value of the type from its arguments. Every value of the type is built by a finite number of constructors, and this is the reason why induction works on it. A function on an inductive type is defined by *pattern matching*: one equation for each constructor.

**Example P7.11.6.** A binary search tree of natural numbers has two constructors: the empty tree `leaf`, and a `node` with a left tree, a key and a right tree.

```lean
inductive Tree where
  | leaf : Tree
  | node : Tree → Nat → Tree → Tree

def Tree.size : Tree → Nat
  | .leaf => 0
  | .node l _ r => l.size + 1 + r.size

def Tree.insert (t : Tree) (k : Nat) : Tree :=
  match t with
  | .leaf => .node .leaf k .leaf
  | .node l m r => if k < m then .node (l.insert k) m r else .node l m (r.insert k)

def Tree.toList : Tree → List Nat
  | .leaf => []
  | .node l k r => l.toList ++ [k] ++ r.toList

#eval ([5, 2, 8, 1].foldl Tree.insert Tree.leaf).toList    -- [1, 2, 5, 8]
#eval ([5, 2, 8, 1].foldl Tree.insert Tree.leaf).size      -- 4
```

The call `foldl Tree.insert Tree.leaf` inserts the keys $5, 2, 8, 1$ in this order into the empty tree. The key $5$ is the root. The key $2$ goes to the left of $5$, the key $8$ to the right, and the key $1$ to the left of $2$. The list of the keys in order is $[1, 2, 5, 8]$ and the size is $4$.

```
        5
       / \
      2   8
     /
    1
```

A theorem says something about all inputs at once.

**Definition P7.11.7 (theorem and proof).** A `theorem` has a name, a statement (a type) and a proof. The proof is a term or a block of tactics after `by`. A tactic changes the goal. The tactic `rfl` closes a goal when the two sides compute to the same value. The tactic `decide` closes a goal that is a decidable statement without variables by running it. The tactic `omega` closes a goal that is a linear statement about `Nat` and `Int`. The tactic `unfold f` replaces `f` by its body.

**Example P7.11.8.** The first theorem holds for every `m` and `n`. The two `example` lines have no variables, and Lean checks them by computing.

```lean
theorem double_add (m n : Nat) : double (m + n) = double m + double n := by
  unfold double
  omega

example : sumTo 4 = 10 := rfl
example : sumTo 4 = 10 := by decide
```

After `unfold double` the goal is `2 * (m + n) = 2 * m + 2 * n`, and `omega` proves it because the multiplication is by the constant $2$. The value $\mathrm{sumTo}(4) = 0 + 1 + 2 + 3 + 4 = 10$ agrees with the run.

### Examples

The command `#eval double (-3)` fails, which shows how strict the types are. The argument has the type `Int` and `double` wants a `Nat`, and Lean does not change a negative number into a natural number by itself. The remedy is a function on `Int`, such as `def dblInt (n : Int) : Int := 2 * n`.

A pattern with two cases shows how a function on `Nat` must treat $0$. The function `pred2 : Nat → Nat` with the equations `| 0 => 0` and `| n + 1 => n` returns the predecessor, and the predecessor of $0$ is $0$. The value of `pred2 5` is $4$. Natural subtraction behaves in the same way: `3 - 5` is `0` in `Nat` and `-2` in `Int`.

### Exercises

1. [10] What does `#eval sumTo 7` print?
2. [10] Define the factorial `fact` by two equations and give `fact 6`.
3. [15] Define `Tree.height`, the number of nodes on the longest path from the root down, with `leaf` of height $0$. Give the height of the tree of the example.
4. [15] Define a structure `Rect` and the function `Rect.grow` as in the text. Which rectangle is `Rect.grow ⟨3, 4⟩ 2`, and what is its area?
5. [M20] State and prove that `Tree.toList t` has the same length as `Tree.size t`, for every tree `t`. Hint: induction on `t`.
6. [20] Define `sumList : List Nat → Nat` by two equations and prove `sumList (xs ++ ys) = sumList xs + sumList ys`.
7. [15] Explain why Lean refuses `def bad (n : Nat) : Nat := bad (n + 1)`.

### Lean

The blocks of this section are teaching code, and no declaration of the project `taocp-lean` is named after one of them. Every block was run with Lean 4, and the values in the comments are the values that Lean printed. The command `#eval double (-3)` fails with the message that `Neg Nat` has no instance, as the first example of the section says.

### Notes and history

The standard introduction to the language is *Functional Programming in Lean*, which the handbook follows for the order of the tools. Only the tools that the next two sections need are kept here. The functions `Nat.add` and `Nat.mul` of the core library are defined by recursion on the second argument, in the same way as `sumTo`.
