# Applications to permutations

A permutation is easy to state and awkward to compute with. Written as a table it is long, and written as cycles it is short but must be multiplied by hand. Section 1.3.3 asks how a program should do this work, and uses the answer to practise the analysis of MIX programs.

The first problem is a product of cycles that overlap, such as $(a\,b\,c)(a\,b)(d\,e)$, which has to be rewritten as disjoint cycles. Two algorithms solve it, one by repeated scans of the formula and one by a single scan with a table, and the two MIX programs differ in running time by a large factor. The second problem is to invert a permutation inside its own array. Two more algorithms do it, one with signs as marks and one with chains of links, and the contrast between a constant cost per entry and a cost of order $n \ln n$ is worked out exactly.

The section ends by turning to random permutations. Once the cycles are written in a canonical order, they become the left-to-right minima of a linear arrangement, and the number of cycles has mean $H_n$. The number of fixed points behaves differently: its mean and its variance are both $1$ for every $n \ge 2$, and the principle of inclusion and exclusion explains why.

This chapter proves each claim in full and checks each count and each running time on a small input.
