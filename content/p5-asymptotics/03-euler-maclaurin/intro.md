# Euler-Maclaurin summation

A sum of $f(1), \dots, f(n)$ is hard to read off from its terms, while the integral of $f$ is often easy, and the question is how far apart the two are. The difference between $\sum_{k=a}^{b} f(k)$ and $\int_a^b f(x)\,dx$ is a short series of terms at the two ends of the interval, with the Bernoulli numbers as coefficients, plus a remainder that is itself an integral. From it come the expansions of $H_n$, of $\ln n!$ and of the sums of powers that TAOCP uses throughout.

The series arises by integrating by parts again and again, which closes up only if the functions integrated against have a clean derivative rule. The Bernoulli polynomials, defined by a generating function, have one: differentiation lowers the index by one. Their periodic form $\bar B_m(x) = B_m(x - \lfloor x \rfloor)$ runs over all the unit intervals at once, and its Fourier series gives the bounds on $B_{2r}$ that decide how large every remainder in the chapter can be.

The formula then takes one integration by parts for each order, with the remainder $(-1)^{p+1}\int \bar B_p f^{(p)}/p!$. A sign argument shows when this remainder is smaller than the first omitted term and has its sign, which needs two derivatives of $f$ to keep their sign. For a sum with no right end, the form for an interval that ends at infinity leaves an unknown constant to be found by other means.

The applications are $H_n$ with Euler's constant, the tail of $\sum 1/k^2$, Stirling's series with the constant $\frac12 \ln 2\pi$, and the sums of $\sqrt k$ and of $k \ln k$. Each series diverges, and for $H_n$ the best truncation has an error of about $e^{-2\pi n}$.

The chapter follows TAOCP Section 1.2.11.2 and the spine texts GKP94 Section 9.5, dBr81 Section 3.6 and GrKn90 Section 2.2. It assumes Chapters 1 and 2 and the generating functions of P3. Chapters 4 to 6 use the formula for the sums that carry a peak, and P5 Chapter 11 uses it to continue the Mellin transform.
