---
title: Checking a proof on your own machine
sources: [ADKU24, AvMa24]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Checking a proof on your own machine

You do not have to take the site's word for anything. The Lean files are public, and you can check any proof yourself. You need a computer with several gigabytes of free disk space and a network connection for the first download.

### The steps

1. Install `elan`, the installer of Lean. It is at `github.com/leanprover/elan`, and the page gives one command for each system. `elan` reads the file `lean-toolchain` of a project and installs the right version of Lean by itself.
2. Get the files: `git clone https://github.com/tamnd/taocp-lean`, then go into the new folder.
3. Get the compiled Mathlib: `lake exe cache get`. This downloads the compiled files of Mathlib, so that you do not compile Mathlib yourself. It takes several gigabytes.
4. Build the project: `lake build`. This compiles the files of `TAOCP`. When it ends with no error, the Lean kernel on your machine has checked every proof in the main tree.
5. Check the escape hatches: `sh scripts/scan.sh`. It looks for `sorry`, a new `axiom`, `native_decide` and the other forbidden forms outside the allowed files. It prints nothing and exits with code 0 when the tree is clean.

The steps rely on fixed versions of Lean and Mathlib. The project is pinned to Lean v4.36.0 and Mathlib v4.36.0 (spec 09.3). The file `lean-toolchain` holds the version, and `lake-manifest.json` holds the exact commit of Mathlib. Leave both alone: a different version of Mathlib may rename lemmas, and then some files do not build.

### Checking one theorem

A full build checks everything; usually you want one theorem, and for that you write a small file at the top of the folder, for example `Check.lean`:

```lean
import TAOCP

#check TAOCP.binom_natCast
#print axioms TAOCP.binom_natCast
```

Then run `lake env lean Check.lean`. The command `#check` prints the statement, and `#print axioms` prints the list of Section 4.4. You can also open the folder in an editor with the Lean extension, such as VS Code, and put the cursor on a line to see the output.

The command `#eval` computes a value, and a computation is a good way to see why the project defines its own `mod`.

**Example P0.4.32.** Knuth defines $x \bmod y$ so that the result has the sign of $y$. So $7 \bmod -3 = 7 - (-3)\lfloor 7/(-3) \rfloor = 7 - (-3)(-3) = -2$, and the line `#eval TAOCP.kmod (7 : ℚ) (-3)` prints `-2`. The integer `%` of Lean is `Int.emod`, whose result is never negative, so `(7 : ℤ) % (-3) = 1`. Lean also has `Int.fmod`, and `Int.fmod 7 (-3)` gives `-2`, as Knuth does. That is why the project has its own `TAOCP.kmod`.

**Example P0.4.33.** The difference lies only in the sign of the divisor. For a positive divisor the three agree: $-7 \bmod 3 = -7 - 3\lfloor -7/3 \rfloor = -7 - 3(-3) = 2$, and `(-7 : ℤ) % 3` and `Int.fmod (-7) 3` are also 2. The lemma `TAOCP.kmod_intCast_natCast` states that `TAOCP.kmod` and `%` agree when the divisor is a natural number.

### What to do when a build fails

On the pinned versions every file should build, so a failure there is a bug of the project and not of your machine. Note the file, the line and the error, and open an issue in `tamnd/taocp-lean`. Section 3.6 says how to report a mistake in the handbook itself.

### Things to try

1. Read the statement of `Nat.sum_range_choose` in Section 4.1 and write it as a sentence. Then check it by hand for $n = 4$. P2 teaches the identity.
2. Write the Lean name of exercise 3 of Section 1.2.4, and the paths of its problem file and its solution file (Section 4.2).
3. Run Algorithm 1.1E by hand on $m = 42$ and $n = 30$, step by step, in the form of the example of Section 4.2, and count the steps until `done`. P7 teaches the step format.
4. For each kind K1 to K9, say which of `answer`, `statement` and `solved` its namespace has (Section 4.3).
5. Compute $5 \bmod -2$, $-5 \bmod 2$ and $-5 \bmod -2$ with Knuth's definition, then with `Int.emod`. P2 Chapter 4 teaches the floor and mod functions.
6. If you have the disk space, follow the steps of this section and run `#print axioms` on one theorem of `TAOCP/Notation`. *Theorem Proving in Lean 4* teaches more Lean.
