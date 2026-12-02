# Networks for sorting

A comparator network sorts without ever looking at the data: the comparisons are fixed in advance, and the only freedom is which pair of lines each comparator joins. That rigidity is what makes such networks fit hardware and parallel machines, and the question of Section 5.3.4 is how few comparators, and how few levels of comparators, are enough to sort $n$ numbers.

The tools are a short proof that a network sorts every input once it sorts every input of zeros and ones, Batcher's merging and sorting networks and the bitonic sorter, the best known small networks, a lower bound on merging networks, and the selection networks of Alekseev with their matching lower bound $(n-t)\lceil\lg(t+1)\rceil$. Each network in the text is run on every zero-one input, and the runs are shown next to the counts.
