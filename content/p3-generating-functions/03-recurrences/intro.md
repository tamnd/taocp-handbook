# Solving recurrences

A recurrence defines a sequence by its earlier terms, and that is a poor way to learn anything about the later ones: to find the thousandth Fibonacci number the definition asks for the first nine hundred ninety-nine. Multiply the recurrence by $z^n$ and sum, and it becomes one equation for the generating function, an equation that can often be solved with the operations of Chapters 1 and 2. Three kinds of recurrence cover most of what TAOCP needs.

Constant coefficients, as in the Fibonacci recurrence, give a generating function that is a quotient of two polynomials; partial fractions then split it into powers of the roots, and the closed form follows. Polynomial coefficients, as in the recurrence of the central binomial coefficients, give a differential equation, because multiplying the $n$th coefficient by $n$ is differentiation; four steps turn the recurrence into that equation. Convolution recurrences, as in the recurrence of the Catalan numbers, give an equation in which the series is squared, and the formula for the root of a quadratic produces the coefficients.

TAOCP Sections 1.2.8, 1.2.9 and 1.2.10 use these tools: the closed form of the Fibonacci numbers and the generating function of a recurrence are the standard ways to analyse an algorithm there. The chapter reads with Sections 7.1, 7.3 and part of 7.4 of *Concrete Mathematics*. How fast the coefficients grow is a question for the analytic chapters of P5, and Section 3.3 gives only elementary bounds.

The chapter assumes Chapters 1 and 2 and P2 Chapters 6, 7 and 10. The complex roots of a polynomial appear in Section 3.1, and the closed forms use them as numbers; no analysis is needed.
