---
title: The statuses of a node
sources: [Knu97]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The statuses of a node

The status of a node tells a reader how far the project has come with it. A program, `taocp index`, computes the status from the Lean build and the records of the checks, and nobody writes one by hand, so a status cannot be more optimistic than the evidence.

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

**Example P0.5.5.** One exercise followed from start to finish shows who moves a node at each step. Exercise 1.2.6-5 asks why a fact about powers of 11 holds (Section 2.6). Its node starts as `unclassified`. A role proposes the kind K1 and a person accepts it, so the node becomes `unstated`. The `stater` role writes the problem file, and the node becomes `stated`. After the fidelity battery and a signature it is `faithful`, and when the solution file builds with a clean list of axioms it is `proved`.

**Example P0.5.6.** Because the status is computed and not written, a node can also move back. If a person changes the statement of a `faithful` node, the node returns to `stated` and the battery runs again. If a node that a proof uses loses its proof, the node that uses it drops from `proved` to `proved-mod`.

### Statuses that need care

Four of the statuses are easy to misread, and each has a rule for how it is shown.

A node is `refuted` when Lean proves the negation of its statement. For an exercise this means that the claim as printed is false, which is a finding and not a failure. The node starts the errata flow of Chapter 6, and the project adds a new node with the corrected statement that uses the refuted one.

A node is `open` when the book rates the problem 46 to 50, or when its answer calls the problem open. Such a node has a statement of the open problem and no proof, and the site and the handbook call it "open". A conjecture of the literature belongs to this group too, because the map has no separate status for a conjecture: it is an `open` node until somebody proves or refutes it.

A preprint may claim a result that bears on TAOCP. The project records it as `claimed` and does not rely on it, so a `claimed` node is never a hypothesis of another node.

Finally, `proved-native` and `proved-mod` are proofs, but each trusts something beyond the Lean kernel: the compiler in the first case, a published result in the second. The site and the handbook always show the label, and they never add these counts to `proved` without saying so.

**Example P0.5.7.** Suppose that the site shows 120 exercises of Section 1.2 as `proved`, 3 as `proved-native` and 2 as `proved-mod`. A sentence such as "125 exercises of Section 1.2 are proved" breaks the rules, because it hides what the last five proofs trust. A correct sentence is "120 proved, 3 proved with compiled evaluation, 2 proved under named hypotheses". These counts are invented.

**Example P0.5.8.** The same rule binds the prose of the handbook. A companion section never claims more than the status of its node (spec 11.3). If the node of a theorem is `stated`, the section may give a proof in words, but it says that the Lean proof is not done.
