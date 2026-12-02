---
title: The answers at the back of each volume
sources: [Knu97]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The answers at the back of each volume

A student who turns to the back of a volume of TAOCP for help is often surprised. Almost every exercise has an answer there, but many answers are a line or two long, and some seem to skip exactly the step that was hard. This is by design. Knuth explains in the Notes on the Exercises (Volume 1, pages xv to xvii) how the answers are meant to be used, and once the design is clear they become much more useful.

### What an answer gives

An answer is written for a reader who has already struggled with the exercise. Such a reader knows where the difficulty lies, so the answer gives the result and the key idea and leaves out the steps between, trusting the reader to supply them. A reader who opens the answer first has no such knowledge, and the same lines can then be very hard to follow.

An answer may also give more than the exercise asked: a generalization, a pointer to a paper, the history of the problem. Some answers are nothing but a reference, and the answer to a research problem says what is known about it.

**Example P0.1.22.** How much an answer says depends on what it assumes you know. Exercise 1.2.6-5, rated 05, asks for the link between a power of 11 and a row of Pascal's triangle, and its answer is a single short sentence. A reader who knows the binomial theorem sees the whole argument in that sentence; a reader who does not sees nothing.

**Example P0.1.23.** At the other end of the scale, an exercise rated M30 or more may have an answer of half a page, and that half page is a plan of the proof rather than the proof. Each step of the plan can hide an hour of work, and the Solutions volumes of the handbook are there to fill those steps in.

### Why the answers are short

There are three reasons.
1. The answers are for checking, not for learning. Knuth expects a reader to try each exercise first.
2. The volumes are already long, and full solutions of all 5,372 exercises of the map would roughly double the size of the series.
3. A short answer leaves work for the reader, and a reader who finds the missing steps alone learns more than one who reads them.

The handbook does not undo this choice; it adds help in small steps. The Solutions volumes X1 to X5 give hints first and the full solution after them. On the site the hints are folded and open one at a time, and the solution opens only after a further click (spec 11.4). Nothing is hidden that the book does not hide, but the order makes it easy not to look too early.

### How to use an answer

The order below gets the most out of an exercise.
1. Work on the exercise for the time that its rating suggests (Chapter 2).
2. Read the first hint of the Solutions volume, then work again.
3. Read the answer in the book.
4. If the answer is not clear, read the full solution in the Solutions volume.
5. Check your result with the Check part of the solution: small cases, a special value, or a computation.

One convention of the book affects step 1. Unless the book says otherwise, an exercise may use the results of earlier exercises, so a later exercise that extends an earlier one can carry a lower rating than the one it builds on.

**Example P0.1.24.** Small cases are the cheapest check, and they should come before the answer. Suppose that after 30 minutes on an exercise rated M22 you have a formula. Test it for $n = 1$, 2 and 3 first. If it fails one of them, the error is yours and you can find it; if it passes, read the answer and compare, remembering that two correct formulas can look quite different.

**Example P0.1.25.** Occasionally your answer will differ from Knuth's even though your small cases agree with a computation by machine. Look at the errata list of the volume first. If the difference is not there, it may be a new error, and Chapter 6 says how the project handles such a case.
