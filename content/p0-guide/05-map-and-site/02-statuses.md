---
title: The statuses of a node
sources: [Knu97]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-opus-5-5
reviewed_by: []
---
## The statuses of a node

The status of a node tells a reader how far the project has come with it. A program, `taocp index`, computes it from the Lean build and the records of the checks. Nobody writes a status by hand. So a status cannot be more optimistic than the evidence.

### The list

| Status | What it tells you |
|---|---|
| `unclassified` | the node exists, but its kind is not accepted yet |
| `informal` | the item has no formal content, and two people accepted the reason |
| `unstated` | the item is formal, and it has no Lean statement yet |
| `stated` | a Lean statement exists and builds, but it is not checked against the book yet |
| `faithful` | the statement passed the fidelity battery and a person signed it (Section 5.4) |
| `defined` | a definition that builds and passed its checks |
| `proved` | the proof is complete, uses only the three standard axioms, and every node that it uses is `proved` or `defined` |
| `proved-native` | as `proved`, but the proof uses compiled evaluation (Section 4.5) |
| `proved-mod` | the proof is clean, but it takes a named hypothesis or uses a node that is not proved (Section 4.6) |
| `refuted` | Lean proves the negation of the statement |
| `open` | a research problem (kind K9); no proof is claimed |
| `claimed` | a result from a preprint that the project has not checked |

A typical formal node moves down the list: `unclassified`, then `unstated`, then `stated`, then `faithful`, then one of the proved statuses. The other statuses are ends of their own.

**Example P0.5.5.** Exercise 1.2.6-5 asks why a fact about powers of 11 holds (Section 2.6). Its node starts as `unclassified`. A role proposes the kind K1, and a person accepts it, so the node becomes `unstated`. The `stater` role writes the problem file, and the node becomes `stated`. After the fidelity battery and a signature, it is `faithful`. When the solution file builds with a clean list of axioms, it is `proved`.

**Example P0.5.6.** A node can also go back. If a person changes the statement of a `faithful` node, the node returns to `stated`, and the battery runs again. If a node that a proof uses loses its proof, the node that uses it drops from `proved` to `proved-mod`.

### Statuses that need care

**`refuted`.** For an exercise, this means that the claim of the book is false as printed. That is a finding, not a failure. The node starts the errata flow of Chapter 6. A new node with a corrected statement is added, and it uses the refuted one.

**`open`.** The book rates some problems 46 to 50, or its answer calls them open. Such a node has a statement of the open problem and no proof. The site and the handbook call it "open". A conjecture of the literature is in this group too: the map has no separate status for a conjecture. A conjecture is an `open` node until somebody proves or refutes it.

**`claimed`.** A preprint may claim a result that bears on TAOCP. The project records it as `claimed` and does not rely on it. A `claimed` node is never a hypothesis of another node.

**`proved-native` and `proved-mod`.** Both are proofs, but each one trusts something more than the Lean kernel: the compiler, or a published result. The site and the handbook always show the label, and they never add these counts to `proved` without saying so.

**Example P0.5.7.** Suppose that the site shows 120 exercises of Section 1.2 as `proved`, 3 as `proved-native` and 2 as `proved-mod`. A sentence such as "125 exercises of Section 1.2 are proved" breaks the rules. A correct sentence is "120 proved, 3 proved with compiled evaluation, 2 proved under named hypotheses". These counts are invented.

**Example P0.5.8.** In the handbook, a companion section never claims more than the status of its node (spec 11.3). If the node of a theorem is `stated`, the section may give a proof in words, but it says that the Lean proof is not done.
