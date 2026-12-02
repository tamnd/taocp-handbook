---
title: How much time to give an exercise
sources: [Knu97]
requires: [P0.1]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## How much time to give an exercise

A rating states the time of a prepared reader, someone who has just read the section with full attention and knows its background well. A student is rarely that reader yet and should expect to need more. The useful question is then not how long the exercise should take, but how long to keep working alone before taking help, and the handbook's answer depends on the band.

### The plan by band

The table says how long to work before the first hint and before the answer. These times are the handbook's advice, not a rule of the book.

| Band | Work before the first hint | Work before the answer |
|---|---|---|
| 00 to 09 | one minute | five minutes |
| 10 to 19 | five minutes | fifteen minutes |
| 20 to 29 | thirty to forty minutes | one hour, after all hints |
| 30 to 39 | one session of two hours | two sessions on two days, after all hints |
| 40 to 49 | a week of work | when the project is done or stopped |
| 50 | no fixed time | read the state of the problem first |

The hints are in the Solutions volumes of the handbook (Chapter 3), one to three for each exercise, and they are graded: the first says where to look, the second names the method, and the third gives the key step. After each hint, work again for at least half the time in your row of the table before you read the next.

**Example P0.2.6.** In the low bands the remedy is usually the section itself. Suppose that you start an exercise rated 12 and after five minutes have nothing. Read the relevant definition once more and try for another ten minutes before you take the first hint, because an exercise of this band needs only the text you have just read.

**Example P0.2.7.** In the twenties a hint often supplies one missing tool. Suppose that you work on an exercise rated M28 for forty minutes and reach a recurrence that you cannot solve. The first hint says that Section 1.2.6 has the identity you need; you find it and finish in twenty more minutes, having used one hint and done most of the work yourself.

### Signs that you should stop

Time is not the only signal. Stop and read a hint when one of these is true:
1. You have worked for the time of the table and have had no new idea since the middle of it.
2. You do not understand a word or a symbol of the exercise. Go back to the section first.
3. Your method grows longer and longer, and the rating is below 30. A rating below 30 usually means that a short way exists.

A failed first idea is not on the list: most exercises rated 20 or more take two or three attempts.

**Example P0.2.8.** The third sign is the one most often ignored. An exercise rated 25 asks for a closed form, and your induction has filled two pages of algebra while the rating promises something shorter. Stop, compute the first five values and look at them: often the numbers suggest a known sequence, and the sequence suggests the method.

### Small cases first

That last example points to a habit worth forming. Before any long attack, compute the quantity for $n = 0$, 1, 2, 3 and 4, by hand or with a short program. The small cases do three jobs at once: they test whether you have understood the question, they suggest the answer, and at the end they check it.

**Example P0.2.9.** Suppose that an exercise asks for $\sum_{k=0}^{n} k\binom{n}{k}$. For $n = 1$, 2, 3 and 4 the values are 1, 4, 12 and 32, and these are $n 2^{n-1}$. Now you know what to prove, and the absorption identity of Section 1.2.6, which P2 Ch. 6 teaches, is a natural tool to try.

**Example P0.2.10.** Small cases are just as useful for counting the steps of an algorithm. If an exercise asks how often a step runs, run the algorithm by hand on three inputs of size 3; a formula that disagrees with one of these runs is wrong, and you have found that out before writing a proof.
