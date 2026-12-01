---
title: How much time to give an exercise
sources: [Knu97]
requires: [P0.1]
level: guide
status: drafted
drafted_by: writer@claude-opus-5-5
reviewed_by: []
---
## How much time to give an exercise

The rating gives the time of a prepared reader. A student is not yet prepared, so a student needs more time. This section gives a plan for each band: how long to work before you read the first hint, and how long before you read the answer. The numbers are advice of the handbook, not rules of the book.

### The plan by band

| Band | Work before the first hint | Work before the answer |
|---|---|---|
| 00 to 09 | one minute | five minutes |
| 10 to 19 | five minutes | fifteen minutes |
| 20 to 29 | thirty to forty minutes | one hour, after all hints |
| 30 to 39 | one session of two hours | two sessions on two days, after all hints |
| 40 to 49 | a week of work | when the project is done or stopped |
| 50 | no fixed time | read the state of the problem first |

The hints are in the Solutions volume of the handbook (Chapter 3). Each exercise has one to three hints. The first hint says where to look. The second gives the method. The third gives the key step. Read one hint, then work again for at least half the time of the line above.

**Example P0.2.6.** You start an exercise rated 12. After five minutes you have nothing. Read the definition in the section once more, then try again for ten minutes. If you still have nothing, read the first hint. Exercises of this band usually need only the text that you just read.

**Example P0.2.7.** You start an exercise rated M28. You work for forty minutes and find a recurrence, but you cannot solve it. Read the first hint. It may tell you that Section 1.2.6 has the identity you need. You find it and finish in twenty more minutes. You used one hint and did most of the work yourself.

### Signs that you should stop

Stop and read a hint when one of these is true:
1. You have worked for the time of the table and have no new idea since the last half of it.
2. You do not understand a word or a symbol of the exercise. Go back to the section first.
3. Your method grows longer and longer, and the rating is below 30. A rating below 30 usually means a short way exists.

Do not stop because the first idea fails. Most exercises of rating 20 and above need two or three tries.

**Example P0.2.8.** An exercise rated 25 asks for a closed form. You start an induction, and the algebra fills two pages. The rating suggests a shorter path. Stop, compute the first five values, and look at them. Often the numbers suggest a known sequence, and the known sequence suggests the method.

### Small cases first

Before a long attack, compute small cases. Write the quantity for $n = 0$, 1, 2, 3 and 4, by hand or by a short program. Small cases do three jobs: they test your understanding of the question, they suggest the answer, and they check your answer at the end.

**Example P0.2.9.** An exercise asks for $\sum_{k=0}^{n} k\binom{n}{k}$. For $n = 1$, 2, 3 and 4, the values are 1, 4, 12 and 32. These are $n 2^{n-1}$. Now you know what to prove, and you can look for a proof by the absorption identity of Section 1.2.6, which P2 Ch. 6 teaches.

**Example P0.2.10.** An exercise asks how many times a step of an algorithm runs. Run the algorithm by hand on three inputs of size 3. If your formula gives a different count on one of them, the formula is wrong, and you found the error before you wrote a proof.
