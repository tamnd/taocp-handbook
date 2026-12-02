---
title: What a black box is
sources: [Knu97]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## What a black box is

A black box is a result that the handbook uses without proof. The handbook states it, cites a source and applies it, but does not prove it, either because the proof needs more than the volume can teach or because it would take many pages that teach little about algorithms.

A black box has two sides. In the handbook it is a row of the table of black boxes (spec 11.3). In Lean it is a named hypothesis in `TAOCP/Library/Hypotheses.lean` (Section 4.6). A result that rests on it has the status `proved-mod`, and its page names the black box.

### Why the handbook uses few of them

A black box is a debt: the reader must trust it, and the Lean proofs that use it are not complete. The handbook therefore uses one only when all of these hold:

1. The result is published, with a proof that experts accept.
2. The proof is outside the scope of the volume that uses it.
3. Mathlib does not yet have the result in a form that the project can use.
4. The handbook states the result exactly, with all its conditions, so that a reader can check each use.

The handbook never uses a black box to skip a proof that it can give. A result that the prerequisite volumes prove is not a black box, however long its proof.

**Example P0.6.1.** A result used everywhere is not for that reason a black box. Stirling's formula, $n! \sim \sqrt{2\pi n}\,(n/e)^n$, is used all over TAOCP, and it is not a black box. P5 proves it, and Mathlib has it: the theorem `Stirling.tendsto_stirlingSeq_sqrt_pi` says that $n!/(\sqrt{2n}\,(n/e)^n)$ tends to $\sqrt{\pi}$.

**Example P0.6.2.** The two sides of a black box can part ways. The Euler-Maclaurin formula with an explicit remainder gives, among much else, $H_n = \ln n + \gamma + \frac{1}{2n} - \frac{1}{12n^2} + \epsilon_n$ with $0 < \epsilon_n < \frac{1}{120n^4}$. For $n = 10$ the four main terms give 2.9289674, while $H_{10} = 2.9289683$. The difference is $8.29 \times 10^{-7}$, just below $\frac{1}{120 \cdot 10^4} = 8.33 \times 10^{-7}$, so the bound is nearly sharp. P5 proves the formula in the handbook, but Mathlib has no Euler-Maclaurin formula. The Lean side may therefore need it as a named hypothesis until somebody proves it in Lean, and then it is a black box for Lean and not for the reader.

### Black boxes and trust

A black box does not make a result false; it makes it conditional. The page of each `proved-mod` node prints the hypotheses under the result with their sources (spec 14.3). A reader who accepts the published proof of the hypothesis can accept the result, and a reader who does not can see exactly what is missing.

**Example P0.6.3.** Suppose that a theorem about the average depth of a trie uses a black box from the analysis of Mellin transforms. The page of the theorem says "proved under one named hypothesis", then gives the hypothesis in words, its source, and a link to its row in the table. It never says just "proved".
