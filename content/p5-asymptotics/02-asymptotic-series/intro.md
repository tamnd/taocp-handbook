# Asymptotic series and expansions

Chapter 1 gave a language for one-term statements such as $f = O(g)$ and $f \sim g$. A reader who analyses an algorithm wants more: a formula with several terms, each term smaller than the one before, and an error that is known. This chapter builds the tool for that purpose, the asymptotic expansion. It is a series whose partial sums approximate a function better and better as the variable grows, even when the series itself diverges for every value of the variable.

Section 2.1 defines the asymptotic scale and the expansion of Poincaré. The coefficients of an expansion are unique, a convergent series is a special case, and the series for the integrals $e^x \int_x^\infty e^{-t}\,dt/t$ and $\int_0^\infty e^{-xt}\,dt/(1+t^2)$ are the first examples of a divergent series that is still an expansion. The section proves that the best accuracy of a divergent series is the size of its smallest term, and it computes this size for $x = 10$.

Section 2.2 gives the calculus of expansions. Sums, products, quotients and compositions of expansions are expansions, and the rule to find the coefficients is the rule of formal power series of P3. Termwise integration is allowed. Termwise differentiation is not allowed in general, and the section gives a counterexample and the extra hypothesis that repairs it.

Section 2.3 solves equations of the type $f(x) = n$ for large $n$. The method is bootstrapping: a crude bound is put back into the equation to give a better bound. The section treats the Lambert function, the root of $x \ln x = n$ and the recurrence $a_{n+1} = a_n + 1/a_n$, each to several terms and with a check at high precision.

The chapter follows the notation of TAOCP Sections 1.2.11.1 and 1.2.11.3 and the spine texts GKP94 Chapter 9, dBr81 Chapters 2 and 3 and GrKn90 Section 2.1. It assumes Chapter 1 and P3, in particular the product and the quotient of formal power series. Chapters 3 to 6 use the expansions of this chapter without a reference, and Chapter 3 gives the most important family of them.
