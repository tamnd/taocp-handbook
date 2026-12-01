# Multiway trees

Section 6.2.4 of TAOCP moves the search tree to a disk. A disk reads a whole page at one cost, so a node of the tree should be a page that holds many keys, and the tree should be shallow. The section defines the B-tree, a multiway tree that keeps every leaf on one level and every node at least half full. Insertion splits a full node and passes one key up. A search needs at most as many page reads as the tree has levels, and this number grows like a logarithm to a large base.

This chapter has four section files. The first defines the B-tree, proves the bound on its height and gives the search. The second gives the insertion by splitting, a run on eighteen keys of order 5 with a split that reaches the root, and the count of the splits. The third gives the deletion with the transfer and the merge, and a run. The fourth studies the use of storage: the exact means for random insertions, the worst case, and the variants with overflow to a sibling (the $B^*$-tree) and with the records in the leaves. It also has the table of the exercises of the whole section.

The proofs use induction on the levels and counting, so P4 is enough. The random model of the fourth file uses the harmonic idea of 6.2.2: the next key falls in each gap with the same probability. The solutions of the exercises are in X3.
