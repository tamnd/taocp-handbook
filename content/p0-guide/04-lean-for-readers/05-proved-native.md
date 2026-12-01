---
title: What proved-native means
sources: [ADKU24]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-opus-5-5
reviewed_by: []
---
## What proved-native means

Some results of TAOCP come from a large computation: a count of objects, a table of values, a search that shows that no small object exists. Lean can check such a result in two ways. This section explains the difference and the status that each way gives.

### Two ways to compute

The first way is computation in the kernel. Tactics such as `decide` and `rfl` reduce the claim to `true` with the same rules that check every other proof. The kernel is small and has been checked carefully, so this way adds no trust. The status is `proved`. The kernel has fast arithmetic for natural numbers, so a moderately large computation is fine.

The second way is compiled evaluation. Tactics such as `native_decide` and `bv_decide` compile the claim to machine code, run it, and then accept the result as an axiom. This way is much faster. But it trusts more: the Lean compiler, the code that it calls, and the machine that runs it. A bug in any of these could make a false claim pass. The status is `proved-native`.

**Example P0.4.25.** The claim $\gcd(255, 105) = 15$ can be proved in both ways:

```lean
theorem t3 : Nat.gcd 255 105 = 15 := by decide
theorem t4 : Nat.gcd 255 105 = 15 := by native_decide
```

With Lean v4.36.0, `#print axioms` gives:

```
't3' does not depend on any axioms
't4' depends on axioms: [t4._native.native_decide.ax_1_1]
```

The tactic `native_decide` added a new axiom, which says that the compiled code returned `true`. The name of that axiom contains `_native`. That is how a reader, and the scan of the project, sees that the proof is native.

**Example P0.4.26.** Older versions of Lean showed the same fact in another way: the list contained `Lean.ofReduceBool` or `Lean.trustCompiler`. The spec of the project names those two axioms (spec 06.7). With the pinned version v4.36.0, the list contains an axiom with `_native` in its name instead. Both forms mean the same thing: the proof trusts the compiler.

### When the project accepts a native proof

A native proof is allowed only under these rules (spec 06.7 and 09.2):

1. It is in a file of `Solutions/` or `Certificate/`, and that file is listed in `manifests/native.yaml`.
2. The node has a lab record of the computation: what was computed, on which machine, and how long it took.
3. When possible, an independent program computes the result again. For a SAT result, the verified checker `cake_lpr` checks the proof certificate.
4. The docstring of the proof says that it uses a computation, with the lab record and the time.

A kernel proof is always preferred. A native proof is accepted when the kernel computation is too slow for the build, and then the project keeps looking for a faster kernel proof or a certificate that the kernel can check.

### How the status is shown

The site and the handbook print "proved with compiled evaluation" for such a node, with the computation, its time and the result of the independent recount (spec 14.3). The word "proved" never stands alone for it. No count on the site adds `proved` and `proved-native` without saying so.

**Example P0.4.27.** An exercise of Volume 4 might ask for the number of Boolean functions of five variables with a given cost. A program can count them. In the kernel, the count may take hours. With `native_decide`, it may take a minute. The node is then `proved-native`. Its page shows the count, the minute, and a second count by an independent program in C.
