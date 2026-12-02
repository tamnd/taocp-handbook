# Programs in Lean

Lean is a programming language and a proof assistant in one system. A definition in Lean is a program that the machine can run, and a theorem about it is a statement that the machine checks. A proof by invariant, as in chapter 9, then becomes a text that the machine accepts or refuses. This chapter teaches the part of Lean that the later parts of the handbook use, for a reader who has never seen it, and it ends with a first proof of a loop.

Functions, structures, inductive types and pattern matching come first, each with a small program, its `#eval` run and one theorem about it. Then the while language of chapter 8 is written as an inductive type, given an evaluator, and run on two programs. Last, facts about programs are proved by induction and by `simp`, and a loop is proved correct with an invariant.

The chapter uses P1 for induction and P7.2 for the idea of a state and a step. Every code block of the chapter was checked with Lean 4 (version 4.36.0), using only the core library and no other package. The tactics that appear are `rfl`, `decide`, `simp`, `omega`, `induction`, `cases` and `rw`. The programs of this chapter are teaching code and the project does not use them. The Lean model of MIX that chapter 12 reads is in the project `taocp-lean`, in `TAOCP/MIX`.

A line that starts with `#eval` asks Lean to run an expression and to print the value, and the value that the text prints after a `#eval` is the value that Lean printed. A line `-- text` is a comment. The reader should type each block in a file, run it with the `lean` command or in an editor with the Lean extension, and change it.
