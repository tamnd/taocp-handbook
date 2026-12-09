# Asymptotic series and expansions

Chapter 1 gave a language for one-term statements such as $f = O(g)$ and $f \sim g$. A reader who analyses an algorithm wants more: a formula with several terms, each smaller than the one before, and an error that is known. The tool is the asymptotic expansion, a series whose partial sums approximate a function better and better as the variable grows, even when the series diverges for every value of the variable.

To say what "each smaller than the one before" means, an expansion is written against a scale of comparison functions, and the coefficients turn out to be unique. A convergent series in $1/x$ is the easy case. The series for the integrals $e^x \int_x^\infty e^{-t}\,dt/t$ and $\int_0^\infty e^{-xt}\,dt/(1+t^2)$ are the first examples of a divergent series that is still an expansion, and they raise the question of how accurate such a series can be at a fixed $x$: stopping at the smallest term gives an error smaller than that term, whose size at $x = 10$ is computed.

Expansions can be combined. Sums, products, quotients and compositions of expansions are expansions, with coefficients given by the rules of formal power series from P3, and termwise integration is allowed. Termwise differentiation is not allowed in general; a counterexample shows why, and a hypothesis repairs it.

Many cost formulas are only implicit: the solution of $f(x) = n$ for large $n$, or a recurrence. The method is bootstrapping: a crude bound is put back into the equation to give a better bound, and the step is repeated. It is applied to the Lambert function, to the root of $x \ln x = n$ and to the recurrence $a_{n+1} = a_n + 1/a_n$, each to several terms and checked at high precision.

The notation follows TAOCP Sections 1.2.11.1 and 1.2.11.3, and the spine texts are GKP94 Chapter 9, dBr81 Chapters 2 and 3 and GrKn90 Section 2.1. The chapter assumes Chapter 1 and P3, in particular the product and the quotient of formal power series. Chapters 3 to 6 use its expansions without a reference, and Chapter 3 gives the most important family of them.
