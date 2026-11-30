# Divisibility, primes, gcd and congruences

This chapter gives the number theory that Volume 1 uses. The first algorithm of TAOCP is Euclid's algorithm in Section 1.1, and its extended form is the first example of a proof by assertions in Section 1.2.1. Section 1.2.4 states four laws of congruences and Fermat's theorem. Section 1.2.5 gives the exponent of a prime in $n!$, and Section 1.2.8 finds the greatest common divisor of two Fibonacci numbers. The book proves most of these facts in a few lines and assumes the rest. This chapter proves all of them in full.

Section 5.1 starts from division with remainder. It defines the greatest common divisor, proves that Euclid's algorithm computes it, and extends the algorithm so that it also writes the divisor as a combination of the two inputs. Section 5.2 is about primes: the factorization of an integer into primes exists and is unique, there are infinitely many primes, and a short formula gives the exponent of a prime $p$ in $n!$. Section 5.3 is about congruences. It proves the laws of Section 1.2.4, solves linear congruences and proves the Chinese remainder theorem. Section 5.4 proves the theorems of Fermat, Euler and Wilson, and studies Euler's function $\varphi$.

The chapter uses the floor function and the binary operation $\bmod$ of Chapter 4. Recall from Section 4.3 that for integers $a$ and $m$ with $m > 0$, the remainder $a \bmod m = a - m \lfloor a/m \rfloor$ is an integer in the range $0 \le a \bmod m < m$. The reader also needs proof by induction (P1) and the well ordering of the nonnegative integers: each nonempty set of nonnegative integers has a least element.

The chapter reads with Chapter 4 of *Concrete Mathematics* (GKP94, Sections 4.1 to 4.9). That book goes further, to the Stern-Brocot tree and the Möbius function. Those topics are not needed for Volume 1, and this chapter leaves them out. Chapter 10 uses the results of Section 5.1 again for the Fibonacci numbers, and P6 builds on all four sections.

All results here are about integers. The letters $a$, $b$, $c$, $d$, $k$, $m$, $n$, $q$, $r$, $x$ and $y$ stand for integers, and $p$ stands for a prime, unless the text says otherwise.
