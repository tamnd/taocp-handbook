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

The rating says how long an exercise takes but not what it takes, and two exercises rated 22 may need quite different preparation. That is the job of the letters M and HM, which may stand in front of a rating. They say nothing about time; they say which kind of knowledge the exercise calls on, and so which background to bring to it.

### The marker M

M marks a mathematical exercise, one that asks for more mathematics than a reader needs who only wants to program the algorithms. Typically it asks for a proof, an identity or a count. A reader who studies TAOCP for its programs can leave the M exercises aside, but a reader who wants to follow the analyses must do many of them.

They are not a small minority. In the edition `c97f505` of the map, 2,288 of the 5,372 exercise nodes of Volumes 1 to 4B carry the marker M, and so do most of the exercises of Section 1.2. The background for them is P1, which teaches proof and induction, and P2, which teaches the sums, the integer functions and the special numbers of Section 1.2.

**Example P0.2.11.** An M exercise may ask how far a theory extends. Exercise 1.2.4-24, rated M20, asks which laws of congruence of the section survive when the integers are replaced by real numbers. It needs the definition of $x \bmod y$ for real $y$, a careful split into cases, and a counterexample wherever a law fails; P2 Ch. 4 and Ch. 5 supply the tools.

**Example P0.2.12.** More often an M exercise is a careful computation. Exercise 1.2.3-15, rated M22, asks for a closed form of a sum by a method of the section, and it needs nothing beyond algebra done with care, which is typical of an M exercise in the twenties.

### The marker HM

HM marks an exercise that needs higher mathematics: calculus, real or complex analysis, or other mathematics that the book does not develop. The marker is about the kind of knowledge, not about difficulty, so an HM exercise can be rated as low as 15 when it needs only one fact of calculus.

In the same edition 614 exercise nodes carry the marker HM, and many of them concern asymptotics, infinite series and integrals. Their background is P5, which teaches asymptotics and the complex analysis that the analysis of algorithms uses, together with P3 for generating functions.

**Example P0.2.13.** Sometimes the higher mathematics is the whole point. Exercise 1.2.3-5, rated HM20, asks you to prove a rule for sums when the sums are infinite series. The algebra is easy; what the exercise tests is whether you use the definition of a convergent series and its limit correctly.

**Example P0.2.14.** In other HM exercises the analysis is a tool for a combinatorial result. Exercise 1.2.6-38, rated HM30, gives a formula with cosines for a sum of binomial coefficients, and the proof needs complex numbers and roots of unity; Section 2.6 plans an attack on it.

### Exercises with no marker

An exercise with no letter is about programs, algorithms or the text itself. Many ask you to write a program, modify an algorithm or explain a step, and a few ask for your opinion; read them as a programmer would.

**Example P0.2.15.** A typical unmarked exercise of Section 1.3.2 asks for a short MIX program. Its background is P7, and the MIX simulator of the learner kit lets you test the program instead of only reading it.

**Example P0.2.16.** Some unmarked exercises have no formal content at all, such as one that asks why an algorithm needs a certain step and is answered in a sentence or two. The map gives such an exercise the kind `informal` (Section 2.5).
