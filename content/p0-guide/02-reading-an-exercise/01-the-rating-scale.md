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

Every exercise of TAOCP carries a rating, a number from 00 to 50 printed in square brackets before its text, and the rating estimates how long a prepared reader will need. The scale is not linear. It behaves roughly like a logarithm of the time, so ten points do not add a fixed amount of work but multiply it by a large factor, and the difference between 20 and 30 is far greater than the difference between 0 and 10.

### The six bands

It helps to read the scale in bands of ten. The table describes the six bands in the handbook's words; Knuth's own description is in the Notes on the Exercises.

| Band | What it asks of you | Time for a prepared reader |
|---|---|---|
| 00 to 09 | Recall a fact of the text. You can answer in your head. | seconds |
| 10 to 19 | Think once about what you just read. Paper can help. | about a minute |
| 20 to 29 | Use the text in a short argument or a short computation. | a quarter of an hour to half an hour |
| 30 to 39 | Find an idea that the text does not give, then do real work. | two hours or more |
| 40 to 49 | Do a large piece of work, of the size of a course project. | days or weeks |
| 50 | Solve a research problem that was open when the book was printed. | unknown |

Inside a band the rating still carries information: an exercise rated 17 should be a little easier than a typical exercise of its band, and one rated 23 a little harder than its band's typical exercise.

**Example P0.2.1.** The lowest band is meant to be answered on sight. Exercise 1.2.6-1, rated 00, asks for a value that can be read off a definition; if it takes more than a few seconds, the definition has not yet been absorbed and is worth reading again.

**Example P0.2.2.** A rating in the twenties is the common case. Exercise 1.2.3-15, rated M22, is a typical exercise of that band with a mathematical side: plan for about twenty minutes, and expect to use one method that the section has just shown, not a new idea.

### The last digit

The last digit of a rating carries a second, finer message. A rating that ends in 5, such as 25, signals an exercise that rewards insight, while a rating just below it, such as 24, signals one that asks mostly for steady work. So an exercise rated 24 can take longer than one rated 25, even though the 25 needs the better idea.

**Example P0.2.3.** Suppose that one section has two exercises rated M24 and M25. The first may be a long computation whose plan is clear from the start, and the second may be short once you see the trick. They call for different habits: give the first steady work, and give the second time to think before you write anything.

### Research problems

At the top of the scale the rating stops measuring time. A rating of 50 marks a problem that was unsolved when the book was printed, and in Volume 1 ratings from 46 to 49 also mark open problems, with the number growing as the problem resists more attacks. When someone solves such a problem, its rating can fall in a later printing.

The map of the project therefore treats every exercise rated 46 to 50 as a candidate for the kind K9, research (Section 2.5). Some of these problems were solved after the printing, so the research list of the project records the current state of each one (spec 07.6).

**Example P0.2.4.** A high rating records the state of knowledge at a date. Volume 1 used Fermat's Last Theorem as its sample of a problem rated HM45 (exercise V1-NE-4 in the numbering of spec 07.5), and the theorem was proved in 1995.

### A rating is a guess

Knuth says plainly that ratings are estimates, and that a problem easy for one reader is hard for another. A rating also assumes pencil and paper: an exercise rated 20 can be a hard proof in Lean, and one rated 40 can be a short computation by machine (spec 03.6). Use a rating to plan your time, then, and never to judge your ability.

**Example P0.2.5.** Different tools change the cost of the same exercise without changing its rating. Take an exercise rated 20 that asks for a count which a short argument gives. A friend writes a ten-line program, runs all cases up to $n = 10$ and guesses the formula. The guess is not a proof, but it tells the friend exactly what to prove; the rating is the same for both of you, and only the paths differ.
