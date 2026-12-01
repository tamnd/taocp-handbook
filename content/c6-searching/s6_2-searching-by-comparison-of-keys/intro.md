# Searching by comparison of keys

Section 6.2 of TAOCP leaves the two-way test of Section 6.1 and uses the order of the keys. A comparison of the argument $K$ with a key $K_i$ has three outcomes, less, equal or greater, and each outcome cuts away part of the table. The section studies the methods that use only such comparisons, and it grades them by the number of comparisons they make.

This chapter of C6 states the model once. A search by comparisons is a binary tree, a successful search ends at an internal node, and a failed search ends at an external node. The chapter proves how the two path lengths of the tree are tied, derives the relation of Hibbard between the mean costs of a success and of a failure, and proves the lower bound on the worst case. The following chapters on 6.2.1 to 6.2.4 cite these results. The proofs use induction on trees and the logarithm, so P4 and P5 are enough. The chapter has one section file.
