# Mathematical induction

No argument can visit infinitely many natural numbers one by one. Induction proves two small things instead: that a statement holds at the start, and that whenever it holds for one number it holds for the next. A reader of Section 1.2.1 of TAOCP must have this method under control, because that section, and most of Chapter 1 of Volume 1 after it, proves its formulas this way.

Section 1 states the principle with a base $0$, a base $1$ and a general base, gives the pattern of an induction proof (statement, base, step), and works the first examples: sums, divisibilities and inequalities. It ends with the usual errors. Section 2 takes up the case where the claim as stated is too weak for the step and has to be strengthened, with the Fibonacci numbers as the main example, together with the proof of a formula for a recurrence. Section 3 applies the method to a quantity other than an index: the size of a finite set, the size of a board, the number of lines, and the number of passes of a loop.

The chapter assumes Chapters 1 to 3. The spine texts are Velleman, *How to Prove It*, Chapter 6, and Lehman, Leighton and Meyer, *Mathematics for Computer Science*, Chapter 6. Chapter 5 goes on to strong induction and well ordering, and Chapter 8 turns the method of a loop's passes of Section 3 into the method of invariants.
