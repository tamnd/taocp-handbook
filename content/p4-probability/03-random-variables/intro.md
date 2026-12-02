# Random variables, expectation and variance

The cost of an algorithm on one input is a number, so when the input is random the cost is a random number. A random variable is such a number: a function from the outcomes of a probability space to the real numbers. Its mean says what the cost is on average, and its variance says how far a typical run lies from that average. TAOCP states most of its analyses in exactly these two numbers.

Section 3.1 starts with the random variable, its distribution, the indicator of an event and the independence of two variables. The indicator matters most: a count written as a sum of indicators has a mean that is easy to find. Section 3.2 makes this precise with the expectation, whose linearity and product rule for independent variables give the mean of the number of fixed points, of inversions and of left-to-right maxima of a random permutation. Section 3.3 asks how far a variable strays from its mean, and answers with the variance and the covariance, then computes the variance of the same three counts. Section 3.4 turns mean and variance into bounds on a probability, by the inequalities of Markov and Chebyshev, and applies them to the number of left-to-right maxima in a permutation of $1000$ keys.

The chapter serves TAOCP Section 1.2.10, where the counts of the maximum algorithm get their mean and variance, Section 5.1.1 through the mean number of inversions, and Section 5.2.1 through the mean cost of insertion.

The chapter assumes Chapters 1 and 2 of this volume, the sums of P2 Chapter 1 and the harmonic numbers of P2 Chapter 9.
