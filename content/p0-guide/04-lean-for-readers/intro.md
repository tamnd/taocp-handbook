# Lean for readers

Lean is a language in which a computer checks every step of a proof, and the project uses it to state the claims of TAOCP exactly. A Lean statement is longer and plainer than the sentence of a book, so it takes a little practice to read one. This chapter gives that practice. It does not teach you to write proofs; for that, read *Theorem Proving in Lean 4* and *Mathematics in Lean*. P7 uses Lean to state and prove facts about programs.

Section 4.1 supplies the Lean you need in order to read a statement: types, functions, theorems, quantifiers, sums and products. Section 4.2 follows three results of TAOCP into Lean, showing how a number in the book becomes a name in the code. Section 4.3 says what the names `answer`, `statement` and `solved` promise, and Section 4.4 shows how to read the output of `#print axioms`, the quickest test that a proof is clean. Sections 4.5 and 4.6 explain the two statuses that fall short of a clean proof, `proved-native` and `proved-mod`. Section 4.7 tells you how to fetch the Lean files and check a proof on your own machine.

Every section of the handbook has a Lean part. A reader who wants to contribute Lean should read this chapter and Chapter 5. Anyone else can stop after Section 4.3 and come back to the rest when a Lean part raises a question.
