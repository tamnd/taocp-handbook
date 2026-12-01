# Euler-Maclaurin summation

Chapter 2 gave expansions of functions. This chapter gives the tool that produces them for sums. A sum $\sum_{k=a}^{b} f(k)$ is close to the integral $\int_a^b f(x)\,dx$, and the difference is a short series of terms at the two ends of the interval plus a remainder that is an integral. The series has the Bernoulli numbers as coefficients, and it is the source of the expansions of $H_n$, $\ln n!$ and the sums of powers that TAOCP uses throughout.

Section 3.1 defines the Bernoulli polynomials by a generating function and proves their rules: the derivative, the difference, the symmetry and the values at $0$ and $1$. It then defines the periodic function $\bar B_m(x) = B_m(x - \lfloor x \rfloor)$, finds its Fourier series and proves the bounds on $B_{2r}$ that decide the size of every remainder in the chapter.

Section 3.2 proves the summation formula with the remainder $(-1)^{p+1}\int \bar B_p f^{(p)}/p!$ by repeated integration by parts. A second theorem shows that the remainder has the sign of the first omitted term and is smaller than it when two derivatives of $f$ keep a constant sign. A third theorem gives the form for an interval that ends at infinity, which is the form that the applications need.

Section 3.3 applies the formula to $H_n$, to the tail of $\sum 1/k^2$, to $\ln n!$ with the constant $\frac12 \ln 2\pi$, to $\sum \sqrt{k}$ and to $\sum k \ln k$. It shows that the series of every such expansion diverges, and that the best truncation has an error of about $e^{-2\pi n}$ for $H_n$.

The chapter follows TAOCP Section 1.2.11.2 and the spine texts GKP94 Section 9.5, dBr81 Section 3.6 and GrKn90 Section 2.2. It assumes Chapters 1 and 2 and the generating functions of P3. Chapters 4 to 6 use the formula for the sums that carry a peak, and P5 Chapter 11 uses it to continue the Mellin transform.
