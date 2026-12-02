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
| companion | Overview, The ideas, Definitions, results and proofs, Algorithms and programs, The exercises, Lean, Notes and history | none |
| survey | the parts of a companion section | all but Overview and Notes and history |
| solutions | The task, Hints, Solution, Check, Lean, Remarks | none |
| solutions, exkind informal | The task, Hints, Discussion, Remarks | Hints |
| solutions, exkind K9 | The task, State of the problem, What is known, Lean, Remarks | Remarks |

A companion section with no algorithm keeps the part Algorithms and programs and says in one sentence that the section has no algorithm.

What each part of a companion section does:

1. **Overview.** What the section of TAOCP does, in one paragraph, and which earlier sections it uses.
2. **The ideas.** The key ideas in your own words, with small examples that a reader can do by hand. If you use a different order or a different proof from the book, say so.
3. **Definitions, results and proofs.** Every definition, theorem, lemma, corollary and numbered equation of the section that the map has as a node, in the order of the section. Each item is a block (see the list below).
4. **Algorithms and programs.** Every algorithm, MIX or MMIX program and cost analysis of the section that the map has as a node. Each item is a block (see the list below).
5. **The exercises.** A table with the number, the rating, the kind and the Lean status of each exercise, and a short guide to the order in which to do them. The table has no text of the exercises.
6. **Lean.** The Lean statements of the main results, with the choices of fidelity that the reader must know.
7. **Notes and history.** Where the results come from, other proofs, later work and open questions.

A block of the part Definitions, results and proofs has these parts, in this order:

1. The statement in your own words and notation, with a bold head (see section 5) that has the reference to the book: `**Theorem (the addition formula, TAOCP eq. 1.2.6(9)).**`
2. The Node line, directly after the statement. A display or a list that continues the statement may come between them, but no other paragraph.
3. The explanation: what the item says, why it is true or why the definition is made this way, and where the book uses it later.
4. At least one worked example with numbers, done in full.
5. For a theorem, lemma, corollary or equation: a full proof with each step of the calculation. If your proof is not the proof of the book, say so.

A block of the part Algorithms and programs has these parts, in this order:

1. What the algorithm computes, its input and its output, with a bold head such as `**Algorithm (Euclid, TAOCP Algorithm 1.1E).**`, `**Program (...).**` or `**Analysis (...).**`.
2. The Node line, directly after the statement, with the Lean definition of the algorithm and the Lean statements of its correctness and its cost.
3. The idea, in a few sentences.
4. The steps in the pseudocode of the handbook, never the step text of the book. When the Lean definition exists, show it next to the pseudocode, so that the reader can compare the two step by step.
5. A worked run on a small input, as a table of the state after each step, and the result of `#eval` on the same input when the Lean definition exists. Do not use the input of the book's own example.
6. The proof of correctness: name the invariant, check it at each step, and prove that the algorithm stops.
7. The cost analysis: the frequency of each step, with each step of the calculation.
8. For a program: the use of each register, the invariant at each label, and the derivation of the running time.

What each part of a solution does:

1. **The task.** One or two sentences that say what to show or to find.
2. **Hints.** One to three hints. The first says where to look. The second gives the method. The third gives the key step.
3. **Solution.** A full solution, with every step that a student at the level of the rating needs. For a rating of 30 or more, a plan comes first. If the solution is not the answer of the book, say how it differs and why.
4. **Check.** How the reader can test the answer: small cases, a lab run, a limit or a special value.
5. **Lean.** The statement and the status.
6. **Remarks.** Other forms of the result and links to other exercises.

These lists say what a block or a solution contains and in what order. They are not labels to print in front of paragraphs; section 7 says how to write them.

## 5. Statements and Node lines

A statement starts with a bold head: `**Theorem (Name).**`, `**Definition.**`, `**Algorithm (Name).**`, `**Lemma.**`. Do not write the number. `python -m thb number --volume p5 --write` writes it (with your own volume in place of p5): in C1, the third item of the chapter on Section 1.2.6 is Theorem C1.1.2.6.3. In an X volume, each exercise gets the number of the book, 1.2.6-42.

Under a statement that has a node, write a Node line:

```markdown
Node: TA8XQ2V0CD · Lean: `TAOCP.S1_2_6.eq9`
```

Do not write the status. The builder writes it from the records of tamnd/taocp and tamnd/taocp-lean at the commits of `EDITION`.

The forms of a Node line:

| Form | Use |
|---|---|
| ``Node: TA8XQ2V0CD · Lean: `TAOCP.S1_2_6.eq9` `` | The node has a tag and a Lean name. |
| `Node: TA8XQ2V0CD · Lean: not yet stated` | The Lean code has no declaration for the item yet. The builder writes the name when the map gets one. |
| `Node: 1.2.6-(9) · Lean: not yet stated` | The map has no node for the item yet. Name it by its book reference in the form of the map (see below). The builder finds the tag through the `ref` of the map. |
| `Node: TA8XQ2V0CD · see 1.2.5` | Another section explains the node in full. This line counts for the coverage. |
| ``Node: none · Lean: `Nat.gcd`, from Mathlib `` | The block has no node in the map, for example a definition of Mathlib. |

In the parts Definitions, results and proofs and Algorithms and programs, each Node line has `· Lean:` or `· see <section>`. A tag must be a node of the map. A book reference of a section that has nodes in the map must be the `ref` of one of them.

**Book references.** The map is the source of truth for the form of a reference. When the map has a node for the item, write its tag. Write a book reference only when the map has no node for the item yet, and use the form of the `ref` key of the map:

| Item | Reference |
|---|---|
| eq. 1.2.6(9) | `1.2.6-(9)` |
| Algorithm 1.2.1E | `Algorithm 1.2.1E` |
| Program 1.3.2M | `Program 1.3.2M` |
| Theorem 1.2.4F | `Theorem 1.2.4F` |
| Lemma, Corollary, Law, Definition with a letter | `Lemma 2.3.4.4A`, and so on in the same form |
| exercise 1.2.6-42 | `1.2.6-42` |
| an item with no number in the book | the section, a hyphen, a short kind and a name: `1.1-def-algorithm`, `1.2.1-thm-induction` |

The same forms apply to the list `nodes` of the front matter. The old forms of the handbook (`1.2.6-eq9`, `1.2.1-algE`, `1.3.2-progM`, `1.2.4-thmF`, `1.2.4-lawA`, `1.2.6-ex42`) are a fault in each section, also in a draft. The message of `thb check` gives the form of the map and the tag, when the map has the node.

**Coverage.** The handbook explains every item of the book, not only the exercises. `thb check` reads the nodes of the section of each companion chapter (its `follows`) from the map of tamnd/taocp at the commit of `EDITION`. Each node of kind definition, theorem, algorithm, program or analysis must have exactly one Node line in the chapter, by tag or by book reference. A node with no Node line, or with more than one, is a fault in a section with the status checked or reviewed, and a warning in a section with the status drafted. A block with no Node line follows the same rule. When the map has no node for the section yet, `thb check` warns that it cannot check the coverage, and it does not fail.

`python -m thb coverage` prints, for each companion volume, the number of these nodes that the text explains and the number that it does not explain yet. With `--volume C1` it prints one volume, and with `--json` it prints the numbers as JSON.

The text never claims more than the status. If a node is open, say "open". If it is refuted, say "refuted". If it is proved-mod, name the hypothesis. If it is proved-native, say "proved with compiled evaluation". `thb check` looks for these words.

## 6. Exercises of the handbook

The P volumes have exercises of their own, under an `### Exercises` heading or in `problems.md`. Each exercise starts with its rating in the form of the book: `[10]`, `[M25]` or `[HM30]`.

```markdown
1. [M20] Show by induction that the sum of the first $n$ odd numbers is $n^2$.
```

## 7. The voice

Write as a good mathematician writes for students: in the voice of *Concrete Mathematics*, of Knuth's own exposition, of a careful set of lecture notes. The reader should feel led through an argument by someone who understands it and wants it understood, not handed a list of facts. Exactness comes first, so every claim is true and every number has been checked by hand or with a program; within that, write to be understood. The model is the chapter on Section 5.2.5 in C5 (`content/c5-sorting/s5_2_5-sorting-by-distribution/`) with the solution of Exercise 5.2.5-6 in X3 (`content/x3-solutions-vol3/s5_2_5/6.md`). Read them before you write.

The lists of section 4 say what a block contains and in what order: a statement, an explanation, an example, a proof. They are contents, not labels. Use a run-in such as *Proof.* where a reader expects one, but do not put a label on every paragraph; let the first sentence of a paragraph say what it is doing.

The rules below each come with a pair of lines. The line marked Before is taken from the handbook as it was; the line marked After shows the same content in the voice that the handbook asks for.

1. **Motivate before you define.** Say what a definition is for, what problem it solves, or what goes wrong without it, and only then state it. A lead-in paragraph before a bold statement is the place for this.
   - Before: "Fix a radix $M\ge2$ and a length $p\ge1$. A key is a $p$-tuple $a=(a_1,\ldots,a_p)$ with $0\le a_i<M$." (the first words of the block)
   - After: "The ideas above need two things made precise: what sorted means for a key made of digits, and what one pass does." (then the definition)
2. **Let the length of a sentence follow the thought.** Join facts that depend on each other with "so", "hence", "because", "but", "now", and keep a short sentence for a point that deserves to stand alone. A paragraph of flat declaratives of the same length reads like a parts list.
   - Before: "A pile receives records at its end and is read from its front. Linking the records of a pile in the order of arrival makes it a queue. The $M$ piles of a pass are joined into one list by $M-1$ link changes at most."
   - After: "Give each record a link field and each pile a pointer to its front and a pointer to its back; then adding a record to a pile changes one link, joining the $M$ piles into one list changes at most $M-1$ more, and no record ever moves."
3. **Say why a proof works before or while giving it.** Point at the one idea that carries the proof, and say why the statement has the form it has.
   - Before: "*Plan.* Induction on $k$."
   - After: "The statement carries more than the final claim, and it has to: the order that pass $k$ preserves within a pile is the order that pass $k-1$ produced, so the induction needs a hypothesis about ties as well as about sortedness."
4. **Do not announce the structure.** The headings show the plan. Begin with the mathematics, not with "This chapter defines ..., proves ..., and counts ...", "It then ..." or "This chapter has one part".
   - Before: "This part of the chapter defines the piles and the lexicographic order, proves that the radix list sort is correct and stable, and counts its steps."
   - After: "The method has one surprising feature: to sort three-digit numbers, distribute first on the units digit, then on the tens, and only at the end on the hundreds, so that the digit that matters most is looked at last."
5. **Write contents, not labels.** No *Explanation.*, *Plan.*, *Example 1.*, *Example 2.* in front of paragraphs. Say what the example is for in its first sentence.
   - Before: "*Example 1.* $N=8$, $M=10$, $p=3$ (the hand run below): 24 appends, at most $27$ link changes for joins, 30 pile clearings."
   - After: "For the decimal run below, with $N=8$, $M=10$ and $p=3$, the theorem predicts 24 appends, 30 pile clearings and at most 7 link changes per join."
6. **Choose examples that teach.** One worked example shows the mechanism. Add a second only when it shows something new: an edge case, a limit, or what fails when a hypothesis is dropped.
   - Before: "*Example 2.* With $M=2$, $p=3$: $(0,1,1)<(1,0,0)$, the numbers 3 and 4."
   - After: "Now leave out pass 1. The single pass on the first digit returns $(1,2),(1,1),(2,1),(2,0)$, which is right on the leading digit and wrong in both ties, because nothing has arranged the ties yet."
7. **Say what a number means.** After a computed value, tell the reader what it shows.
   - Before: "The mean for $M=10$, $N=16$ is $10\cdot0.9^{16}=1.853$."
   - After: "The mean is $10\cdot0.9^{16}\approx1.853$, so even with more records than piles a pass usually leaves one or two piles empty, and it uses all ten piles with probability only about $0.070$."
8. **Connect the blocks.** A section is one argument. Before a new block, say in a sentence why it comes next, often as the question that the last block raised.
   - Before: "... which is sorted on the first digit only." (followed at once by the bold head of the next theorem)
   - After: "So queues give correctness for free; the next question is what the passes cost, counted in the operations that a linked implementation performs."
9. **Keep bookkeeping out of the prose.** No "(partial)", "at the time of writing", "Each name was found in the source of Mathlib", no talk of the status of the text, no "the book's program". Name an item of the book by its number.
   - Before: "It then finds the exact mean number of empty piles, which is the only input dependent term of the book's program."
   - After: "The running time of a pass depends on the keys through one quantity only, the number of empty piles."
10. **Write the Lean part for the reader.** In a few sentences, say what the Lean file proves and in what model, what it leaves out, and why the difference matters to the reader. The Lean names belong on the Node lines and in the table of exercises; name one in the prose only when the name is the point.
    - Before: "One pass puts the records into queues and hooks the queues together (`TAOCP.S5_2_5.queues`, `TAOCP.S5_2_5.hook`, `TAOCP.S5_2_5.distribute`, `TAOCP.S5_2_5.radixPass`), and `TAOCP.S5_2_5.radix` makes $p$ passes."
    - After: "Because piles are lists, the cost it proves, $p(N+M)$ steps, counts appends and visits to piles rather than link changes or memory references, so it supports Theorem C5.5.2.5.3 in outline and says nothing about the timing of Program 5.2.5R."
11. **Give a sentence a real subject and an active verb.** Do not report what was done; say what is true, or tell the reader what to do.
    - Before: "The two values were compared with a complete count of all $M^N$ ways to place $N$ records in $M$ piles, in exact fractions."
    - After: "For larger cases, list all $M^N$ placements with a short program and count in exact fractions."
12. **Make a check something the reader can do, and explain it.** Prefer a case small enough for hand work, and say why the result is right, not only that two numbers agree.
    - Before: "Brute force over the $4^4=256$ assignments gives the counts $24,144,84,4$ of $256$, which are the same fractions."
    - After: "Two of the counts can be seen without any formula: the $24$ placements that use every pile are the $4!$ permutations, and the $4$ that use only one pile put all records in it."
13. **In a solution, lead with the idea.** Say what makes the problem easy, then carry it out.
    - Before: "(a) Place the $(N+1)$st record. Each pile is chosen with probability $1/M$."
    - After: "Everything follows from watching the records arrive one at a time." And later: "The mean and the variance need only the derivatives at $z=1$, and there the factor $1-z$ vanishes. That is the whole point."
14. **Guide the reader through the exercises.** Above the table, say which exercises to do first, which ones test the proofs of the section, and which ones lead further. Do not describe the columns of the table.
    - Before: "The table lists the 18 exercises of Section 5.2.5. The ratings and markers come from the map. The Topic column gives the subject in one phrase."
    - After: "Exercise 4, with stacks in place of queues, is the best test of the proof of Theorem C5.5.2.5.2, and Exercise 11 counts what is lost when passes are left out."

These rules hold without exception:

1. Do not write "we", "us" or "our". Use "let", "consider", an imperative, or a subject such as "the proof" or "the reader".
2. Do not use an em dash or an en dash. Use a comma, a semicolon, a colon or a new sentence.
3. Write each paragraph on one line, and do not break a line in the middle of a sentence. Do not add a page break.
4. Write math in `$...$` and `$$...$$`, in the notation of the book, so that the reader can move between the two books.
5. Use plain words. Do not use the words of the banned list of `thb/check.py`, and do not praise a result; show why it matters.
6. Follow the rule of own words (section 1). Cite the published book by the numbers of its items, and do not refer to any copy or file of its text.
7. Do not mention an error of the book. Write the correct statement and go on.
8. Keep the Node lines in the forms of section 5, directly after their statements. `thb check` reads them.
9. Make every claim true and check every number, by hand or with a program, before the text goes into a pull request.

## 8. Check and build

```sh
pip install .
git clone https://github.com/tamnd/taocp ../taocp
python scripts/style.py
python -m thb check
python -m thb coverage
python -m thb number --volume p5 --write
python -m unittest discover -s tests
python -m thb build --volume c1 --formats html,pdf,epub
```

`thb number` without `--write` lists the files that would change in all volumes. `--write` needs `--volume` and changes only the files of the volumes that it names, so the files of other volumes are never touched.

`thb check` must report 0 faults before a pull request merges. The PDF needs Pandoc and Tectonic. The CI workflow `build` makes all the books on the runner, so a writer does not need TeX on the local computer. The books of a release come from the workflow of the tag, never from a local build.

## 9. Status and review

A draft has the status `drafted`. It becomes `checked` when a second pass and the script checks find no problem: the numbers agree with the runs, each cited item of the book exists, each key resolves, the parts are in order, the leak guard passes and the style rules hold. It becomes `reviewed` when a person with the right background reads it and signs it in `reviewed_by`. Only reviewed chapters go into a numbered release. A draft chapter has a Draft mark in the books.
