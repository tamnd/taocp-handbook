---
title: Finding things on the site
sources: [Knu97]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Finding things on the site

The site shows the map, the Lean files and the handbook together, so that an item of TAOCP leads to its statement, its proof and its commentary. Every page that names an item gives its section and its number, so that you can go back to the book, and no page holds the text of the book. The pages that a reader uses most are these (spec 12.3).

### The main pages

| Page | What it shows |
|---|---|
| `/book/` | the volumes and their sections in the order of the book, each with a bar of statuses |
| `/book/1.2.6/` | one section: its theorems, equations, algorithms and programs by number, a table of its exercises, its companion chapter and its errata |
| `/ex/1.2.6/42/` | one exercise: number, rating, markers, kind, summary, hints folded, the solution behind a click, the Lean statement and proof, the fidelity checks |
| `/node/<tag>/` | any node: its summary, its Lean names, its "uses" and "used by" lists, its history |
| `/alg/<ref>/` | one algorithm, with a run on a sample input and its step counts |
| `/prog/<ref>/` | one MIX or MMIX program, with a trace on a sample input |
| `/map/` | the map as a graph, with filters |
| `/learn/` | the learner kit: the paths, the glossary, the notation table, the black boxes |
| `/errata/` | the errata that the project found (Chapter 6) |
| `/native/` | every `proved-native` node, with its computation |
| `/search/` | search by reference, summary, Lean name and handbook text |

The home page has a row of doors, one for each kind of visitor: a reader of the book, a student, a teacher, a Lean user, a person who found an error, and a program.

Two common errands show how the pages fit together.

**Example P0.5.18.** You are reading Section 1.2.6 and want to try exercise 10. Go to `/ex/1.2.6/10/`. The page shows the rating M25, the triangle that marks a recommended exercise, the kind and the status. The hints are folded; open them one at a time, as Section 3.3 suggests. The full solution is behind one more click.

**Example P0.5.19.** You see the Lean name `TAOCP.S1_2_6.eq21` in a handbook section and want to know what uses it. Search for the name and the search finds the node. Its page has the list "used by", with each node and its status.

### Following a path

A longer course of study needs more than single pages. The reading paths of Section 3.2 are on the site at `/learn/paths/`, each as a list of chapters with a checkbox for each.

**Example P0.5.20.** A reader on the Volume 1 course path opens `/learn/paths/`, chooses that path, and sees P0 Ch. 1 to 3, then P2 Ch. 1 to 8, then P7 Ch. 1 to 7, then the companion chapters. Each line links to the chapter in the handbook.

**Example P0.5.21.** A path can also skip what a reader already has. A reader who knows *Concrete Mathematics* chooses the path for such readers. It skips P2, which that reader already knows, and starts with P0 and P7.

### What a page never does

Whatever page you land on, one rule holds: it never claims more than the status (spec 12.6). "Solved" on an exercise page means `proved` or `proved-native`, and a `proved-native` node always shows its label. Every number on the site comes from a record that a program wrote. A page of the handbook that is not `reviewed` carries a banner saying that it is a draft.
