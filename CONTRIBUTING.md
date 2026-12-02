# Contributing

Thank you for your help. This file tells how to send a change.

## Before you start

1. Read `README.md`. It gives the volumes, the content format and the build.
2. Read the writer's guide `docs/guide.md`.
3. Read the plan of the handbook, spec 11 of [tamnd/taocp](https://github.com/tamnd/taocp) in `docs/spec/11-taocp-handbook.md`.
4. For a large change, open an issue first.

## A pull request

1. Make a branch from `main`.
2. Keep one subject in one pull request. A new section or a group of sections is one subject.
3. Run `python scripts/style.py`. It must print nothing.
4. Run `python -m thb check` with a checkout of tamnd/taocp at `../taocp`. It must report 0 faults.
5. Run `python -m thb number --write` when you add or move a statement.
6. When you change the builder, run `python -m unittest discover -s tests`.
7. Give the pull request the label `area/handbook` and one `type/*` label, and refer to the milestone issue in tamnd/taocp.

## The rule of own words

The handbook is a companion to *The Art of Computer Programming*. It is not a copy.

1. Refer to an item of the book by its number: "Theorem 1.2.4A", "eq. 1.2.6(21)", "Algorithm 5.2.2Q", "exercise 1.2.6-42".
2. Do not copy a sentence of the book. Do not paraphrase the book sentence by sentence. Explain the content in your own order and your own words.
3. Give each algorithm in the pseudocode of the handbook and in Lean, not in the step format of the book.
4. Draw each figure new from the data.
5. The leak guard checks each change. A change that it stops does not merge.

## The voice

Write as a good mathematician writes for students: motivate before you define, say why a proof works, choose examples that teach, and connect the steps into one argument. Section 7 of `docs/guide.md` gives the rules with examples, and the chapter on Section 5.2.5 in C5 is the model. These rules hold without exception:

1. Do not write "we", "us" or "our".
2. Do not use an em dash or an en dash. Use a comma, a semicolon, a colon or a new sentence.
3. Write each paragraph on one line, and do not break a line in the middle of a sentence. Do not add a page break.
4. Write math in `$...$` and `$$...$$`. Use the notation of the book, so that a reader can move between the two books.
5. Do not use the words of the banned list of `thb/check.py`.
6. Do not mention an error of the book. Write the correct statement.
