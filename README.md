# The TAOCP Handbook

The TAOCP Handbook teaches the mathematics and the algorithms of *The Art of Computer Programming* by Donald E. Knuth. A student reads it next to the book. It comes as a set of books in HTML, PDF and EPUB, and the site https://taocp.tamnd.com/learn/ has the same text.

The handbook is a companion. You need your own copy of the volume of TAOCP that each handbook volume follows. The handbook never prints the text of the book. It refers to each item of the book by its number, and it explains the content in its own words.

## The volumes

The handbook has three parts.

| | Prerequisite volume |
|---|---|
| P0 | Guide: how to read TAOCP, the handbook and Lean |
| P1 | Proof, induction and invariants |
| P2 | Concrete mathematics: sums, integer functions, binomials, special numbers |
| P3 | Generating functions and enumeration |
| P4 | Discrete probability and average-case analysis |
| P5 | Asymptotics and complex analysis for algorithms |
| P6 | Algebra and number theory for algorithms |
| P7 | Machines, programs and their correctness |
| P8 | Graphs, Boolean functions and satisfiability |

| | Companion volume | Follows |
|---|---|---|
| C1 | Basic concepts | Volume 1, Chapter 1 |
| C2 | Information structures | Volume 1, Chapter 2 |
| C3 | Random numbers | Volume 2, Chapter 3 |
| C4 | Arithmetic | Volume 2, Chapter 4 |
| C5 | Sorting | Volume 3, Chapter 5 |
| C6 | Searching | Volume 3, Chapter 6 |
| C7 | Zeros and ones; generating all possibilities | Volume 4A |
| C8 | Backtracking, dancing links and satisfiability | Volume 4B |
| C9 | The living book: Volume 4C and the open problems | the pre-fascicles of Volume 4C |

| | Solutions volume | Exercises |
|---|---|---|
| X1 | Solutions to Volume 1 | 861 |
| X2 | Solutions to Volume 2 | 890 |
| X3 | Solutions to Volume 3 | 942 |
| X4 | Solutions to Volume 4A | 1,464 |
| X5 | Solutions to Volume 4B | 1,202 |

Each solution gives the task in the words of the handbook, one to three hints, a full solution, a way to check the answer, the Lean statement with its status, and remarks.

## Status

The handbook started on 2026-11-30. No volume is written yet. The plan and the order of writing are in spec 11 of [tamnd/taocp](https://github.com/tamnd/taocp). The work follows the milestones of tamnd/taocp. Only a chapter with the status `reviewed` goes into a numbered release, and each draft chapter has a Draft mark.

## Writing a section

The writer's guide `docs/guide.md` tells how to write a section of each kind, the parts and their order, the rule of own words, the writing rules and how to check a change.

## The build

The builder `thb` is written in Python. It reads `content/`, numbers the items, checks them against the map of [tamnd/taocp](https://github.com/tamnd/taocp), fills in the Lean status from [tamnd/taocp-lean](https://github.com/tamnd/taocp-lean), and writes the books. The file `EDITION` pins the commits of the two repositories.

```sh
pip install .
git clone https://github.com/tamnd/taocp ../taocp
python -m thb check
python -m thb build --volume all --formats html,pdf,epub
```

The PDF build needs Pandoc and Tectonic. The CI workflow `build` makes all the books on the runner and attaches them to the GitHub release of each tag.

## Licence

The text is under CC BY-SA 4.0 (`LICENSE-CONTENT`). The builder is under the MIT licence (`LICENSE`).
