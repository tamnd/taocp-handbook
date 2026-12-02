# Relations and orders

Equality, "less than", "divides", "is congruent to modulo $n$" and "must be done before" look like different things, but each says which pairs of objects belong together. A relation is that idea made exact: a set of pairs. Once it is a set, one can ask which properties it has, and three combinations of properties turn out to organize most of what a programmer meets. An equivalence relation sorts objects into classes of things that count as the same. A partial order says which things must come before which, and a well-founded relation guarantees that one cannot keep going down for ever, which is what makes induction and termination proofs work.

Section 1 shows that an equivalence relation is the same thing as a partition. Section 2 proves that every finite partial order can be extended to a total order, which is the problem of TAOCP Section 2.2.3, the topological sort. Section 3 develops well-founded relations, the induction that goes with them, and their use to prove that a procedure ends.

The chapter assumes Chapters 1 to 6. The spine texts are Velleman, *How to Prove It*, Chapters 4 and 5, and Lehman, Leighton and Meyer, *Mathematics for Computer Science*, Chapters 9 and 10. Chapter 8 uses the well-founded relations of the third section to prove that loops end.
