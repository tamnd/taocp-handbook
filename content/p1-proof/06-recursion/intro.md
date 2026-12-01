# Recursion and structural induction

A recursive definition describes an object by a rule that uses smaller objects of the same kind. The factorial, the Fibonacci numbers, a list and a tree are all defined in this way. A proof about such an object follows its definition, and the proof method that results is structural induction, a form of the induction of Chapters 4 and 5.

Section 1 treats the recursive definition of a function on the natural numbers, proves that such a definition defines exactly one function, and shows what goes wrong when the recursion does not reach a base case. Section 2 defines lists and binary trees as recursively defined sets, defines the length, the append, the reverse, the number of leaves and the height, and proves their laws by structural induction. Section 3 turns to programs: recursive procedures, their proofs by induction, the towers of Hanoi, binary search, and the loop that replaces a recursion.

The chapter assumes Chapters 1 to 5. The spine texts are Velleman, *How to Prove It*, Section 6.3, and Lehman, Leighton and Meyer, *Mathematics for Computer Science*, Chapters 6 and 7. TAOCP uses the structures of Section 2 in Chapter 2 of Volume 1, on information structures, and the recursion of Section 3 in many of its algorithms.
