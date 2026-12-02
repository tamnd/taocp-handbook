# Recursion and structural induction

Define the factorial by $0!=1$ and $(n+1)!=(n+1)\cdot n!$, and an infinite table of values is fixed by two lines: one value to start from and one rule that builds each value from the one before. Lists and trees are specified in the same way, by the smallest objects and the rules that make a bigger object from smaller ones of its kind. This is recursion, and the shape of the definition gives the shape of the proof: a claim about a recursively defined object is proved by following its construction, which is structural induction, the induction of Chapters 4 and 5 applied to a new kind of object.

Sections 1 and 2 ask what makes a recursive definition legitimate and prove the laws of lists and binary trees by structural induction. Section 3 turns to programs, where a recursive procedure is a recursive definition whose calls are the steps; the same inductions prove that the towers of Hanoi take $2^n-1$ moves and that binary search needs about $\log_2 n$ comparisons.

The chapter assumes Chapters 1 to 5. The spine texts are Velleman, *How to Prove It*, Section 6.3, and Lehman, Leighton and Meyer, *Mathematics for Computer Science*, Chapters 6 and 7. TAOCP uses the structures of the second section in Chapter 2 of Volume 1, on information structures, and the recursion of the third in many of its algorithms.
