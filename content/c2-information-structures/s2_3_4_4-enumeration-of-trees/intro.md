# Enumeration of trees

Section 2.3.4.4 of TAOCP counts trees. It asks how many trees of each kind have $n$ vertices. The kinds are the oriented tree, the free tree, the binary tree and the ordered tree, each with unlabeled vertices, and the oriented tree with labeled vertices. The first three need generating functions. The section finds the series of the oriented trees, derives the series of the free trees from it by the centroid, solves the binary trees with the Catalan numbers, and counts the labeled trees by a code that turns each tree into a list of $n - 1$ numbers.

The chapter has one file. Each count is checked by program: the trees of up to 11 vertices are built one leaf after the other and sorted into classes, the centroids of all of them are found, the preorder codes of binary trees are compared with the sequences of the rotation argument, and the code of the labeled trees is checked on all lists of up to 6 labels.

The chapter does not give the colored generalization of Raney that ends the section. It is stated in the notes, and exercises 26 to 30 of the book use it.

Read Section 2.3.4.2 first, for the oriented trees and for the matrix tree theorem, and Section 1.2.9 for generating functions. The exercises of this section have files in X1, and the exercise table links to them.
