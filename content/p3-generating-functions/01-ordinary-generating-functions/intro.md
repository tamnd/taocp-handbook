# Formal power series and ordinary generating functions

This chapter teaches the central tool of the volume. A generating function packs a whole sequence of numbers into one object that can be added, multiplied and inverted. A reader who can do this finds closed forms, solves recurrences and counts structures with a few lines of algebra. TAOCP uses the tool from Section 1.2.8 on, and it defines it in Section 1.2.9.

Section 1.1 builds the ring of formal power series. A series here is a sequence with a product, and no question of convergence arises. The section proves that the series form a commutative ring, finds which series have an inverse, and proves the geometric series and the series of $1/(1-z)^m$. Section 1.2 defines the generating function of a sequence, proves the first operations (the sum, the scaling of $z$, the shift and the partial sums) and collects the known series of TAOCP Section 1.2.9. Section 1.3 uses the product of series to count: compositions of an integer, the change of money, the throw of dice and the strings without a forbidden pattern.

The chapter follows the first part of TAOCP Section 1.2.9, the operations A to D and the list of known series. It reads with Chapter 7 of *Concrete Mathematics* and with the first chapters of Wilf, *generatingfunctionology*. The operations that need a derivative or a composition, the extraction of the terms $a_{mn}$ and the exponential generating functions come in Chapters 2 and 4.

The chapter assumes P2: the sums and the laws of Chapter 1, the binomial coefficients of Chapter 6, and the Fibonacci numbers of Chapter 10 for the examples. It assumes no analysis. Every identity of the chapter is an identity between sequences of numbers, and a computer can check it term by term.
