# Random variables, expectation and variance

The cost of an algorithm on one input is a number, so when the input is random the cost is a random number. A random variable is such a number: a function from the outcomes of a probability space to the real numbers. Two quantities summarise it. The mean says what the cost is on average, and the variance says how far a typical run lies from that average. TAOCP states most of its analyses in exactly these two numbers.

The tool that makes the mean computable is the indicator of an event. A count written as a sum of indicators has a mean that is easy to find, because the mean of a sum is the sum of the means whether or not the terms depend on each other; this is why the mean number of fixed points, of inversions and of left-to-right maxima of a random permutation takes a line or two to find. The variance is harder, since the terms of a sum influence one another, and a sum of variances is correct only when they do not. The covariance measures the influence, and relative ranks show why left-to-right maxima are the lucky case. A mean and a variance are also enough to bound the chance of a large deviation, by the inequalities of Markov and Chebyshev, which the chapter applies to the left-to-right maxima of a permutation of $1000$ keys.

The chapter serves TAOCP Section 1.2.10, where the counts of the maximum algorithm get their mean and variance, Section 5.1.1 through the mean number of inversions, and Section 5.2.1 through the mean cost of insertion.

The chapter assumes Chapters 1 and 2 of this volume, the sums of P2 Chapter 1 and the harmonic numbers of P2 Chapter 9.
