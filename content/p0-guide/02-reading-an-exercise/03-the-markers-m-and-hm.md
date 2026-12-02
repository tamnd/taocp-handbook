---
title: The markers M and HM
sources: [Knu97]
requires: [P0.1]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The markers M and HM

A rating can have a letter in front of it, M or HM. The letters say nothing about the time; they say what kind of knowledge the exercise needs, and so which background to bring.

### The marker M

M marks a mathematical exercise, one that asks for more mathematics than a reader needs who only wants to program the algorithms. It often asks for a proof, an identity or a count. A reader who studies TAOCP for the programs can leave the M exercises out, and a reader who wants the analyses must do many of them.

In Volumes 1 to 4B, 2,301 of the 5,359 exercises have the marker M (spec 03.6), and in Section 1.2 most exercises have it. The background for them is P1 and P2: P1 teaches proof and induction, and P2 teaches the sums, the integer functions and the special numbers of Section 1.2.

**Example P0.2.11.** Exercise 1.2.4-24 is rated M20. It asks how far the laws of congruence of the section extend from integers to real numbers. You need the definition of $x \bmod y$ for real $y$, a careful case split, and a counterexample where a law fails. P2 Ch. 4 and Ch. 5 give the tools.

**Example P0.2.12.** Exercise 1.2.3-15 is rated M22 and asks for a closed form of a sum by a method of the section. It needs only algebra, but done carefully, and this is a typical M exercise of the 20 band.

### The marker HM

HM marks an exercise that needs higher mathematics: calculus, real or complex analysis, or other mathematics that the book does not develop. HM does not mean hard, since an HM exercise can be rated 15 if it needs only one fact of calculus.

In Volumes 1 to 4B, 615 exercises have the marker HM (spec 03.6), most of them about asymptotics, infinite series and integrals. The background is P5, with P3 for generating functions; P5 teaches asymptotics and the complex analysis that the analysis of algorithms uses.

**Example P0.2.13.** Exercise 1.2.3-5 is rated HM20. It asks you to prove a rule for sums when the sums are infinite series, so you need the definition of a convergent series and of its limit. The algebra is easy, and the point is the analysis.

**Example P0.2.14.** An exercise rated HM30 in Section 1.2.6 gives a formula with cosines for a sum of binomial coefficients. It needs complex numbers and roots of unity, and Section 2.6 plans an attack on it.

### Exercises with no marker

An exercise with no letter asks about programs, algorithms or the text. Many ask you to write a program, change an algorithm or explain a step, and some ask for your opinion. Read them as a programmer would.

**Example P0.2.15.** An exercise with no marker in Section 1.3.2 asks for a short MIX program. The background is P7, and you can check the program in the MIX simulator of the learner kit.

**Example P0.2.16.** An exercise with no marker asks why an algorithm needs a certain step, and the answer is a sentence or two. When such an exercise has no formal content, the map gives it the kind `informal` (Section 2.5).
