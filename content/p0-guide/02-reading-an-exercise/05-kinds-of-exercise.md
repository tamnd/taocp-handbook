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

Two exercises with the same rating can ask for very different things, one a proof and another a program. The map of the project therefore gives each exercise a kind (spec 06.3), which says what you are to produce: a proof, a value, an estimate, an algorithm, a program, an analysis, a computation, or the state of a research problem. The kind also fixes the form of the Lean statement, which Chapter 4 shows. For the reader, the kind tells what a finished answer looks like.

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

A multi-part exercise has one kind for each part. "Write a program, then find its running time" has two: K6 for the program and K7 for the time.

**Example P0.2.21.** "Prove eq. (17) of the section" is K1. You hand in a proof, you can check each line of it, and you can test the identity for small values.

**Example P0.2.22.** "Find a closed form for a sum" is K3, and your answer is a formula. A closed form may use powers, factorials, binomial coefficients, harmonic and Fibonacci numbers, floors and ceilings, and logarithms. A sum of $n$ terms is not a closed form of a sum of $n$ terms, and the fidelity check F4 tests this for the Lean answer (spec 06.6).

### What the kind means for your plan

Decide what a finished answer looks like before you start, and the kind tells you where to begin.
- For K1 and K2 the work is a proof. Start from the definitions.
- For K3 and K7 the work is a computation and a proof. Start from small cases.
- For K4 the work is an estimate. Find the exact value first when you can, then the main term.
- For K5 and K6 the work is a design. Write the invariant before the code.
- For K8 the work is a program. Plan how a second person can check its output.
- For K9 the work is reading. Find what is known before you try anything.

**Example P0.2.23.** An exercise asks for an algorithm that lists all subsets of a set in constant time per subset. This is K5, and the cost bound is part of the task: a method that takes time $n$ for each subset does not solve it, even though it lists all subsets.

**Example P0.2.24.** An exercise asks for the mean number of times a step runs, over all $n!$ orders of the input. This is K7. Compute the average for $n = 1$, 2 and 3 by listing all orders; for $n = 3$ there are only 6. Your formula must reproduce these three averages.

### Informal exercises

An exercise is informal when it has no formal content: an opinion, a question of history, or a request to run a program on your own computer. The map accepts the kind informal only when two people agree that no faithful statement exists. The handbook gives an answer in words for each one.

**Example P0.2.25.** An exercise that asks which algorithm of a chapter you find most surprising is informal. The handbook gives a short discussion, and you write your own answer.

**Example P0.2.26.** An exercise that asks about the speed of "your computer" usually has a formal core about MIX or MMIX. The map takes that core, so the exercise is K6 or K7 and not informal.
