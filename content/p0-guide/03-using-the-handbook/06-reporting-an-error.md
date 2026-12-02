---
title: How to report an error
sources: [Knu97]
requires: [P0.1]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## How to report an error

A text of this size will have errors, whatever its checks, and every error that a reader reports is one that no later reader meets. What follows concerns errors in the handbook; a suspected error in TAOCP itself is handled by a separate rule, which Chapter 6 describes.

### What to report

Report anything that is wrong or unclear:
- a wrong number in an example or a check;
- a step of a proof that does not follow;
- a wrong reference to an item of the book or of the handbook;
- a Lean name that does not exist or does not say what the text says;
- a sentence that you cannot understand after two readings.

**Example P0.3.24.** The simplest report is a wrong number. If a worked example in P2 says that $\binom{7}{3} = 30$, while $7 \cdot 6 \cdot 5 / 6 = 35$, report the item number, the line and the correct value.

**Example P0.3.25.** A true result with a wrong reason deserves a report too. Suppose that a proof in a companion section says "by the addition formula" at a step that needs the symmetry law. The result still holds, but a wrong reason misleads a student as much as a wrong result does.

### Where to report

Reports on the text go to the repository of the handbook: open an issue in tamnd/taocp-handbook on GitHub, and give
1. the volume and the number of the item, for example "P2, Theorem P2.6.35";
2. the release or the date of the build, from the first page or the foot of the web page;
3. what is wrong, in one or two sentences;
4. the correction, if you know it, with the computation or the argument.

An error in a Lean statement or in the status of a node belongs to the map instead: open the issue in its repository, tamnd/taocp, or use the form on the page `/errata/` of the site. These reports matter most of all, because a formal statement that does not say what the book says is the most serious kind of error in the project (spec 06.9).

In either place, refer to the book by item numbers, as the handbook does, and do not quote long passages of it.

**Example P0.3.26.** A good report is short and checkable. One might read: "C1, Section 1.2.6, part 5, the table of exercises. Exercise 1.2.6-38 is listed as M30. My copy (third edition) has HM30." The maintainer compares the copy of the project and the errata list, then fixes the table or the record of the node.

### What happens next

A maintainer reads the report, checks it and answers. A correct report leads to a change in the next build, recorded in the file `CHANGELOG.md` of the handbook, and if the error was in a reviewed section, the reviewer is told and the section is reviewed again.

**Example P0.3.27.** Here is the whole cycle for one report. A reader shows that a check value in X1 is wrong for $n = 5$. The maintainer runs the lab check again, finds that the value in the text was mistyped, and corrects it, and the next build carries the right value with a line in the changelog.

### Things to try

1. Choose your reading path from the table of Section 3.2, and write down the first five chapters that you will read.
2. Open the front matter of one section of P2 in the repository of the handbook. Find the keys `requires`, `reads_with` and `status`, and say what each one tells you (Sections 3.1 and 3.4).
3. Take an exercise of Section 1.2.3 rated about 20. Work it with the plan of Section 2.2, and use the hints of X1 one at a time when they exist (Section 3.3).
4. Write the citation of eq. 1.2.3(14) and of the result of P2 that proves it, in the forms of Section 3.5.
5. Find one sentence of this volume that you would write in a clearer way, and send it as an issue (Section 3.6).
