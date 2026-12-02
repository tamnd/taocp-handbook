---
title: Three exercises at three ratings
sources: [Knu97]
requires: [P0.1]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Three exercises at three ratings

Signs read in the abstract are soon forgotten, so it pays to watch them at work. Section 1.2.6 of Volume 1 has three exercises that span the scale: 1.2.6-5, rated 05, 1.2.6-10, rated M25, and 1.2.6-38, rated HM30. Open your copy at the exercises of that section and read each one before its plan below. Each plan stops where the solution would begin; the solutions are in X1.

### Exercise 1.2.6-5, rated 05, recommended

The exercise links a power of 11 with a row of Pascal's triangle. Its kind is K1, since what it asks for is the reason a fact holds.

A rating of 05 promises that one idea of the section is enough, and a section on binomial coefficients has one obvious candidate, the binomial theorem. Write $11 = 10 + 1$ and expand $(10 + 1)^n$: each term is a binomial coefficient times a power of 10, which is to say a digit in a decimal place. To test the idea, take the row of Pascal's triangle for $n = 4$, which is 1, 4, 6, 4, 1, read it as the digits of a number, and compute $11^4$ by hand.

**Example P0.2.27.** The next row shows the limit of the idea. For $n = 5$ the row is 1, 5, 10, 10, 5, 1, but $11^5 = 161051$, and the digits no longer match the row, because 10 is not a single digit and those terms carry into the next place. A good answer to the exercise therefore says for which $n$ the simple reading works, and why it fails beyond them.

Allow one or two minutes. If you need more, the binomial theorem itself is the gap: reread it in Section 1.2.6, and P2 Ch. 6 teaches it with a full proof.

### Exercise 1.2.6-10, rated M25, recommended

This exercise asks for three congruences satisfied by binomial coefficients modulo a prime $p$. Its kind is K1, in three parts.

The rating M25 sets the expectation: an exercise of average length that turns on one real idea, and the marker says that the idea is mathematical. The section offers two tools, the factorial formula and the addition formula, and each suggests a way in. One can ask which factors of a factorial are multiples of $p$, or use the addition formula with an induction on the lower index.

Before choosing, look at small cases, which both suggest the statements and later test a proof. Take $p = 5$. Row $n = 5$ of Pascal's triangle is 1, 5, 10, 10, 5, 1, and every inner entry is a multiple of 5. Row $n = 4$ is 1, 4, 6, 4, 1, which modulo 5 is 1, 4, 1, 4, 1, that is, $1, -1, 1, -1, 1$.

**Example P0.2.28.** A case with larger numbers is just as easy to test. Take $n = 12$ and $p = 5$: then $\binom{12}{5} = 792$ and $792 \bmod 5 = 2$, while $\lfloor 12/5 \rfloor = 2$. A case like this tests one of the three parts, so before writing any proof, test each part on two or three such cases.

Allow an hour; a prepared reader needs about half that. P2 Ch. 5, on congruences and Fermat's theorem, and P2 Ch. 6, on binomial coefficients, give the background.

### Exercise 1.2.6-38, rated HM30

The exercise gives a formula with cosines for the sum of every $m$th binomial coefficient in a row, the terms $\binom{n}{k}$, $\binom{n}{k+m}$, $\binom{n}{k+2m}$ and so on. Its kind is K1.

Here the marker HM says that the proof needs mathematics from outside the book, in this case complex numbers, and the rating 30 says that it needs both an idea and some work. The idea is to average $(1 + \omega)^n$ over the $m$th roots of unity $\omega$: the average keeps exactly the terms whose index has the right residue modulo $m$ and cancels the rest. The cosines then appear when $1 + \omega$ is written in polar form and each root is paired with its complex conjugate.

The simplest case shows the averaging at work. With $m = 2$ and $k = 0$ the roots are $1$ and $-1$; adding $(1 + 1)^n$ and $(1 - 1)^n$ and dividing by 2 gives the sum of the even entries of row $n$, namely $2^{n-1}$ for $n \ge 1$. For $m = 3$ and $n = 4$ the three sums are $\binom{4}{0} + \binom{4}{3} = 5$, $\binom{4}{1} + \binom{4}{4} = 5$ and $\binom{4}{2} = 6$, so whatever formula you derive must give 5, 5 and 6 there.

**Example P0.2.29.** The averaging reproduces the first of those values. For $n = 4$, $m = 3$ and $k = 0$ the cube roots of unity are $1$, $\omega$ and $\bar\omega$, with $1 + \omega = e^{i\pi/3}$. So $(1 + \omega)^4 + (1 + \bar\omega)^4 = 2\cos(4\pi/3) = -1$, and the average is $(16 - 1)/3 = 5$, as the direct count says.

Allow two hours or more, spread over two sessions. P3 teaches the averaging over roots of unity, and P5 the complex numbers it uses.

### What the three plans have in common

The three exercises range from a minute or two to several hours, yet each plan did the same four things before any proof:
1. It read the rating and the marker, and chose a time.
2. It named the kind, so that it knew what a finished answer looks like.
3. It named one tool from the section or from a P volume.
4. It computed small cases, to test the question and later the answer.

Those four steps are worth making a habit on every exercise.

### Things to try

1. Pick five exercises of Section 1.2.3 with different ratings. For each, write the band, the marker and the time that you plan to give it (Sections 2.1 and 2.2).
2. Find three recommended exercises in Section 1.2.4. Work the one with the lowest rating. P2 Ch. 4 and Ch. 5 teach the background.
3. For one M exercise of Section 1.2.6, compute the quantity for $n = 0$ to 4 before you start. P2 Ch. 6 and Ch. 7 teach the identities.
4. Find an exercise rated 46 or more in Volume 1, and find out on the site whether it is still open. Chapter 5 shows how to search the site.
5. Name the kind (K1 to K9 or informal) of five exercises of Section 1.2.10 (Section 2.5). P4 teaches the probability that those exercises use.
