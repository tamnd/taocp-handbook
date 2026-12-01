# Solving recurrences

A recurrence defines a sequence by its earlier terms. A generating function turns the recurrence into an equation for one series, and the equation can often be solved with the operations of Chapters 1 and 2. This chapter does this for three families of recurrences.

Section 3.1 treats the recurrences with constant coefficients, such as the one of the Fibonacci numbers. The generating function is a quotient of two polynomials, and partial fractions give the closed form with the powers of the roots. Section 3.2 treats the recurrences with polynomial coefficients, such as the one of the central binomial coefficients. Here the generating function satisfies a differential equation, and four steps turn the recurrence into the equation. Section 3.3 treats the recurrences of convolution type, such as the one of the Catalan numbers. Here the generating function satisfies a quadratic equation, and the formula for its root gives the coefficients.

The chapter serves TAOCP Sections 1.2.8, 1.2.9 and 1.2.10, where the closed form of the Fibonacci numbers and the generating function of a recurrence are the tools of the analysis of an algorithm. It reads with Sections 7.1, 7.3 and part of 7.4 of *Concrete Mathematics*. The growth of the coefficients is the subject of the analytic chapters of P5, and Section 3.3 gives only the elementary bounds.

The chapter assumes Chapters 1 and 2 and P2 Chapters 6, 7 and 10. The complex roots of a polynomial appear in Section 3.1, and the closed forms use them as numbers; no analysis is needed.
