---
title: Nodes and their ids
sources: [Knu97]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Nodes and their ids

A node is one item of TAOCP, or one lemma that the project adds. Every theorem, every numbered equation that claims something, every algorithm, every program and every exercise of the book is a node, and so are the informal exercises and the open problems. The map therefore covers the whole book, not only the parts that are easy to formalize.

### The kinds of node

| Kind | What it is |
|---|---|
| `definition` | a definition of the book |
| `theorem` | a theorem or a lemma of the book |
| `equation` | a numbered equation that claims something |
| `algorithm` | an algorithm in the step format, such as Algorithm 1.1E |
| `program` | a MIX or MMIX program |
| `analysis` | a theorem about the cost of an algorithm or a program |
| `exercise`, `exercise-part` | an exercise, or one part of an exercise |
| `open` | a problem that is open in the literature |
| `informal` | an item with no formal content |
| `example` | a worked example of the text |
| `certificate` | the data that a computation produced, for a proof to check |
| `lemma` | a fact that the project adds to help a proof |

### Two names for each node

A node needs a name that never changes, so that links survive, and a name that a person can read and remember. It therefore has two (spec 08.3).

The **tag** is a stable id: the letters `TA` and eight more letters and digits, for example `TAFN06QKX0`. The tag never changes, even when the book reference of the node changes in a new printing, and links between nodes use the tag.

The **reference** is a readable name, built from the number of the item in the book, and it is unique. Its forms are these:

| Reference | Item |
|---|---|
| `1.2.6-10` | exercise 10 of Section 1.2.6 |
| `1.2.6-(21)` | equation (21) of Section 1.2.6 |
| `Algorithm 1.2.10M` | Algorithm M of Section 1.2.10 |
| `Theorem 1.2.7A` | Theorem A of Section 1.2.7 |
| `MPR-70` | exercise 70 of the Mathematical Preliminaries Redux of Volume 4B |
| `V1-NE-4` | an exercise in the notes on the exercises of Volume 1 |

The spec also writes references in a shorter form, such as `1.2.6-eq21` and `1.1-algE` (spec 08.3), but the map uses the forms of the table above and the handbook follows the map. On a Node line, `thb check` reports a short form such as `1.1-algE` as a fault and names the form of the map.

**Example P0.5.1.** A reader of Section 1.2.6 meets a reference to equation (21). On the site, a search for `1.2.6-(21)` finds the node, and its page shows the tag, the Lean name `TAOCP.S1_2_6.eq21` and the status. The three names belong together: the book number, the reference and the Lean name.

**Example P0.5.2.** The tag earns its place when the book changes. Suppose that a later printing adds a new exercise before exercise 10, so that the old exercise 10 becomes exercise 11. The reference of the node changes to `1.2.6-11`, and so does the field that records the printing, but the tag stays the same. A link that uses the tag still goes to the right node.

### What a node file holds

Behind the two names is a small file of data in `blueprint/nodes/` of the repository `tamnd/taocp`, and reading one real file is the quickest way to see what the map knows about an item. Here is the node of exercise 1.2.6-10 in the edition `c97f505`:

```yaml
tag: TAFN06QKX0
ref: 1.2.6-10
kind: exercise
title: Exercise 1.2.6-10
volume: "1"
section: 1.2.6
number: 10
rating: M25
pages: 53 to 74
printing: V1 3rd ed.
```

The tag and the reference name the node. The kind says that it is an exercise, and the volume, the section and the number place it in the book. The rating is copied from the book. The pages give where the section and its answers are, and the printing says which copy of the book the record was read from (Section 1.4). The file holds no text of the exercise.

That is all the map knows about an exercise before anyone works on it. Further fields are added as the work goes on (spec 08.3), and the full form looks like this, with invented values:

```yaml
exkind: K1
summary: |
  Three congruences for binomial coefficients modulo a prime.
uses: [TA4N7Y1KTE, TA8XQ2V0CD]
lean:
  problem: TAOCP.S1_2_6.Ex10.statement
  solution: TAOCP.S1_2_6.Ex10.solved
```

The `exkind` is the kind of exercise of Section 2.5. The `summary` describes the exercise in at most two sentences, in the project's own words, and never quotes the book. The `uses` field lists the tags of the nodes that its proof uses (Section 5.3), and the `lean` field gives the Lean names of Section 4.3. A K1 exercise has no `answer`. The status is not in the file: a program computes it, and nobody writes it by hand.

Two kinds of node lack some of these fields, and each lacks them for a reason.

**Example P0.5.3.** A node of kind `informal` has no `lean` field and no `exkind`. Its file gives a reason why no faithful statement exists, and two people accept the reason. An exercise that asks for an opinion, such as "which algorithm of this chapter do you like best", is `informal`.

**Example P0.5.4.** A node of kind `open` has a Lean statement and no proof. The statement is a `def` of type `Prop`, never a theorem and never an axiom, so that nothing false can enter the library by way of an open problem. If the literature solves the problem later, the node changes kind and cites the solution.
