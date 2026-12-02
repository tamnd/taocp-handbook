# Multiway merging and replacement selection

An external sort has two jobs, and both have a neat answer. Merging $P$ sorted runs into one is done with a small tree of matches, so that each output record costs about $\lg P$ comparisons instead of $P-1$. Making the first runs is done by replacement selection, which keeps $P$ records in memory and, on random data, writes runs about $2P$ records long, twice the length that sorting one memory load gives. The tree of losers carries the first job and serves the second as well.

The analysis of the run lengths is where the section turns to probability. Independent copies of one-slot selection, a snowplow clearing a road, and the constant $e$ in the run length $eP$ of natural selection all appear. Tables of exact values and of simulations stand next to the formulas, and the hand runs show each method step by step.
