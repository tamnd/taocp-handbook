# The writer's guide

This guide tells how to write a section of The TAOCP Handbook, how to check it and how to build the books. The plan of the handbook is spec 11 of [tamnd/taocp](https://github.com/tamnd/taocp), in `docs/spec/11-taocp-handbook.md`. When this guide and the spec do not agree, tell the owner, and follow the builder until the owner decides.

## 1. The rule of own words

The handbook is a companion to *The Art of Computer Programming*. The reader has the book on the desk. The handbook never prints the text of the book.

1. Refer to an item of the book by its number: "Theorem 1.2.4A", "eq. 1.2.6(21)", "Algorithm 5.2.2Q", "exercise 1.2.6-42".
2. Do not copy a sentence of the book. Do not paraphrase the book sentence by sentence. Explain the content in your own order and in your own words.
3. Give an algorithm in the pseudocode of the handbook and in Lean. Do not use the step format of the book or its step texts.
4. Draw each figure new from the data.
5. Write the task of an exercise in one or two sentences of your own. The reader reads the exact words in the book.
6. A short quotation is allowed only in the part Notes and history. It is at most one sentence, it gives the page, and it is in a fenced div with the class `quote`, so that the leak guard can skip it and a person can count it. A volume has at most 20 quotations.

```markdown
::: {.quote page="231"}
One sentence of the book.
:::
```

The leak guard of the project checks every file of the repository against salted hashes of the book text. A change that it stops does not merge.

## 2. The folders

A volume is a folder `content/<id>-<slug>/`.

| Series | Ids | Chapter folder | Section files |
|---|---|---|---|
| Prerequisite | `p0` to `p8` | `NN-<slug>/`, for example `03-binomials/` | `NN-<slug>.md`, an optional `intro.md` and an optional `problems.md` |
| Companion | `c1` to `c9` | the section of TAOCP: `s1_2_6-binomial-coefficients/` | `NN-<slug>.md` and an optional `intro.md` |
| Solutions | `x1` to `x5` | the section of TAOCP: `s1_2_6/` | one file per exercise: `1.md`, `2.md`, ..., `42.md` |

The `intro.md` of a chapter starts with a `#` heading, which is the title of the chapter.

Each volume has a `volume.yaml`:

```yaml
number: C1
title: Basic concepts
subtitle: A companion to Chapter 1 of Volume 1
level: core
requires: [P1, P2, P7]
follows: "Volume 1, third edition, the printing of 07.3"
```

A P volume has `spine`, the list of the texts that it follows most closely. A C or X volume has `follows`, the volume of TAOCP with its edition and its printing.

## 3. The front matter

A section file starts with YAML front matter.

```yaml
---
title: Binomial coefficients
follows: "1.2.6"
nodes: [TA4N7Y1KTE, TA8XQ2V0CD]
sources: [Knu97, GKP94]
reads_with: [GKP94:5.1, GKP94:5.2]
requires: [P2.6, P2.7, C1.1.2.3]
level: core
kind: companion
status: drafted
drafted_by: writer
reviewed_by: []
---
```

- `follows` is the section of TAOCP. In a C volume it must be the section of the chapter folder.
- `nodes` are the tags of the nodes of the map that the section explains.
- `sources` and `reads_with` use the keys of the sources of the map, or of a record in `books/`. A `reads_with` key has the form `source:place`.
- `requires` names what the reader must know first: `P2` or `P2.6` (a chapter of a P volume), `C1` or `C1.1.2.3` (a section of TAOCP in a C volume), `X1` or `X1.1.2.6`.
- `level` is one of guide, prereq, core, advanced and research.
- `kind` is prereq in a P volume, companion or survey in a C volume, and solutions in an X volume. A section of the level guide may have no kind.
- `status` is drafted, checked or reviewed. Only a person who has read the section adds a name to `reviewed_by` and sets `status: reviewed`.

A solution file has these keys:

```yaml
---
ref: 1.2.6-42
node: TA3H7K2Q9W
rating: 25
markers: [M]
exkind: K3
kind: solutions
status: drafted
drafted_by: writer
hints: 3
---
```

`ref` is the section and the number of the exercise, and it must agree with the folder and the file name. `exkind` is K1 to K9 or informal, as in spec 06.3. The title of the file is "Exercise 1.2.6-42" when it has no `title`.

## 4. The parts

A section opens with a `##` heading. Its parts are `###` headings in a fixed order. `thb check` faults a missing part and a wrong order.

| Kind | Parts | May be left out |
|---|---|---|
| prereq | Statement, Proof, Examples, Exercises, Lean, Notes and history | Proof, Lean |
| companion | Overview, The ideas, Results and proofs, Algorithms and programs, The exercises, Lean, Notes and history | none |
| survey | the parts of a companion section | all but Overview and Notes and history |
| solutions | The task, Hints, Solution, Check, Lean, Remarks | none |
| solutions, exkind informal | The task, Hints, Discussion, Remarks | Hints |
| solutions, exkind K9 | The task, State of the problem, What is known, Lean, Remarks | Remarks |

A companion section with no algorithm keeps the part Algorithms and programs and says in one sentence that the section has no algorithm.

What each part of a companion section does:

1. **Overview.** What the section of TAOCP does, in one paragraph, and which earlier sections it uses.
2. **The ideas.** The key ideas in your own words, with small examples that a reader can do by hand. If you use a different order or a different proof from the book, say so.
3. **Results and proofs.** Each numbered result of the section that has a node: the statement in your own words, a full proof, and a `Node:` line.
4. **Algorithms and programs.** For each algorithm: what it computes, the idea, the steps in the pseudocode of the handbook, a run on a small input, the proof of correctness with the invariant, and the cost analysis with each step. For each MIX or MMIX program: the use of the registers, the invariant at each label, and the running time.
5. **The exercises.** A table with the number, the rating, the kind and the Lean status of each exercise, and a short guide to the order in which to do them. The table has no text of the exercises.
6. **Lean.** The Lean statements of the main results, with the choices of fidelity that the reader must know.
7. **Notes and history.** Where the results come from, other proofs, later work, open questions and errata.

What each part of a solution does:

1. **The task.** One or two sentences that say what to show or to find.
2. **Hints.** One to three hints. The first says where to look. The second gives the method. The third gives the key step.
3. **Solution.** A full solution, with every step that a student at the level of the rating needs. For a rating of 30 or more, a plan comes first. If the solution is not the answer of the book, say how it differs and why.
4. **Check.** How the reader can test the answer: small cases, a lab run, a limit or a special value.
5. **Lean.** The statement and the status.
6. **Remarks.** Other forms of the result, links to other exercises, and the errata note when there is one.

## 5. Statements and Node lines

A statement starts with a bold head: `**Theorem (Name).**`, `**Definition.**`, `**Algorithm (Name).**`, `**Lemma.**`. Do not write the number. `python -m thb number --write` writes it: in C1, the third item of the chapter on Section 1.2.6 is Theorem C1.1.2.6.3. In an X volume, each exercise gets the number of the book, 1.2.6-42.

Under a statement that has a node, write a Node line:

```markdown
Node: TA8XQ2V0CD · Lean: `TAOCP.S1_2_6.eq9`
```

Do not write the status. The builder writes it from the records of tamnd/taocp and tamnd/taocp-lean at the commits of `EDITION`.

The text never claims more than the status. If a node is open, say "open". If it is refuted, say "refuted". If it is proved-mod, name the hypothesis. If it is proved-native, say "proved with compiled evaluation". `thb check` looks for these words.

## 6. Exercises of the handbook

The P volumes have exercises of their own, under an `### Exercises` heading or in `problems.md`. Each exercise starts with its rating in the form of the book: `[10]`, `[M25]` or `[HM30]`.

```markdown
1. [M20] Show by induction that the sum of the first $n$ odd numbers is $n^2$.
```

## 7. The writing rules

The text follows ASD-STE100 technical English.

1. Write short sentences, with one idea in one sentence.
2. Use the active voice. Do not use "we".
3. Do not use an em dash or an en dash. Use a comma, a colon or a new sentence.
4. Do not break a line in the middle of a sentence. Write each paragraph on one line.
5. Do not add a page break.
6. Write math in `$...$` and `$$...$$`. Use the notation of the book, so that the reader can move between the two books.
7. Do not use the words of the banned list of `thb/check.py`.

## 8. Check and build

```sh
pip install .
git clone https://github.com/tamnd/taocp ../taocp
python scripts/style.py
python -m thb check
python -m thb number --write
python -m unittest discover -s tests
python -m thb build --volume c1 --formats html,pdf,epub
```

`thb check` must report 0 faults before a pull request merges. The PDF needs Pandoc and Tectonic. The CI workflow `build` makes all the books on the runner, so a writer does not need TeX on the local computer. The books of a release come from the workflow of the tag, never from a local build.

## 9. Status and review

A draft has the status `drafted`. It becomes `checked` when a second pass and the script checks find no problem: the numbers agree with the runs, each cited item of the book exists, each key resolves, the parts are in order, the leak guard passes and the style rules hold. It becomes `reviewed` when a person with the right background reads it and signs it in `reviewed_by`. Only reviewed chapters go into a numbered release. A draft chapter has a Draft mark in the books.
