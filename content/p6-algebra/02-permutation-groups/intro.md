# Permutation groups and actions

Shuffling a deck, relabeling the vertices of a graph and rearranging the records of a file are all permutations, and the permutations of a set form a group. Chapter 1 met the six permutations of three letters; the question now is what can be said about all of them at once. The answer starts from cycles. A permutation written as disjoint cycles shows its order, its parity and its conjugacy class at a glance, counting the permutations of each cycle type takes one short argument, and the least number of exchanges that sorts a permutation is $n$ minus its number of cycles, so the cycle form also measures disorder.

A group is seldom met alone; it comes as the symmetries of something, and that is the idea of an action. Counting the points that an element leaves fixed gives the number of orbits, and this one lemma counts necklaces, bracelets and colorings of a cube without listing them. The same method shows that a group whose order is divisible by a prime $p$ has an element of order $p$.

Finally the maps between groups themselves come into view. The kernel of a homomorphism is a normal subgroup, the cosets of a normal subgroup form a quotient group, and the first isomorphism theorem identifies the quotient by the kernel with the image. Cayley's theorem then closes the circle: every finite group is a group of permutations, so nothing is lost by studying permutations alone.

TAOCP Volume 1, Section 1.3.3, multiplies permutations in the cycle form and counts the cycles. Volume 3, Sections 5.1.1 and 5.1.2, define the inversions of a permutation and the canonical cycle form, and Section 7.2.1.2 of Volume 4 generates all permutations of a set. Orbit counting is the base of the enumeration methods that P3 treats with generating functions.

The chapter assumes Chapter 1: groups, subgroups, cosets, the theorem of Lagrange, orders of elements and homomorphisms. It uses no other algebra.
