# Circular lists

Section 2.2.4 of TAOCP changes one thing in the linked list of Section 2.2.3: the last node links back to the first node, not to $\Lambda$. A program can then start at any node and reach all nodes. A pointer to the last node gives access to both ends of the list. Whole lists can be erased or joined with a few assignments, whatever their length.

The chapter has one file. It shows the three basic operations on a circular list with a pointer to the last node, including the empty list, and the erase and the join in constant time. It shows the list head as the other way to avoid the empty list. It then uses circular lists with a sentinel for polynomials in three variables: Algorithm A adds two polynomials in one pass, and Algorithm M multiplies by repeated use of Algorithm A. Each algorithm has an invariant, a hand run on a small input, and its cost.

Read Section 2.2.3 first. The exercises of this section have files in X1, and the exercise table links to them.
