# Searching by comparison of keys

Section 6.1 could ask a table only one question about a key, whether it equals the argument. When the keys are ordered, a comparison of the argument $K$ with a key $K_i$ answers more: less, equal or greater, and each answer cuts away part of the table. Section 6.2 studies the methods that use nothing but such comparisons and grades them by how many they make.

Each such method is a binary tree whose internal nodes are comparisons and whose external nodes are failed searches. This chapter of C6 builds that tree once and draws three facts from it: the cost of a search is a path length, the mean cost of a success and the mean cost of a failure determine each other (Hibbard's relation), and counting external nodes gives a lower bound on the worst case. The chapters on Sections 6.2.1 to 6.2.4 then use the tree for each method in turn. The proofs are induction on trees and a little logarithm, so P4 and P5 are enough.
