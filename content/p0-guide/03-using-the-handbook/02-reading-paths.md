---
title: The reading paths
sources: [Knu97]
requires: [P0.1]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The reading paths

A reader who wants Volume 3 should not begin by working through all of P1 to P8, and a reader who knows *Concrete Mathematics* should not read P2 again. Different readers need different routes, so the handbook offers reading paths: each is a list of chapters in an order that works for one kind of reader. There are eight (spec 11.5), and the site shows each one at `/learn/paths/`, with a box to tick for each chapter.

### The eight paths

| Path | For | Start with | Time |
|---|---|---|---|
| Full | a strong undergraduate | P0, P1, P2, P7, then C1 and C2 with X1 | four years, a course a semester |
| Volume 1 course | a one-semester course | P0 Ch. 1 to 3; P2 Ch. 1 to 8; P7 Ch. 1 to 7 | one semester |
| Concrete Mathematics reader | a reader who knows that book | P0; P7; then C1 to C6 | two years |
| Sorting and searching | a reader who wants Volume 3 | P0; P2 Ch. 1 to 8; P3 Ch. 1 to 5; P4; P5 Ch. 1 to 5 | two semesters |
| Combinatorial algorithms | a reader who wants Volume 4 | P0; P2; P3; P6 Ch. 8; P8 | two semesters |
| Seminumerical | a reader who wants Volume 2 | P0; P2; P4; P6 | two semesters |
| Analysis of algorithms | a graduate student | P3, P4, P5 in full | one semester |
| Lean contributor | a person who writes Lean for the project | P0 Ch. 4 and 5; P7 Ch. 9 to 12 | four weeks |

The table shows only how each path begins. The full lists, which go on into the companion and Solutions volumes, are in spec 11.5 and on the site.

### How to choose

Three questions settle the choice.
1. Which volume of TAOCP do you want to read? The path follows from the volume: Volume 1 leads to the paths Full or Volume 1 course, Volume 2 to Seminumerical, Volume 3 to Sorting and searching, Volume 4 to Combinatorial algorithms.
2. What do you know already? A reader who knows *Concrete Mathematics* well can skip P2, and a reader who writes proofs with ease can skip P1.
3. How much time do you have? The times of the table assume about ten hours a week.

**Example P0.3.6.** Here are the three questions answered for one student. A second-year student of computer science wants to read Volume 1 in one semester, with a teacher, after a first course in discrete mathematics. The volume and the time point to "Volume 1 course": P0 Ch. 1 to 3 in the first week, P2 Ch. 1 to 8 over six weeks and P7 Ch. 1 to 7 over four weeks, then C1 with X1 for Section 1.2.

**Example P0.3.7.** The second question can shorten a path a great deal. A programmer with a degree in mathematics wants Sections 7.1.3 and 7.2.2.2 of Volume 4, so the path is "Combinatorial algorithms"; but the mathematics of P2 is familiar, so the programmer reads P0, only skims P2, reads P8, and goes on to the companion volumes C7 and C8.

### Paths and the order of writing

One practical point remains. The handbook is written over several years, in the order of the milestones (spec 11.10), so some chapters of a path may not exist yet when you set out on it. The site shows, for each path, which chapters are drafted and which are reviewed.

**Example P0.3.8.** A path can be started before it is finished. Suppose that P0 and P2 Ch. 1 to 8 are drafted while the companion section on Section 1.2 is still being written. A student on the path "Volume 1 course" can begin P0 and P2 at once, and read Section 1.3 of the book with P7 once P7 is drafted.

**Example P0.3.9.** The same information serves a teacher. A teacher planning next year's course on the mathematical preliminaries finds on the site (`/teach/`) a course plan that lists P1, P2 and the companion section on Section 1.2 with X1, with *Concrete Mathematics* as the parallel text, and checks the status of each chapter before the term starts.
