# Networks for sorting

Section 5.3.4 asks how few comparators, and how few levels of comparators, sort $n$ numbers when the comparisons are fixed in advance. A comparator network has no branches, so it fits hardware and parallel machines. This chapter has two parts.

Part 1 defines comparator networks, their size and delay. It proves the zero-one principle, builds Batcher's odd-even merging network and sorting network with their counts and delays, and builds the bitonic sorter with a proof. Every network is run on all zero-one inputs by a program, and the run is in the text. The exercises 1 to 16 are listed.

Part 2 gives the best known small sorting networks with their exhaustive zero-one runs, the delay table, the lower bound on merging networks, and the selection networks of Alekseev with the lower bound $(n-t)\lceil\lg(t+1)\rceil$. It lists the exercises 17 to 68.
