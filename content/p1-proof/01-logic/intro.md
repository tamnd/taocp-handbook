# Logic and quantifiers

A proof is an argument that a statement is true, so before anyone can write or check one, two questions need exact answers: what is a statement, and what does it mean for one to be true? The answers are short, and they are the same in every branch of mathematics.

A statement is true or false and nothing else, and five connectives, not, and, or, implies and if and only if, build new statements from old ones with truth values fixed by tables. The implication deserves the most care, because most mistakes in proofs come from reading "if ... then" wrongly: it is true whenever its hypothesis is false, and its converse is a different statement. The laws of logic then say when a proof may replace a statement by an easier equivalent one, and because a truth table has finitely many rows, it tests each law completely. Most statements of TAOCP, though, speak about all the elements of a set or about some element of it, as in "for all $n \ge 1$" or "there exist integers $a$ and $b$ such that". The two quantifiers that express this, with the rule for denying them and the reason their order matters, finish the chapter.

The chapter prepares TAOCP Section 1.1, where the five properties of an algorithm are statements with quantifiers over the inputs, and Section 1.2.1, where each assertion of a flow chart is a statement that is true or false at a given moment. Every later chapter of the volume uses the laws of logic and the denial rule for quantifiers without a reference.

The only prerequisite is P0. The spine texts are Velleman, *How to Prove It*, Chapters 1 and 2, and Lehman, Leighton and Meyer, *Mathematics for Computer Science*, Chapter 3. The examples and the exercises are the handbook's own, and the solutions are in the last chapter of the volume.
