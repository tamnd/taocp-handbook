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

The signs of the previous sections become useful when they are applied to real exercises. Here are three exercises of Section 1.2.6 of Volume 1, rated 05, M25 and HM30. Open your copy at the exercises of that section and read each one before reading its plan. The plans stop before the solution, which is in X1.

### Exercise 1.2.6-5, rated 05, recommended

The exercise links a power of 11 with a row of Pascal's triangle. Its kind is K1: you explain why a fact holds.

The rating 05 says that the answer is one idea from the section. The section is about binomial coefficients, so look for the binomial theorem: write $11 = 10 + 1$ and expand $(10 + 1)^n$, so that each term is a binomial coefficient times a power of 10. To check the idea, take the row of Pascal's triangle for $n = 4$, which is 1, 4, 6, 4, 1. Read it as the digits of a number, then compute $11^4$ by hand.

**Example P0.2.27.** Try the same idea for $n = 5$. The row is 1, 5, 10, 10, 5, 1, and $11^5 = 161051$. The digits do not match the row, because 10 is not one digit and the terms carry into the next place. A good answer to the exercise says for which $n$ the simple reading works, and why.

Allow one or two minutes. If you need more, read the binomial theorem of Section 1.2.6 again; P2 Ch. 6 teaches it with a full proof.

### Exercise 1.2.6-10, rated M25, recommended

The exercise asks for three congruences that binomial coefficients satisfy modulo a prime $p$. Its kind is K1, in three parts.

The rating M25 says to expect average length but one real idea, and the marker M says that the idea is mathematical. The section gives the factorial formula and the addition formula. One way in is to ask which factors of a factorial are multiples of $p$; another is to use the addition formula with induction on the lower index.

Small cases suggest the statements and test a proof. Take $p = 5$. The row $n = 5$ of Pascal's triangle is 1, 5, 10, 10, 5, 1, and every inner entry is a multiple of 5. The row $n = 4$ is 1, 4, 6, 4, 1, which modulo 5 is 1, 4, 1, 4, 1, that is, $1, -1, 1, -1, 1$.

**Example P0.2.28.** Take $n = 12$ and $p = 5$. Then $\binom{12}{5} = 792$ and $792 \bmod 5 = 2$, while $\lfloor 12/5 \rfloor = 2$. A small case of this kind tests one of the three parts, so before you write a proof, test each part on two or three such cases.

Allow an hour: a prepared reader needs about half an hour. P2 Ch. 5 (congruences and Fermat's theorem) and P2 Ch. 6 (binomial coefficients) give the background.

### Exercise 1.2.6-38, rated HM30

The exercise gives a formula with cosines for the sum of every $m$th binomial coefficient of a row, the terms $\binom{n}{k}$, $\binom{n}{k+m}$, $\binom{n}{k+2m}$ and so on. Its kind is K1.

The marker HM says that the proof needs mathematics outside the book, here complex numbers, and the rating 30 says that you need an idea and some work. The idea is to average $(1 + \omega)^n$ over the $m$th roots of unity $\omega$, because the average keeps exactly the terms whose index has the right residue modulo $m$. Then write $1 + \omega$ in polar form and pair each root with its complex conjugate; the cosines come from these pairs.

To check, start with $m = 2$ and $k = 0$. Add $(1 + 1)^n$ and $(1 - 1)^n$ and divide by 2, which gives the sum of the even entries of row $n$, namely $2^{n-1}$ for $n \ge 1$. Next take $m = 3$. For $n = 4$ the three sums are $\binom{4}{0} + \binom{4}{3} = 5$, $\binom{4}{1} + \binom{4}{4} = 5$ and $\binom{4}{2} = 6$, and any formula that you derive must give 5, 5 and 6.

**Example P0.2.29.** For $n = 4$, $m = 3$ and $k = 0$, the cube roots of unity are $1$, $\omega$ and $\bar\omega$, with $1 + \omega = e^{i\pi/3}$. So $(1 + \omega)^4 + (1 + \bar\omega)^4 = 2\cos(4\pi/3) = -1$, and the average is $(16 - 1)/3 = 5$, which agrees with the count above.

Allow two hours or more, spread over two sessions. P3 teaches the averaging over roots of unity, and P5 teaches the complex numbers that it uses.

### What the three plans have in common

Each plan did four things before any proof:
1. It read the rating and the marker, and chose a time.
2. It named the kind, so that it knew what a finished answer looks like.
3. It named one tool from the section or from a P volume.
4. It computed small cases, to test the question and later the answer.

Use the same four steps on every exercise.

### Things to try

1. Pick five exercises of Section 1.2.3 with different ratings. For each, write the band, the marker and the time that you plan to give it (Sections 2.1 and 2.2).
2. Find three recommended exercises in Section 1.2.4. Work the one with the lowest rating. P2 Ch. 4 and Ch. 5 teach the background.
3. For one M exercise of Section 1.2.6, compute the quantity for $n = 0$ to 4 before you start. P2 Ch. 6 and Ch. 7 teach the identities.
4. Find an exercise rated 46 or more in Volume 1, and find out on the site whether it is still open. Chapter 5 shows how to search the site.
5. Name the kind (K1 to K9 or informal) of five exercises of Section 1.2.10 (Section 2.5). P4 teaches the probability that those exercises use.
