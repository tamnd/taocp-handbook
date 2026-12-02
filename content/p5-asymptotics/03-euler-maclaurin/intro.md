# Euler-Maclaurin summation

A sum of $f(1), \dots, f(n)$ is hard to read off from its terms, and the integral of $f$ is often easy. The difference between $\sum_{k=a}^{b} f(k)$ and $\int_a^b f(x)\,dx$ is a short series of terms at the two ends of the interval, plus a remainder that is itself an integral. The coefficients of the series are the Bernoulli numbers. The formula gives the expansions of $H_n$, of $\ln n!$ and of the sums of powers that TAOCP uses throughout.

The coefficients come first. The Bernoulli polynomials are defined by a generating function, and their rules (the derivative, the difference, the symmetry) are what make repeated integration by parts close up. Their periodic form $\bar B_m(x) = B_m(x - \lfloor x \rfloor)$ has a Fourier series, and that series gives the bounds on $B_{2r}$ that decide how large every remainder in the chapter can be.

The formula follows by integration by parts, with the remainder $(-1)^{p+1}\int \bar B_p f^{(p)}/p!$. A sign argument shows when this remainder is smaller than the first omitted term and has the same sign, which needs two derivatives of $f$ to keep their sign. The form for an interval that ends at infinity is the one that sums need, since it leaves the unknown constant to be found by other means.

The applications are $H_n$ with Euler's constant, the tail of $\sum 1/k^2$, Stirling's series with the constant $\frac12 \ln 2\pi$, and the sums of $\sqrt k$ and of $k \ln k$. Each series diverges, and for $H_n$ the best truncation has an error of about $e^{-2\pi n}$.

The chapter follows TAOCP Section 1.2.11.2 and the spine texts GKP94 Section 9.5, dBr81 Section 3.6 and GrKn90 Section 2.2. It assumes Chapters 1 and 2 and the generating functions of P3. Chapters 4 to 6 use the formula for the sums that carry a peak, and P5 Chapter 11 uses it to continue the Mellin transform.
