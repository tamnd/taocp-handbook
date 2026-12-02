---
title: The rating scale
sources: [Knu97]
requires: [P0.1]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The rating scale

Each exercise of TAOCP has a rating, a number from 00 to 50 in square brackets before the text. The rating estimates the time that a prepared reader needs. The scale grows roughly like a logarithm, so each step of ten points multiplies the time by a large factor.

### The six bands

The handbook reads the scale in six bands, described in its own words; Knuth's description is in the Notes on the Exercises.

| Band | What it asks of you | Time for a prepared reader |
|---|---|---|
| 00 to 09 | Recall a fact of the text. You can answer in your head. | seconds |
| 10 to 19 | Think once about what you just read. Paper can help. | about a minute |
| 20 to 29 | Use the text in a short argument or a short computation. | a quarter of an hour to half an hour |
| 30 to 39 | Find an idea that the text does not give, then do real work. | two hours or more |
| 40 to 49 | Do a large piece of work, of the size of a course project. | days or weeks |
| 50 | Solve a research problem that was open when the book was printed. | unknown |

A rating between two bands means something between them: 17 is a little easier than an average exercise of its band, and 23 is a little harder.

**Example P0.2.1.** Exercise 1.2.6-1 has the rating 00. It asks for a value that you read from a definition, so if you need more than a few seconds, read the definition again.

**Example P0.2.2.** Exercise 1.2.3-15 has the rating M22, an average exercise with a mathematical side. Plan for about twenty minutes, and expect to use one method of the section, not a new idea.

### The last digit

The last digit of a rating carries a second message. A rating that ends in 5, such as 25, asks for more insight, and a rating just below it, such as 24, asks for more routine work. An exercise rated 24 can therefore take longer than one rated 25, while the one rated 25 needs the better idea.

**Example P0.2.3.** Two exercises in the same section have the ratings M24 and M25. The first may be a long computation with a clear plan, and the second may be short once you see the trick. Give the first steady work, and give the second time to think before you write.

### Research problems

A rating of 50 marks a problem that was open when the book was printed. In Volume 1 a rating of 46 to 49 also marks an open problem, and the number grows with the number of attacks that the problem has resisted. When a reader solves such a problem, its rating can fall in a later printing.

The map of the project treats every exercise rated 46 to 50 as a candidate for the kind K9, research (Section 2.5). Because some of these problems were solved after the printing, the research list of the project records the state of each one (spec 07.6).

**Example P0.2.4.** A rating records the state of knowledge at a date. Volume 1 used Fermat's Last Theorem as its sample of a problem rated HM45 (exercise V1-NE-4 in the numbering of spec 07.5), and the theorem was proved in 1995.

### A rating is a guess

Knuth says plainly that ratings are estimates: a problem that is easy for one reader is hard for another. The rating is also meant for a reader with pencil and paper. A rating of 20 can mean a hard proof in Lean, and a rating of 40 can mean a short computation by machine (spec 03.6). Use the rating to plan your time, not to judge your ability.

**Example P0.2.5.** An exercise rated 20 asks for a count that a short argument gives. A friend writes a ten-line program, runs all cases up to $n = 10$ and guesses the formula. The guess is not a proof, but it tells your friend what to prove. The rating is the same for both of you, and the paths differ.
