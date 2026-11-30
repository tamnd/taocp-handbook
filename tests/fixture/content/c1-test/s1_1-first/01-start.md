---
title: The start
follows: "1.1"
nodes: [TA0000000A, Algorithm 1.1E]
sources: [Knu97]
reads_with: [GKP94:4.1]
requires: [P0.5, C1.1.2]
level: core
kind: companion
status: reviewed
drafted_by: writer
reviewed_by: [reviewer]
---
## The start

### Overview

The section gives a first algorithm and shows that it stops.

### The ideas

Each step makes the second number smaller, so the steps cannot go on for ever.

### Definitions, results and proofs

**Theorem (Euclid).** For positive integers $m$ and $n$, the algorithm stops, and its result is $\gcd(m, n)$.

Node: TA0000000A · Lean: `TAOCP.Euclid`

*Proof.* The remainder is smaller than $n$ at each step. $\square$

**Definition.** The greatest common divisor of $m$ and $n$ is the largest integer that divides both.

Node: none · Lean: `Nat.gcd`, from Mathlib; the map has no node for this definition

### Algorithms and programs

**Algorithm (Euclid).** For positive integers $m$ and $n$, the algorithm computes $\gcd(m, n)$.

Node: Algorithm 1.1E · Lean: not yet stated

The algorithm divides, keeps the remainder and stops when the remainder is $0$.

### The exercises

| Exercise | Rating | Kind |
|---|---|---|
| 1.1-1 | 10 | K1 |

### Lean

The statement is `TAOCP.Euclid`.

### Notes and history

::: quote
A short quotation for the tests.
:::

The method is old.
