# Section 5.4: solutions

The four exercises of Section 5.4 introduce external sorting on tapes. Exercise 1 explains why the internal sort that makes the initial runs is kept, by counting passes. Exercise 2 writes out the tape contents of a balanced merge on three tapes, and compares the number of passes with four tapes. Exercise 3 proves the pass counts of the balanced $(P,T-P)$-way merge, with the exact count for $T=2P$ and the asymptotic count in general. Exercise 4 finds the value of $P$ that makes $P(T-P)$ largest.

Ratings of all four exercises: 1 (15), 2 (10), 3 (20), 4 (HM15). Start with Exercise 2 (10), then 1 (15) and 4 (15), then 3 (20). Exercise 4 gives the best split of tapes, which Exercise 3 makes precise through the effective power of the merge. Exercise 2 shows the cost of having only three tapes, where a copy pass must follow every merge pass.
