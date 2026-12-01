---
title: Three exercises at three ratings
sources: [Knu97]
requires: [P0.1]
level: guide
status: drafted
drafted_by: writer@claude-opus-5-5
reviewed_by: []
---
## Three exercises at three ratings

This section plans an attack on three exercises of Section 1.2.6 of Volume 1. They have the ratings 05, M25 and HM30. Open your copy at the exercises of Section 1.2.6 and read each one before you read its plan here. The plans stop before the solution. The solutions are in X1.

### Exercise 1.2.6-5, rated 05, recommended

**What it asks.** It links a power of 11 with a row of Pascal's triangle. The kind is K1: you explain why a fact holds.

**The plan.** The rating 05 says that the answer is one idea from the section. The section is about binomial coefficients, so look for the binomial theorem. Write $11 = 10 + 1$ and expand $(10 + 1)^n$. Each term is a binomial coefficient times a power of 10.

**The check.** The row of Pascal's triangle for $n = 4$ is 1, 4, 6, 4, 1. Read it as the digits of a number. Then compute $11^4$ by hand.

**Example P0.2.27.** Try the same idea for $n = 5$. The row is 1, 5, 10, 10, 5, 1, and $11^5 = 161051$. The digits do not match the row, because 10 is not one digit. The terms carry into the next place. A good answer to the exercise says for which $n$ the simple reading works, and why.

**Time.** One or two minutes. If you need more, read the binomial theorem of Section 1.2.6 again. P2 Ch. 6 teaches it with a full proof.

### Exercise 1.2.6-10, rated M25, recommended

**What it asks.** It asks for three congruences that binomial coefficients satisfy modulo a prime $p$. The kind is K1, in three parts.

**The plan.** The rating M25 says: average length, but one real idea. The marker M says that the idea is mathematical. The section gives the factorial formula and the addition formula. The idea is to look at which factors of a factorial are multiples of $p$, or to use the addition formula with induction on the lower index.

**The check.** Take $p = 5$. The row $n = 5$ of Pascal's triangle is 1, 5, 10, 10, 5, 1. Every inner entry is a multiple of 5. The row $n = 4$ is 1, 4, 6, 4, 1, and modulo 5 this is 1, 4, 1, 4, 1, that is, $1, -1, 1, -1, 1$. Such numbers suggest the statements and test your proof.

**Example P0.2.28.** Take $n = 12$ and $p = 5$. Then $\binom{12}{5} = 792$, and $792 \bmod 5 = 2$. Also $\lfloor 12/5 \rfloor = 2$. A small case of this kind tests one of the three parts. Before you write a proof, test each part on two or three such cases.

**Time.** About half an hour for a prepared reader, so plan an hour. P2 Ch. 5 (congruences and Fermat's theorem) and P2 Ch. 6 (binomial coefficients) give the background.

### Exercise 1.2.6-38, rated HM30

**What it asks.** It gives a formula with cosines for the sum of every $m$th binomial coefficient of a row: the terms $\binom{n}{k}$, $\binom{n}{k+m}$, $\binom{n}{k+2m}$, and so on. The kind is K1.

**The plan.** The marker HM says that the proof needs mathematics outside the book; here, complex numbers. The rating 30 says that you need an idea and some work. The idea is to average $(1 + \omega)^n$ over the $m$th roots of unity $\omega$. The average keeps exactly the terms whose index has the right residue modulo $m$. Then write $1 + \omega$ in polar form, and pair each root with its complex conjugate. The cosines come from these pairs.

**The check.** Start with $m = 2$ and $k = 0$. Add $(1 + 1)^n$ and $(1 - 1)^n$, and divide by 2. You get the sum of the even entries of row $n$, which is $2^{n-1}$ for $n \ge 1$. Next take $m = 3$. For $n = 4$, the three sums are $\binom{4}{0} + \binom{4}{3} = 5$, $\binom{4}{1} + \binom{4}{4} = 5$ and $\binom{4}{2} = 6$. Any formula that you derive must give 5, 5 and 6.

**Example P0.2.29.** For $n = 4$, $m = 3$ and $k = 0$, the cube roots of unity are $1$, $\omega$ and $\bar\omega$, with $1 + \omega = e^{i\pi/3}$. So $(1 + \omega)^4 + (1 + \bar\omega)^4 = 2\cos(4\pi/3) = -1$. The average is $(16 - 1)/3 = 5$. This agrees with the count above.

**Time.** Two hours or more. Spread it over two sessions. P3 teaches the averaging over roots of unity, and P5 teaches the complex numbers that it uses.

### What the three plans have in common

Each plan did four things before any proof:
1. It read the rating and the marker, and chose a time.
2. It named the kind, so it knew what a finished answer looks like.
3. It named one tool from the section or from a P volume.
4. It computed small cases, to test the question and later the answer.

Use the same four steps on every exercise.

### Things to try

1. Pick five exercises of Section 1.2.3 with different ratings. For each, write the band, the marker and the time that you plan to give it (Sections 2.1 and 2.2).
2. Find three recommended exercises in Section 1.2.4. Work the one with the lowest rating. P2 Ch. 4 and Ch. 5 teach the background.
3. For one M exercise of Section 1.2.6, compute the quantity for $n = 0$ to 4 before you start. P2 Ch. 6 and Ch. 7 teach the identities.
4. Find an exercise rated 46 or more in Volume 1, and find out on the site whether it is still open. Chapter 5 shows how to search the site.
5. Name the kind (K1 to K9 or informal) of five exercises of Section 1.2.10 (Section 2.5). P4 teaches the probability that those exercises use.
