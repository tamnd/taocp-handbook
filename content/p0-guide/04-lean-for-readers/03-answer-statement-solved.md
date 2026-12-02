---
title: What answer, statement and solved mean
sources: [Knu97]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## What answer, statement and solved mean

A proof is worth exactly as much as the claim it proves. Every exercise of TAOCP with formal content gets a namespace with up to three names, `answer`, `statement` and `solved`, and each name makes one promise to the reader; once you know the three promises, and what none of them covers, you know how far a Lean file deserves your trust.

### The three names

| Name | Where | What it is | What it promises |
|---|---|---|---|
| `answer` | the problem file | the value that the exercise asks for | the value is in closed form, and it agrees with small cases and with Knuth's answer |
| `statement` | the problem file | a `Prop`: the claim of the exercise, with `answer` in it | the claim says what the book says |
| `solved` | the solution file | `theorem solved : statement` | the Lean kernel checked a proof of the claim |

Which names occur depends on the kind of the exercise (Section 2.5):

| Kind | `answer` | `statement` | `solved` |
|---|---|---|---|
| K1 prove | no | yes | yes |
| K2 decide | yes, of type `Bool` | yes | yes |
| K3 find a value, K4 find an estimate, K8 compute by machine | yes | yes | yes |
| K5 to K7 | sometimes | yes | yes |
| K9 research | no | yes | never, while the problem is open |
| informal | no | no | no |

### The promise of `statement`

A statement is a precise claim, and it can go wrong in two ways. It can be false, and then no proof exists. Or it can be true but say something other than the book. The second failure is the dangerous one, because a proof does not reveal it: a proof of the wrong statement is a correct proof of the wrong thing.

For that reason each statement goes through the fidelity battery before its status becomes `faithful` (spec 06.6, and Section 5.4 of this guide), and only then does the promise hold. The statement is then pinned. If it changes, its status goes back to `stated` and the battery runs again.

A weakened statement usually looks faithful at first sight, and the simplest way to weaken one is to fix what the book lets vary.

**Example P0.4.17.** Suppose an exercise asks for a proof of a fact for every byte size of MIX. A statement that proves it only for byte size 64 is weaker than the book. Check F1 looks for exactly this, a parameter that the book lets vary and the statement fixes.

**Example P0.4.18.** An extra hypothesis is harder to spot than a fixed parameter. Suppose an exercise asks for a proof of the bound $a_n \le 2^n$ for $n \ge 1$. A statement with the hypothesis $n \ge 1$ and the extra hypothesis $n \le 10$ is true and easy, but it is not the book's claim. A proof cannot show this, but check F5 can: a model writes the Lean statement back in English, and a second reader compares the two.

### The promise of `answer`

For K2 to K4 and K8, the `answer` is the value that the exercise asks for, and the battery tests it three ways. F2 computes small cases by brute force and compares them. F3 compares the answer with Knuth's. F4 checks that the answer is in closed form: it may use only an allowed list of functions, and it may not merely repeat the quantity that it should give.

**Example P0.4.19.** For the quantity $\sum_{0 \le k \le n} k\binom{n}{k}$, the answer $n2^{n-1}$ is in closed form. The answer `fun n => ∑ k ∈ Finset.range (n + 1), k * n.choose k` is true but empty, since it is the quantity itself, and F4 rejects it.

**Example P0.4.20.** An exercise of kind K2 asks whether a claim holds, so its answer is `true` or `false`, and the statement has to work for either value. Take the claim "if $n$ is prime, then $2^n - 1$ is prime". The statement has the form

```lean
def answer : Bool := false
def statement : Prop :=
  (∀ n : ℕ, Nat.Prime n → Nat.Prime (2 ^ n - 1)) ↔ answer = true
```

The answer is `false`, because $2^{11} - 1 = 2047 = 23 \cdot 89$. The statement then reads "the claim is equivalent to `false = true`", which says that the claim is false, and a proof of `solved` must show this, for example with the counterexample $n = 11$.

### The promise of `solved`

`solved` is a theorem in the solution file, and Lean has checked it. Its type is exactly `statement`, so the proof proves the claim with the answer in it; a proof that used any other value than `answer` would not type check.

One more condition belongs to the promise: the proof uses only the standard axioms. Section 4.4 shows how to check this. A proof that uses compiled evaluation has the status `proved-native` (Section 4.5), and a proof that takes a published result as a hypothesis has the status `proved-mod` (Section 4.6). The handbook and the site never call these two just "proved".

The wording of a page of the handbook follows from these promises.

**Example P0.4.21.** When the status of an exercise is `proved`, the handbook prints the Lean statement and a link to the solution file. You can read the statement, look up the axioms, and trust the result as far as you trust the Lean kernel and the fidelity checks.

**Example P0.4.22.** When the status is `stated`, there is a statement and no proof. The handbook may still give a proof in words, but then the text says that the Lean proof is not done, and it never says "proved in Lean" (spec 11.3).
