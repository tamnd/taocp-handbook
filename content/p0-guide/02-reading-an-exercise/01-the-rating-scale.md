---
title: The rating scale
sources: [Knu97]
requires: [P0.1]
level: guide
status: drafted
drafted_by: writer@claude-opus-5-5
reviewed_by: []
---
## The rating scale

Each exercise of TAOCP has a rating, a number from 00 to 50 in square brackets before the text. The rating estimates the time that a prepared reader needs. The scale grows roughly like a logarithm: each step of ten points multiplies the time by a large factor.

### The six bands

The handbook reads the scale in six bands. The words are those of the handbook. Read Knuth's own description in the Notes on the Exercises.

| Band | What it asks of you | Time for a prepared reader |
|---|---|---|
| 00 to 09 | Recall a fact of the text. You can answer in your head. | seconds |
| 10 to 19 | Think once about what you just read. Paper can help. | about a minute |
| 20 to 29 | Use the text in a short argument or a short computation. | a quarter of an hour to half an hour |
| 30 to 39 | Find an idea that the text does not give, then do real work. | two hours or more |
| 40 to 49 | Do a large piece of work, of the size of a course project. | days or weeks |
| 50 | Solve a research problem that was open when the book was printed. | unknown |

A rating between two bands means something between them. A rating of 17 is a little easier than an average exercise. A rating of 23 is a little harder.

**Example P0.2.1.** Exercise 1.2.6-1 has the rating 00. It asks for a value that you read from a definition. If you need more than a few seconds, read the definition again.

**Example P0.2.2.** Exercise 1.2.3-15 has the rating M22. It is an average exercise with a mathematical side. Plan for about twenty minutes, and expect to use one method of the section, not a new idea.

### The last digit

The last digit of a rating carries a second message. A rating that ends in 5, such as 25, asks for more insight. A rating just below it, such as 24, asks for more routine work. So an exercise rated 24 can take longer than one rated 25, but the one rated 25 needs a better idea.

**Example P0.2.3.** Two exercises in the same section have the ratings M24 and M25. The first may be a long computation with a clear plan. The second may be short once you see the trick. Give the first steady work. Give the second time to think before you write.

### Research problems

A rating of 50 marks a problem that was open when the book was printed. In Volume 1, a rating of 46 to 49 also marks an open problem, and the number grows with the number of attacks that the problem has resisted. When a reader solves a problem of this kind, its rating can fall in a later printing.

The map of the project treats every exercise rated 46 to 50 as a candidate for the kind K9, research (Section 2.5). The research list of the project records the state of each one, because some were solved after the printing (spec 07.6).

**Example P0.2.4.** Volume 1 used Fermat's Last Theorem as its sample of a problem rated HM45 (exercise V1-NE-4 in the numbering of spec 07.5). The theorem was proved in 1995. So a rating is a statement about the state of knowledge at a date, not a fixed fact.

### A rating is a guess

Knuth says plainly that ratings are estimates. A problem that is easy for one reader is hard for another. Also, the rating is for a reader with pencil and paper. A rating of 20 can mean a hard proof in Lean, and a rating of 40 can mean a short computation by machine (spec 03.6). Use the rating as a guide for your plan, not as a judgement of your ability.

**Example P0.2.5.** An exercise rated 20 asks for a count that you can get by a short argument. A friend writes a ten-line program, runs all cases up to $n = 10$, and guesses the formula. The guess is not a proof, but it tells your friend what to prove. The rating does not change, but the path does.
