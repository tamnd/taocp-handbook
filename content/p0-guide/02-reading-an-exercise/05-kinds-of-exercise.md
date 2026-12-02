---
title: The kinds of exercise
sources: [Knu97]
requires: [P0.1]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The kinds of exercise

Two exercises with the same rating and the same marker can still ask for different things: one wants a proof, another a program, a third a number. It pays to know which before you start, so the map of the project gives every exercise a kind (spec 06.3). The kind says what you are to produce, whether a proof, a value, an estimate, an algorithm, a program, an analysis, a computation, or the state of a research problem. It also fixes the form of the exercise's Lean statement, which Chapter 4 shows; for the reader, it says what a finished answer looks like.

### The ten kinds

| Kind | The exercise asks you to | What you hand in | What a check looks like |
|---|---|---|---|
| K1 prove | prove a stated fact | a proof | each step follows; small cases agree |
| K2 decide | answer yes or no | the answer and a proof or a counterexample | the counterexample is small and checkable |
| K3 find a value | find a number, a set or a closed form | the value and a proof | the value agrees with a computation for small $n$ |
| K4 find an estimate | find an asymptotic form or a bound | the main term, the error term and a proof | the estimate agrees with exact values for large $n$ |
| K5 design an algorithm | give a method with a cost | the method, its proof and its cost | a run on small inputs; the cost is as asked |
| K6 write a program | write a MIX or MMIX program | the program and its time | a run in the simulator |
| K7 analyze | find a mean, a variance or a distribution | the formula and a proof | an average over all small inputs |
| K8 compute by machine | find a value by a large computation | the value and a certificate | another program agrees |
| K9 research | solve an open problem | the state of the problem | a dated survey of what is known |
| informal | discuss, recall history, give an opinion | a short text | none |

An exercise in several parts has a kind for each part. "Write a program, then find its running time" has two: K6 for the program and K7 for the time.

**Example P0.2.21.** The kind K1 is the most familiar. "Prove eq. (17) of the section" asks for a proof, and you can check your answer in two ways: each line must follow from the one before, and the identity must hold when you substitute small values.

**Example P0.2.22.** The kind K3 raises the question of what counts as an answer. "Find a closed form for a sum" wants a formula, and a closed form may use powers, factorials, binomial coefficients, harmonic and Fibonacci numbers, floors and ceilings, and logarithms. A sum of $n$ terms, however neatly rewritten, is not a closed form of a sum of $n$ terms, and the fidelity check F4 tests exactly this for the Lean answer (spec 06.6).

### What the kind means for your plan

Since the kind says what the finished answer looks like, it also suggests where to begin.
- For K1 and K2 the work is a proof. Start from the definitions.
- For K3 and K7 the work is a computation and a proof. Start from small cases.
- For K4 the work is an estimate. Find the exact value first when you can, then the main term.
- For K5 and K6 the work is a design. Write the invariant before the code.
- For K8 the work is a program. Plan how a second person can check its output.
- For K9 the work is reading. Find what is known before you try anything.

**Example P0.2.23.** In a K5 exercise the cost is part of the question. An exercise that asks for an algorithm listing all subsets of a set in constant time per subset is not solved by a method that spends time $n$ on each subset, even though that method lists every subset correctly.

**Example P0.2.24.** In a K7 exercise the small cases can be done exhaustively. For the mean number of times a step runs over all $n!$ orders of the input, compute the average for $n = 1$, 2 and 3 by listing every order, only 6 of them for $n = 3$; any formula you derive must reproduce those three averages.

### Informal exercises

A few exercises have no formal content at all: they ask for an opinion, a point of history, or a run of a program on your own computer. The map accepts the kind informal only when two people agree that no faithful formal statement exists, and the handbook answers each such exercise in words.

**Example P0.2.25.** An exercise that asks which algorithm of a chapter you find most surprising is informal. The handbook offers a short discussion, but the answer that matters is your own.

**Example P0.2.26.** The test for informal is strict, and an exercise that sounds informal often is not. One that asks about the speed of "your computer" usually has a formal core about MIX or MMIX; the map takes that core, and the exercise becomes K6 or K7 instead of informal.
