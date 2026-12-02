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

Knuth corrects the text of TAOCP in every new printing. A printing is one run of the press, and an edition is a larger revision, so two copies of the same edition can differ in their printing. Most changes are small, but some change an exercise, an answer or a rating. A student who compares a result with the handbook needs to know which text the handbook read, and the project records it.

### What a printing changes

Knuth keeps a list of errata for each volume on his web page, giving each change by page and line. The changes go into the next printing. Since 2026-11-25 Knuth does not read new error reports until he posts updated errata (spec 14.4), and the project follows this rule.

**Example P0.1.17.** A rating can depend on the printing. In Volume 1, the sample exercise rated HM45 in the Notes on the Exercises was the statement of Fermat's Last Theorem, which Wiles proved in 1995. A problem that a reader solves can get a lower rating in a later printing, and Volume 4B uses another famous problem as its sample.

**Example P0.1.18.** Suppose that the answer to an exercise in your copy differs from the answer in the handbook by a constant term. Check the errata list of the volume first, because the difference may be a correction that your printing does not have yet.

### Which printing the project follows

The project follows the editions in the table of Section 1.1. For each volume it records the printing of its copy and the date of the errata list of Knuth that it has applied; the table of spec 07.3 gives the current state. For Volume 1, the errata list of 2026-05-31 is the one in use.

Each node of the map records where its statement was read (spec 07.3):

| Field | Example | Meaning |
|---|---|---|
| `source` | `vol1.pdf` with its hash | the file that the statement was read from |
| `edition` | `V1 3rd ed.` | from the copyright page |
| `printing` | `27th printing` or `unknown` | from the copyright page, when the copy shows it |
| `errata_date` | `2026-05-31` | the date of the errata list applied to the node |
| `rating`, `rating_as_of` | `M22`, with the printing | the rating and the copy that gave it |
| `pages` | `52 to 53` | the pages of the statement and of the answer |

**Example P0.1.19.** A node with `printing: unknown` and `errata_date: 2026-05-31` says that the copy did not show its printing, and that the project applied every correction that Knuth listed up to 31 May 2026. If your copy is newer, it agrees with the node. If your copy is older, it may lack a correction of that list.

### How the handbook records it

The first page of every companion and Solutions volume gives the edition and the printing that it follows, and the key `follows` of the file `volume.yaml` of a C or X volume holds the same data. The file `EDITION` of the handbook pins the commits of the map and of the Lean code that a build uses. A release of the handbook therefore names exactly the text and the records that it describes.

**Example P0.1.20.** Suppose that the first page of C1 says that it follows Volume 1, third edition, with the errata of 2026-05-31. A reader with an early printing of 1997 knows that some pages differ, and checks the errata list for each surprise.

**Example P0.1.21.** The file `EDITION` of a release has a line such as `taocp c97f50531dbf3c7e8245bcab7ace8e2e94236a32`. This is the commit of the map at the time of the build, and the status of each node in that release is its status at this commit.
