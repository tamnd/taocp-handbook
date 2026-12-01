# Relations and orders

A relation says which pairs of objects belong together. Equality, "less than", "divides", "is congruent to modulo $n$" and "must be done before" are relations. This chapter gives the language to speak about them, and the three kinds that a programmer meets most: the equivalence relation, the partial order and the well-founded relation.

Section 1 defines a relation as a set of pairs, lists its properties (reflexive, symmetric, antisymmetric, transitive), counts the relations on a small set, and proves that an equivalence relation is the same thing as a partition. It ends with the composition of relations and the transitive closure. Section 2 treats the partial orders and the total orders, the diagram of Hasse, the least and the minimal elements, and the theorem that every finite partial order can be extended to a total order, which is the problem of TAOCP Section 2.2.3, the topological sort. Section 3 treats the well-founded relations, the induction that goes with them, the lexicographic order and its use to prove that a procedure ends.

The chapter assumes Chapters 1 to 6. The spine texts are Velleman, *How to Prove It*, Chapters 4 and 5, and Lehman, Leighton and Meyer, *Mathematics for Computer Science*, Chapters 9 and 10. Chapter 8 uses the well-founded relations of Section 3 to prove that loops end.
