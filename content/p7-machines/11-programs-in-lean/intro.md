# Programs in Lean

Lean is a programming language and a proof assistant in one system. A definition in Lean is a program that the machine can run, and a theorem about it is a statement that the machine checks. This chapter teaches the part of Lean that the later parts of the handbook use, for a reader who has never seen it. The chapter ends with a first proof of a loop, in the style of chapter 9.

Section 1 gives the four tools of the language: functions, structures, inductive types and pattern matching. Each tool comes with a small program, its `#eval` run and one theorem about it. Section 2 writes the while language as an inductive type, gives it an evaluator, and runs two programs on it. Section 3 proves facts about programs by induction and by `simp`, and proves a loop correct with an invariant.

The chapter uses P1 for induction and P7.2 for the idea of a state and a step. Every code block of the chapter was checked with Lean 4 (version 4.36.0), using only the core library and no other package. The tactics that appear are `rfl`, `decide`, `simp`, `omega`, `induction`, `cases` and `rw`. The project does not use the programs of this chapter. They are teaching code. The Lean model of MIX that chapter 12 reads is in the project `taocp-lean`, in `TAOCP/MIX`.

A note on the form of the code. A line that starts with `#eval` asks Lean to run an expression and to print the value. The value that the text prints after a `#eval` is the value that Lean printed. A line `-- text` is a comment. A reader should type each block in a file and run it with the `lean` command, or in an editor with the Lean extension, and change it.
