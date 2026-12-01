# The operations and their meaning

Chapter 1 gave the sum, the product and the quotient of series. This chapter adds the operations of calculus and of substitution, and it shows what each one does to the sequence of coefficients. A reader who knows the dictionary of this chapter can read a generating-function argument in TAOCP line by line, and can write one for a new sequence.

Section 2.1 defines the derivative and the integral of a series, with the rules of calculus, and the series $e^z$ and $\ln$. The derivative turns $a_{n+1}$ into $(n+1) a_{n+1}$, so it multiplies a coefficient by its index. The section uses it to find the generating functions of the harmonic numbers and of the sums $\sum k H_k$. Section 2.2 defines the composition $G(H(z))$ of two series, and uses it for the change of $z$, for the even and odd parts of a series and for the filter by the roots of unity, which picks every $m$th coefficient. Section 2.3 uses the product of series to prove the identities of Vandermonde type, the sum of the squares of the binomial coefficients, the generating function of the central binomial coefficients and the binomial transform.

The chapter follows the operations D and E of TAOCP Section 1.2.9, the known series of the harmonic numbers and the Stirling-type series that follow them, and the filter of the extraction of every $m$th term. It reads with Sections 7.2 and 7.3 of *Concrete Mathematics*.

The chapter assumes Chapter 1 and P2. The binomial coefficients with a real upper index come from P2 Chapter 6, and the harmonic numbers from P2 Chapter 9. The roots of unity use complex numbers, in one theorem of Section 2.2 only.
