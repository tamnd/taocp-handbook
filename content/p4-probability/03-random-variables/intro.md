# Random variables, expectation and variance

The cost of an algorithm on one input is a number. When the input is random, the cost is a random number. This chapter treats such numbers. A random variable is a function from the outcomes of a probability space to the real numbers. Its mean says what the cost is on average. Its variance says how far the cost is from the mean in a typical run. The two numbers describe an analysis in the form that TAOCP uses throughout.

Section 3.1 defines the random variable, its distribution, the indicator variable and the independence of two variables. Section 3.2 defines the expectation, proves its linearity and the product rule for independent variables, proves the formula by tail sums, and computes the mean of the number of fixed points, of inversions and of left-to-right maxima of a random permutation. Section 3.3 defines the variance and the covariance, proves the rule for the variance of a sum, and computes the variance of the same three counts. Section 3.4 proves the inequalities of Markov and Chebyshev and uses them on the number of left-to-right maxima in a permutation of $1000$ keys.

The chapter serves TAOCP Section 1.2.10, where the counts of the maximum algorithm get their mean and variance, Section 5.1.1 through the mean number of inversions, and Section 5.2.1 through the mean cost of insertion. The Lean statements use the finite average `TAOCP.avg` of the project, and Mathlib for the general measure.

The chapter assumes Chapters 1 and 2 of this volume, the sums of P2 Chapter 1 and the harmonic numbers of P2 Chapter 9. Every number in the text was computed again with exact fractions or by a list of all cases of the small spaces.
