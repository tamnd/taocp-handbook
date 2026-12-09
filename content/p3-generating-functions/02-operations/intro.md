# The operations and their meaning

Adding and multiplying series is not enough for many problems, which also call for the derivative, for substituting one series into another, and for extracting part of a series. Each of these does something simple to the sequence of coefficients, and knowing what it does is the dictionary that lets a generating-function argument in TAOCP be read line by line, and one for a new sequence be written.

The derivative comes first. It turns the coefficient $a_{n+1}$ into $(n+1) a_{n+1}$, so it multiplies a coefficient by its index, and that is how the generating functions of the harmonic numbers and of sums such as $\sum k H_k$ are found; Section 2.1 develops it, with the integral and the series $e^z$ and $\ln$. Substitution is the second operation. Section 2.2 defines the composition $G(H(z))$ of two series, and uses it for changes of $z$, for the even and odd parts of a series, and for the filter by roots of unity, which picks every $m$th coefficient. The product of series is the third, and Section 2.3 returns to it: a sum $\sum_k a_k b_{n-k}$ is a coefficient of a product, which proves identities of Vandermonde type, namely the sum of squares of binomial coefficients, the generating function of the central binomial coefficients, and the binomial transform.

The chapter follows the operations D and E of TAOCP Section 1.2.9, the known series of the harmonic numbers and the series that follow them, and the filter that extracts every $m$th term. It reads alongside Sections 7.2 and 7.3 of *Concrete Mathematics*.

Chapter 1 and P2 are assumed. Binomial coefficients with a real upper index come from P2 Chapter 6, and the harmonic numbers from P2 Chapter 9. Complex numbers appear in one theorem only, the filter by roots of unity in Section 2.2.
