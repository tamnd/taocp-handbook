---
title: The first expected rows
sources: [Knu97]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-opus-5-5
reviewed_by: []
---
## The first expected rows

The first black boxes are expected in the analysis of algorithms, in the HM exercises and in P5 (spec 09.2 and 11.3). There, TAOCP uses results of complex analysis that Mathlib does not have yet. This section lists the candidates. None of them is a row yet. Each one becomes a row only when a section of the handbook or a node of the map needs it and the conditions of Section 6.1 hold.

| Candidate | What it gives | Where TAOCP needs it |
|---|---|---|
| Euler-Maclaurin summation with an explicit remainder | asymptotic series for sums such as $H_n$ and $\ln n!$, with error bounds | Volume 1, Section 1.2.11, and many analyses after it |
| transfer theorems of singularity analysis | the growth of the coefficients of a generating function from its behaviour near its nearest singularity | the analysis of trees, of sorting and of searching |
| the saddle point method in a general form | the growth of coefficients when the generating function has no singularity in the finite plane, as for $e^z$ | the counts of permutations and of set partitions |
| asymptotics of harmonic sums by Mellin transforms | the main terms and the small oscillating terms of sums such as $\sum_k (1 - (1 - 2^{-k})^n)$ | the analysis of tries and of digital search in Volume 3 |

Mathlib grows every month. Before a candidate becomes a row, the project checks whether Mathlib has it by then. A candidate that Mathlib has is not a black box.

**Example P0.6.6.** The first row of the list comes first for a reason. Section 1.2.11 uses Euler-Maclaurin summation to get the expansion of $H_n$. With the four terms of Section 6.1, the expansion gives $H_{100} \approx 5.18737751756$, and the true value is $5.18737751764$. The error is less than $10^{-10}$, as the bound $\frac{1}{120 \cdot 100^4} \approx 8.3 \times 10^{-11}$ says.

**Example P0.6.7.** Toss a fair coin until the first head, and count the tails before it. Do this $n$ times, independently, and take the largest of the $n$ counts. Its mean is $\sum_{k \ge 1} \bigl(1 - (1 - 2^{-k})^n\bigr)$, because the largest count is at least $k$ with probability $1 - (1 - 2^{-k})^n$. Sums of this form are typical of the analysis of tries. The main terms are $\log_2 n + \gamma/\ln 2 - \frac12$, but the rest does not tend to 0: it is a small periodic function of $\log_2 n$, with an amplitude of about $1.6 \times 10^{-6}$. The Mellin method explains that part. A proof of such a term in Lean needs the method in a general form. That is the kind of result that may enter as a named hypothesis.

### What the black boxes are not

The table is not a list of hard proofs that the project has not done. A result of TAOCP that is not yet proved is a node with the status `stated`, not a black box. A black box is always a result from outside TAOCP, with a published proof, that a node of TAOCP uses.
