---
title: Mathematical preliminaries
follows: "1.2"
nodes: []
sources: []
reads_with: []
requires: [P1, P2]
level: guide
kind: survey
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Mathematical preliminaries

### Overview

An algorithm needs mathematics for two different jobs. To say what the algorithm does, the notation of Section 1.1 is enough: assignments, numbered steps and a few tests. To say how long it runs, much more is needed, namely sums, recurrences, factorials, binomial coefficients, generating functions and asymptotic estimates, and these are the topics of Sections 1.2.1 to 1.2.11.3. Section 1.2 of TAOCP is the single page that opens the group, and its advice is reassuring: the work is mostly algebra with a little calculus, and a stronger tool is explained or cited where it enters. A reader in a hurry may skim for the meaning of the formulas and come back for the proofs. Section 1.2.1 deserves a full reading, because it is about programs, and so does Section 1.2.10, because the analysis of algorithms begins there. The page states no theorem, so what follows is a map of the eleven sections and a plan for reading them, with no block to prove.

### The ideas

Think of the mathematics of Section 1.2 as the mathematics of counting steps. Once an algorithm is analyzed, the question is how many times each step runs, as a function of the input size $n$. The answer is often a sum such as $\sum_{k=1}^{n} 1/k$, or the solution of a recurrence, or a number of arrangements. Section 1.3.2 shows the first complete case: the time of a program for the largest of $n$ numbers is a formula in $n$ and in the number $A$ of changes of the maximum, and Section 1.2.10 finds the average of $A$.

The eleven sections form a toolbox in four groups. The basic tools come first: Section 1.2.1 gives induction and the proof of an algorithm by assertions, Section 1.2.2 fixes real numbers, powers and logarithms, Section 1.2.3 gives the sigma notation and the rules for changing a sum, and Section 1.2.4 gives the floor, the ceiling, the remainder and congruences. Next come the objects to be counted: Section 1.2.5 counts arrangements, with permutations, $n!$ and the gamma function that extends $n!$ to non-integers; Section 1.2.6, the longest of the group, treats binomial coefficients; Section 1.2.7 introduces the harmonic numbers $H_n$ and Section 1.2.8 the Fibonacci numbers. Then one method serves for all sequences: Section 1.2.9 puts a sequence into a power series, works on the series and reads the answer back from the coefficients. The last group analyzes and estimates: Section 1.2.10 analyzes one small algorithm in full, with mean and variance, and Sections 1.2.11.1 to 1.2.11.3 give the $O$-notation, Euler's summation formula with the Bernoulli numbers, and three sums that need both.

The table names the main tool of each section and one place where the tool returns later; the places are examples, and each later chapter of C1 states its own links.

| Section | Main tool | Where the tool comes back |
|---|---|---|
| 1.2.1 | induction, invariants | each proof of an algorithm in the book |
| 1.2.2 | $\lg$, $\ln$, powers | the cost of a divide and conquer method, and each use of a logarithm |
| 1.2.3 | $\sum$, the bracket $[\,\cdot\,]$ | each running time that is a sum of step counts |
| 1.2.4 | $\lfloor x \rfloor$, $\lceil x \rceil$, $\bmod$ | hashing, random numbers, the analysis of halving |
| 1.2.5 | $n!$, falling and rising powers | the count of orderings in sorting |
| 1.2.6 | $\binom{r}{k}$ and its identities | counting of subsets, trees and paths |
| 1.2.7 | $H_n$ | the average of $A$ in 1.2.10, and many averages in sorting and searching |
| 1.2.8 | $F_n$, $\phi$ | Euclid's algorithm in Section 4.5.3, Fibonacci search |
| 1.2.9 | $G(z) = \sum a_n z^n$ | counting of trees, recurrences, the analysis of sorting |
| 1.2.10 | mean, variance, $G'(1)$ | each later average-case analysis |
| 1.2.11 | $O$, Euler's formula, Stirling's series | each approximate value of a sum or a product |

The sections lean on each other in a way that decides what can be skipped. Section 1.2.1 comes first for all of them. Sections 1.2.2 to 1.2.4 need only school algebra and Section 1.2.1. Section 1.2.5 needs the sums of 1.2.3 and the floor of 1.2.4, and it states Stirling's formula, which Section 1.2.11.2 proves. Section 1.2.6 needs 1.2.3 and 1.2.5, Section 1.2.7 needs 1.2.3 and 1.2.6, and Section 1.2.8 needs 1.2.1, 1.2.4 and 1.2.6. Section 1.2.9 needs 1.2.6 to 1.2.8, and Section 1.2.10 needs 1.2.3, 1.2.5, 1.2.7 and 1.2.9. Section 1.2.11.1 needs only sums and logarithms, Section 1.2.11.2 needs 1.2.7 and integral calculus, and Section 1.2.11.3 needs 1.2.11.1, 1.2.11.2 and the gamma function of 1.2.5. A reader who skips a section can see from this list which later sections still stand.

A reader in a hurry should read Section 1.2.1 in full, learn the notation $\sum$, $\lfloor x \rfloor$ and $\bmod$ from Sections 1.2.2 to 1.2.4, and skim Sections 1.2.5 to 1.2.9 for the statements: $n!$, $\binom{n}{k}$, $H_n$ and $F_n$ with their growth, and the idea of a generating function. Section 1.2.10 then repays a careful reading. Sections 1.2.11.x can wait, apart from what $O(n)$ means, and the reader can go on to Section 1.3.

A reader who already knows induction, sums, binomial coefficients and generating functions from a course on discrete mathematics can take the notation of Sections 1.2.2 to 1.2.9 from the summary tables of the chapters of C1, and spend the time on Sections 1.2.10 and 1.2.11, which the analysis chapters of the book use most. A few exercises from each section are still worth doing, because the notation of this book differs from that of others: the bracket of Section 1.2.3, the rising and falling powers of Section 1.2.5 and the sign convention of the Stirling numbers are its own habits.

On a second reading, when Chapters 3 to 6 apply a formula, return to its section and read the proof. A formula that was a rule on the first pass becomes a tool with a reason. Four items come back on almost every page of those chapters: the sigma notation and the four rules of Section 1.2.3, the floor and the remainder of Section 1.2.4, the binomial coefficients of Section 1.2.6 and the harmonic numbers of Section 1.2.7. The $O$-notation of Section 1.2.11.1 appears in every statement about a running time. Generating functions (Section 1.2.9) are a method more than a table, so the reader should learn to use them and not only to read them.

To see how many of the sections one question needs, take the algorithm of Section 1.3.2 for the largest of $n$ numbers. The listing of TAOCP takes $5n + 3A + 5$ units, and the chapter of C1 for Section 1.3.2 has its own listing, which takes $5n + 4A + 3$ units. To state such a formula the reader needs the sums of 1.2.3 and the induction of 1.2.1. To find the average of $A$ for random input, the reader needs the permutations of 1.2.5, the harmonic numbers of 1.2.7 and the generating function of 1.2.9, and Section 1.2.10 puts them together: the average is $H_n - 1$. For $n = 5$ this is $137/60 - 1 = 77/60$, so the average time of the TAOCP listing is $25 + 3 \cdot 77/60 + 5 = 33.85$ units.

The same number comes from a direct count, which is a good test of the formula. Over all $120$ orders of five distinct numbers, $A$ takes the values $0, 1, 2, 3, 4$ for $24, 50, 35, 10, 1$ orders, so the total of $A$ is $154$, the total time is $120 \cdot 30 + 3 \cdot 154 = 4062$ units, and the average is $4062/120 = 33.85$ units. One small question has used five of the eleven sections, which is why the plan has the order it has.

### Definitions, results and proofs

Section 1.2 has no definition, theorem or numbered equation; the sections after it state them, and the chapters of C1 for those sections hold the blocks. The page makes one claim that a reader can check at once: the calculations need only college algebra and a little calculus. The chapters of C1 test it section by section. It is nearly right, and the exceptions are few: the gamma function, asymptotic series and Euler's formula use real analysis beyond a first course, and each of those sections says so where it happens.

### Algorithms and programs

Section 1.2 has no algorithm and no program. Of the sections it introduces, Section 1.2.1 has Algorithm 1.2.1I and Algorithm 1.2.1E, and Section 1.2.10 has Algorithm 1.2.10M, which Program 1.3.2M of Section 1.3.2 turns into MIX code.

### The exercises

Section 1.2 has no exercise. The advice of the page is to try a few exercises from each later section on the first reading. The exercises of Section 1.2.1 make the best start, because they train the proof of an algorithm that all later chapters use; those of Sections 1.2.3 and 1.2.4 come next, since they drill the notation, and those of Section 1.2.10 show the mathematics at work on a real running time. The tables of the later chapters of C1 give the rating and the kind of each exercise, so that the reader can pick the easy ones first.

### Lean

Section 1.2 states nothing, so it has nothing to formalize. The Lean part of each later chapter says what is proved there.

### Notes and history

The page is meant to calm a reader who fears that the book is a book of mathematics, and it says the opposite of what such a reader expects: the mathematics is a means, and it may be skimmed. The same advice suits a student of the handbook. Each result here is proved in full, so that a reader who wants the proof has it, while a reader who does not can read only the statements and the worked examples.

For the same tools with more worked examples and exercises, see Graham, Knuth and Patashnik, Concrete Mathematics, which grew from a course on this material.
