---
title: The fidelity battery in plain words
sources: [Knu97]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-opus-5-5
reviewed_by: []
---
## The fidelity battery in plain words

A proof in Lean is checked by a machine. A statement is not. Nothing in Lean can tell whether a statement says what the book says. A statement can be true, proved, and still about the wrong thing. The fidelity battery is the set of checks that the project runs to catch this (spec 06.6). A statement is `faithful` only after it passes them.

### The seven checks

| Check | The question it asks |
|---|---|
| F1 not trivial | Is the statement too easy, too weak or empty? |
| F2 small cases | Does it agree with a brute-force computation for small inputs? |
| F3 Knuth's answer | Does its answer agree with the answer in the book? |
| F4 closed form | Is the answer a real closed form, and not the question in disguise? |
| F5 round trip | Written back in English, does it say what the book says? |
| F6 human review | Has a person who knows the section read it and signed it? |
| F7 cross check | Does it agree with the same fact in another source? |

A statement is `faithful` when F1 to F5 pass and F6 is signed. F7 is recorded when another source exists.

### What each check does

**F1, not trivial.** A program tries to prove the statement with automatic tactics for 30 seconds. If they succeed, the statement is probably too weak, unless the exercise is rated 00 to 10. The program also checks that the hypotheses can hold together: a statement with impossible hypotheses is true for no good reason. And it checks that each parameter that the book lets vary is not fixed.

**Example P0.5.13.** A statement about every byte size $b$ of MIX that has the hypothesis $b = 64$ fails F1. The book allows every byte size from 64 to 100.

**Example P0.5.14.** A statement with the hypotheses $n > 5$ and $n < 3$ is true, because no $n$ satisfies both. F1 asks for a witness, a value that satisfies the hypotheses. There is none, so the statement fails.

**F2, small cases.** A second program, written separately from the English text, computes the quantity by brute force for small inputs, by default up to 8. The answer of the statement must agree.

**Example P0.5.15.** For the illustration of Section 4.2, the brute force adds $k\binom{n}{k}$ for $n$ from 0 to 8. The values are 0, 1, 4, 12, 32, 80, 192, 448, 1024. The answer $n2^n/2$ gives the same nine numbers.

**F3, Knuth's answer.** A model reads the answer at the back of the book and the `answer` of the statement, and compares them. The book text stays on the machine of the run. If the two disagree, the node gets the flag `erratum-candidate`, and a person looks at it. Either the statement is wrong, or the book is (Chapter 6).

**F4, closed form.** For an exercise that asks for a value or an estimate, the answer may use only an allowed list of functions: arithmetic, powers, factorials, binomial coefficients, harmonic numbers, Fibonacci numbers, floors, ceilings, logarithms, and sums of fixed length. A sum with $n$ terms is not a closed form for a sum with $n$ terms.

**F5, round trip.** A model reads only the Lean code and writes what it says in English. A second model compares that text with the book and lists the differences. A person reads the list. This check catches a statement that is true and well formed but means something else.

**Example P0.5.16.** A statement uses `Finset.range n` where the book sums over $1 \le k \le n$. The Lean sum then runs over $0 \le k \le n - 1$. The English version says "for $k$ from 0 to $n - 1$", and the comparison shows the difference at once.

**F6, human review.** A person who knows the section reads the statements and signs them. For most kinds, the person signs a section as a batch, after reading at least a fifth of the statements at random and every statement that F3 or F5 flagged. For research problems and informal items, two people sign.

**F7, cross check.** When the same fact is in another source, the project links the two: a theorem of Mathlib, a sequence of the OEIS, a formal proof in another system, or a value from one of Knuth's own programs.

**Example P0.5.17.** The node of equation 1.2.6(21) can be linked to `Nat.add_choose_eq` of Mathlib, which proves the case of natural numbers. A bridge theorem shows that the project's statement implies the Mathlib one on natural numbers.
