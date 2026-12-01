# Other representations of trees

Section 2.3.3 of TAOCP shows that the binary tree of Section 2.3.2 is one way among many to store a tree or a forest. The section gives sequential forms, where the order of the nodes in memory carries the shape, and linked forms with extra links. It then gives three algorithms that use these forms: a bottom-up evaluation on the postorder with degrees, the equivalence algorithm that keeps only parent links, and the addition of polynomials stored as trees with four links in each node.

The chapter has one file. It uses one forest of nine nodes for all the sequential forms, so that the reader can compare them row by row. Every table in the chapter comes from a run of a short Python program, which also compares the three algorithms with a direct method on thousands of random inputs.

Read Sections 2.3.1 and 2.3.2 first. The exercises of this section have files in X1, and the exercise table links to them.
