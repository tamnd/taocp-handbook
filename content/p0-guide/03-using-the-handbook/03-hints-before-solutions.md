---
title: Hints before solutions
sources: [Knu97]
requires: [P0.2]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Hints before solutions

A full solution, read too early, ends an exercise without teaching it. The Solutions volumes are built to prevent that. Each exercise there is one file with six parts, the task, the hints, the solution, the check, the Lean part and the remarks (spec 11.4), and the hints come first so that you can finish the exercise yourself with as little help as you need.

### The three hints

An exercise has one to three hints, and they give help in increasing amounts:
1. The first hint says where to look. It names a section, an equation or an earlier exercise.
2. The second hint gives the method. It names the technique: an induction on a certain variable, a change of the index of a sum, a generating function.
3. The third hint gives the key step, the one step that makes the rest routine.

The layout keeps the solution out of sight until you ask for it. On the site the hints are folded and open one at a time, and the solution opens only after one more click. In the PDF and EPUB volumes the hints are printed before the solution, which starts on a new line under its own heading, so a sheet of paper can cover it.

**Example P0.3.10.** Consider an imagined exercise: find a closed form of $\sum_{k=0}^{n} k 2^k$. The three hints might read as follows. Hint 1: Section 1.2.3 has a method for sums of this shape. Hint 2: use the perturbation method, and write the sum $S_{n+1}$ in two ways. Hint 3: after you split off the last term and shift the index, you get $S_n + (n+1)2^{n+1} = 2S_n + 2^{n+2} - 2$. Solving that equation for $S_n$ gives the answer, $(n-1)2^{n+1} + 2$.

**Example P0.3.11.** Small values confirm the answer of the previous example. For $n = 0$ the sum is 0, and $(0 - 1) \cdot 2 + 2 = 0$; for $n = 3$ the sum is $2 + 8 + 24 = 34$, and $2 \cdot 16 + 2 = 34$. Tests of this kind are what the Check part of every solution provides.

### How to use them

The hints fit the plan of Section 2.2.
1. Work for the time of the band before the first hint.
2. Read one hint, and work again for at least half that time.
3. Read the next hint only when you are stuck again.
4. Read the solution after the last hint, or when you have your own answer and want to compare.

Taking a hint is not a failure. A reader who needs the first hint and then finishes alone has done the exercise; a reader who reads the solution at once has only read it.

### The other parts of a solution file

The remaining parts serve after the work is done.
- The task gives the exercise in the handbook's words, with its number and rating. It is a summary, so read the exact wording in the book.
- The solution gives every step that a student at the level of the rating needs. For a rating of 30 or more, a plan of the proof comes first. When the solution differs from Knuth's answer, it says how and why.
- The check tells you how to test the answer: small cases and their values, a run of the lab, or a special value.
- The Lean part gives the Lean statement and its status (Chapter 4).
- The remarks give generalizations, links to other exercises, the entry of the OEIS when there is one, and errata notes.

**Example P0.3.12.** A solution is as long as the student needs, and that varies enormously. The solution of an exercise rated 12 may be three lines, and that of an exercise rated M35 three pages, opening with a plan in five steps; both meet the rule of the style guide, "as long as the student needs and no longer" (spec 11.7).

**Example P0.3.13.** For an open problem the file changes shape. An exercise of kind K9 has no solution part: it has the task, the state of the problem with a date, what is known, and the Lean statement of the open problem, and its status is open.
