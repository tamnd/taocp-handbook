---
title: The answers at the back of each volume
sources: [Knu97]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-opus-5-5
reviewed_by: []
---
## The answers at the back of each volume

Each volume of TAOCP ends with a long section of answers. Almost every exercise has an answer there. Knuth explains how to use them in the Notes on the Exercises (Volume 1, pages xv to xvii). This section says what the answers give and why they are short.

### What an answer gives

An answer gives the result and the key idea. It often leaves out the steps between. Knuth writes the answers for a reader who has already worked on the problem. Such a reader knows the difficulties, and a short hint is enough to finish. A reader who opens the answer first finds it hard to follow.

An answer can give less than the exercise asks. It can also give much more: a generalization, a reference to a paper, or the history of the problem. Some answers are only a reference. For a research problem, the answer often says what is known.

**Example P0.1.22.** Exercise 1.2.6-5 has the rating 05. It asks for a link between a power of 11 and a row of Pascal's triangle. Its answer is one short sentence. A reader who knows the binomial theorem sees the whole argument in it. A reader who does not know the theorem sees nothing. So the length of an answer tells you what the book expects you to know.

**Example P0.1.23.** An exercise rated M30 or more can have an answer of half a page. That half page is a plan of the proof. Each step of the plan can hide an hour of work. The Solutions volumes of the handbook fill in those steps.

### Why the answers are short

There are three reasons.
1. The answers are for checking, not for learning. Knuth expects a reader to try each exercise first.
2. The volumes are already long. Full solutions of all 5,359 exercises would double the size of the series.
3. A short answer leaves room for the reader. A reader who finds the missing steps alone learns more than a reader who reads them.

The handbook keeps this idea. The Solutions volumes X1 to X5 give hints first and the full solution after them. On the site, the hints are folded and open one at a time, and the solution opens only after a click (spec 11.4). The handbook hides nothing that the book does not hide. It only helps you not to look too early.

### How to use an answer

Use an answer in this order.
1. Work on the exercise for the time that its rating suggests (Chapter 2).
2. Read the first hint of the Solutions volume, then work again.
3. Read the answer in the book.
4. If the answer is not clear, read the full solution in the Solutions volume.
5. Check your result with the Check part of the solution: small cases, a special value, or a computation.

You may use the results of earlier exercises in a later one, unless the book says otherwise. So a later exercise can have a lower rating than an earlier one that it extends.

**Example P0.1.24.** Suppose that you try an exercise rated M22 and you have a formula after 30 minutes. Before you read the answer, test the formula for $n = 1$, 2 and 3. If it fails a small case, the error is yours, and you can find it. If it passes, read the answer and compare the forms. Two correct formulas can look different.

**Example P0.1.25.** Suppose that your answer differs from Knuth's answer, and your small cases agree with a computation by machine. Check the errata list of the volume. If the difference is not there, it can be a new error. Chapter 6 says how the project treats such a case.
