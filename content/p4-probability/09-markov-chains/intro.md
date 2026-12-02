# Markov chains and the statement of an average

Many algorithms keep a small amount of memory and change it at random: a counter that is reset by a bad toss, a pointer that moves one step to the left or to the right, a table of free blocks, the last value of a random number generator. When the next step depends only on the present state and on fresh random choices, the whole run is a Markov chain, and a handful of questions about it have exact answers. Where does the state settle in the long run? How many steps does it take to reach a given state? What does the average over all runs actually mean?

The first two sections answer the first two questions for finite chains. A chain has a transition matrix, its powers give the law after any number of steps, and a regular chain forgets its start at a geometric rate and approaches a unique stationary distribution; the gambler's ruin is the first absorbing example. The expected time to reach a set of states is the unique solution of a linear system, and this settles the duration of the ruin, the walk on a path and on a cycle, and the randomized search for a satisfying assignment of a 2-SAT formula, whose expected time is at most $n^2$.

The third section turns to algorithms: the wait for a run of heads, a first-fit allocator whose long-run behaviour is computed exactly for small memories, and the linear congruential generator seen as a deterministic chain, where a stationary distribution turns out not to be randomness. The last section is about what an average claims. A mean and a variance are statements about a model, and the same loop has different means over permutations and over sequences with repeated values.

The chapter serves TAOCP Section 1.2.10 for the analysis of an average, Section 2.5 for the dynamic storage allocation, and Section 3.2.1 for the generators. The exact computations use only matrices of small order. The spectral theory of a transition matrix is not needed, and the proofs use the contraction of total variation and the geometric tail of a hitting time instead.

The chapter assumes Chapters 1 to 4 of this volume, and from P2 the chapters on matrices and on series.
