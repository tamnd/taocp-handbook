---
title: Numbers and citations
sources: [Knu97]
requires: [P0.1]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Numbers and citations

A citation is useful only if it leads to exactly one item. TAOCP numbers its items in its own way, the handbook numbers its own items in another, and since the handbook constantly sends you to the book and back, a reader needs both systems and the forms in which they are written.

### The numbers of the book

The handbook writes the items of TAOCP in Knuth's own forms (spec 07.5):

| Item | Form | Example |
|---|---|---|
| exercise | section, a hyphen, the number | exercise 1.2.6-42 |
| numbered equation | section and number in parentheses | eq. 1.2.6(21) |
| algorithm | section and letter | Algorithm 1.1E |
| program | section and letter | Program 1.3.2P |
| theorem, lemma, corollary | section and letter | Theorem 1.2.4F |

The section is part of every name, because Knuth reuses letters from section to section: Algorithm 2.3.1T and Algorithm 2.3.2T are different algorithms.

**Example P0.3.18.** The two kinds of number are easy to confuse. "Exercise 5.1.3-7" is exercise 7 at the end of Section 5.1.3, in Volume 3, while "eq. 5.1.3(7)" is the seventh numbered equation in the text of the same section.

**Example P0.3.19.** A few exercises stand outside any section, and the project gives them names of their own. The sample exercises in the Notes on the Exercises of Volume 1 are `V1-NE-1` to `V1-NE-4`, and the exercises of Mathematical Preliminaries Redux in Volume 4B are `MPR-1`, `MPR-2` and so on.

### The numbers of the handbook

An item of the handbook is numbered by its volume, its chapter and its place in the chapter. The builder `thb` assigns these numbers, so a writer never types them by hand and they stay consistent when the text changes.

| Volume | Form | Example |
|---|---|---|
| a P volume | volume, chapter, item | Theorem P2.6.35 |
| a C volume | volume, section of TAOCP, item | Theorem C1.1.2.6.3 |
| an X volume | the number of the exercise in the book | exercise 1.2.6-42 in X1 |
| an exercise of a P volume | chapter, section, a hyphen, the number | Exercise 2.1-5 of P2 |

**Example P0.3.20.** In a C volume the number carries the book's address inside it. "Theorem C1.1.2.6.3" is the third numbered item of the chapter of C1 that follows Section 1.2.6, so the middle part, "1.2.6", tells you where to look in TAOCP as well.

**Example P0.3.21.** In an X volume the number is the book's own. The solution of exercise 1.2.6-42 in X1 has the same number as the exercise in the book, and besides it has a file name, `x1-solutions-vol1/s1_2_6/42.md`, and a page on the site, `/ex/1.2.6/42/`.

### How to cite

To cite a result of the handbook, give its number and the volume, and the release when it matters. To cite a result of the book, give Knuth's number and the volume of TAOCP.

**Example P0.3.22.** A citation can serve both books at once. In a course note, write: "By Vandermonde's convolution (TAOCP eq. 1.2.6(21); see the handbook, P2 Ch. 7) the sum equals $\binom{r+s}{n}$." A reader of the note can then find the identity in either.

**Example P0.3.23.** A report of a problem needs the most precise citation of all. In a bug report on the handbook, write the full number, the release and the line, as in "P2, release 0.1.0, Theorem P2.6.35, the display: the lower index of the last term", and the maintainers can find the line at once.
