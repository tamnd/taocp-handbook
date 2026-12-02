---
title: Reading the output of print axioms
sources: [ADKU24]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Reading the output of print axioms

A Lean proof rests on the rules of the Lean kernel and on a list of axioms. The command `#print axioms` shows the list for one theorem, which makes it the fastest way to see whether a proof is clean. The project runs it on every solution (spec 14.1, row Q2), but nothing stops you from running it yourself.

### The command and its output

Write the command after the theorem, in the same file or in a file that imports it:

```lean
#print axioms TAOCP.S1_2_6.Ex42.solved
```

Lean answers in one of two forms: either "the theorem does not depend on any axioms", or "the theorem depends on axioms" followed by a list in square brackets. For a typical proof that uses Mathlib the output looks like this:

```
'TAOCP.S1_2_6.Ex42.solved' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The theorem named here stands for any solution, and this one may not exist; the line shows only the form of the answer.

### The three standard axioms

The three names in that line are not a warning. Almost every proof in Mathlib uses them, and the project accepts exactly these three for the status `proved`.

| Axiom | What it says, in plain words |
|---|---|
| `propext` | two statements that imply each other are equal |
| `Classical.choice` | from a proof that a type has an element, you can pick an element |
| `Quot.sound` | two elements that are related are equal in the quotient by the relation |

From `Classical.choice`, Lean derives the law of the excluded middle: every statement is true or false. From `Quot.sound`, it derives that two functions with the same values are equal. Ordinary mathematics uses both facts constantly, often without notice, so a list containing some or all of the three is normal.

### What other entries mean

Anything else in the list changes the status, and each kind of entry has its own meaning.

| Entry in the list | Meaning | Status |
|---|---|---|
| none, or some of the three standard axioms | a clean proof | `proved` |
| `sorryAx` | the proof has a gap marked `sorry` | not proved; never in the main tree |
| a name with `_native` in it | the proof uses compiled evaluation (Section 4.5) | `proved-native` |
| any other name | the proof uses a new axiom | rejected by CI (spec 09.2) |

A named hypothesis does not appear in this list. It is a hypothesis of the theorem and not an axiom, so it stands in the statement, where you can read it (Section 4.6).

**Example P0.4.23.** Four small theorems show the possible outputs. The outputs below come from Lean v4.36.0, the version that the project uses:

```lean
theorem t1 : 2 + 2 = 4 := rfl
theorem t2 (p : Prop) : p ∨ ¬p := Classical.em p
theorem t3 : Nat.gcd 255 105 = 15 := by decide
theorem t5 (n : Nat) : n + 0 = n := by sorry
```

```
't1' does not depend on any axioms
't2' depends on axioms: [propext, Classical.choice, Quot.sound]
't3' does not depend on any axioms
't5' depends on axioms: [sorryAx]
```

The proofs of `t1` and `t3` are computations in the kernel and need no axiom. The excluded middle in `t2` needs all three. And `t5` is not proved at all, even though Lean accepts the file with a warning.

**Example P0.4.24.** The check matters most for a file from outside the project. Suppose that a solution file you are reading gives its theorem the list `[propext, Classical.choice, Quot.sound, TAOCP.myFact]`. The file then declares a new axiom called `myFact`, and the proof proves nothing until `myFact` is proved. The CI of the project fails on a new `axiom`, so this cannot happen in the main tree; but it can happen in a file that somebody sends you, and ten seconds settle it.

### What the check does not tell you

A clean list says that the proof is complete. It does not say that the statement is the right one; that is the job of the fidelity battery (Section 5.4). The two checks together give the status of a node.
