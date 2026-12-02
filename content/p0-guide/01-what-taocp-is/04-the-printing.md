---
title: The edition and the printing
sources: [Knu97, Knu97b, Knu98, Knu11, Knu23]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The edition and the printing

Two students with "the third edition of Volume 1" may not be reading the same text. An edition is a full revision, but within an edition Knuth corrects the text at every new printing, that is, every new run of the press, so copies of one edition differ by the corrections made between their printings. Most of these are small. Some, though, change an exercise, an answer or a rating, and a student who compares a result with the handbook needs to know which text the handbook read. The project records it.

### What a printing changes

Knuth keeps on his web page a list of errata for each volume, each entry giving a page, a line and the change, and the next printing takes the changes in. Since 2026-11-25 he does not read new error reports until he has posted updated errata (spec 14.4), and the project follows the same rule.

**Example P0.1.17.** Even a rating can change between printings, because a rating records how hard a problem is believed to be. Volume 1 once used Fermat's Last Theorem, rated HM45, as the sample of a hard problem in its Notes on the Exercises, and Wiles proved the theorem in 1995. A problem that someone solves can drop to a lower rating in a later printing, and Volume 4B uses another famous problem as its sample.

**Example P0.1.18.** The errata list is also the first thing to check when two texts disagree. Suppose that the answer to an exercise in your copy differs from the one in the handbook by a constant term; the difference may be a correction that your printing does not yet contain.

### Which printing the project follows

For each volume the project follows the edition in the table of Section 1.1, and it records two further facts: the printing of its own copy, and the date of the errata list that it has applied. The table of spec 07.3 gives the current state; for Volume 1 the errata list in use is the one of 2026-05-31.

The same record is kept at a finer grain. Each node of the map says where its statement was read (spec 07.3):

| Field | Example | Meaning |
|---|---|---|
| `source` | `vol1.pdf` with its hash | the file that the statement was read from |
| `edition` | `V1 3rd ed.` | from the copyright page |
| `printing` | `27th printing` or `unknown` | from the copyright page, when the copy shows it |
| `errata_date` | `2026-05-31` | the date of the errata list applied to the node |
| `rating`, `rating_as_of` | `M22`, with the printing | the rating and the copy that gave it |
| `pages` | `52 to 53` | the pages of the statement and of the answer |

**Example P0.1.19.** Here is how to read the two date fields together. A node with `printing: unknown` and `errata_date: 2026-05-31` was read from a copy that does not show its printing, and every correction that Knuth listed up to 31 May 2026 has been applied to it. A copy printed after that date agrees with the node; an older copy may lack one of those corrections.

### How the handbook records it

The handbook passes the same information on to its reader. The first page of every companion and Solutions volume names the edition and the printing that it follows, and the key `follows` of the file `volume.yaml` of a C or X volume holds the same data. Finally the file `EDITION` of the handbook pins the commits of the map and of the Lean code that a build used, so a release names exactly the text and the records that it describes.

**Example P0.1.20.** Suppose that the first page of C1 says that it follows Volume 1, third edition, with the errata of 2026-05-31. A reader who owns an early printing of 1997 now knows that some pages will differ, and when a statement looks surprising, checks the errata list before anything else.

**Example P0.1.21.** The file `EDITION` of a release has a line such as `taocp c97f50531dbf3c7e8245bcab7ace8e2e94236a32`. The long string is the commit of the map at the time of the build, and the status of every node in that release is its status at that commit.
