# The operations and their meaning

Adding and multiplying series is not enough for many problems, which also call for the derivative, for substituting one series into another, and for extracting part of a series. This chapter supplies these operations and says, for each, what it does to the sequence of coefficients. With that dictionary a generating-function argument in TAOCP can be read line by line, and one for a new sequence can be written.

The derivative is the first operation. It turns the coefficient $a_{n+1}$ into $(n+1) a_{n+1}$, so it multiplies a coefficient by its index, and that is how the generating functions of the harmonic numbers and of sums such as $\sum k H_k$ are found; Section 2.1 develops it, with the integral and the series $e^z$ and $\ln$. Section 2.2 defines the composition $G(H(z))$ of two series, and uses it for changes of $z$, for the even and odd parts of a series, and for the filter by roots of unity, which picks every $m$th coefficient. Section 2.3 returns to the product of series and proves identities of Vandermonde type: the sum of squares of binomial coefficients, the generating function of the central binomial coefficients, and the binomial transform.

The chapter follows the operations D and E of TAOCP Section 1.2.9, the known series of the harmonic numbers and the series that follow them, and the filter that extracts every $m$th term. It reads alongside Sections 7.2 and 7.3 of *Concrete Mathematics*.

Chapter 1 and P2 are assumed. Binomial coefficients with a real upper index come from P2 Chapter 6, and the harmonic numbers from P2 Chapter 9. Complex numbers appear in one theorem only, the filter by roots of unity in Section 2.2.
