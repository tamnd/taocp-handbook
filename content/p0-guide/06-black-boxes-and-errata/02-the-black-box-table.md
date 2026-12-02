---
title: The table of black boxes
sources: [Knu97]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The table of black boxes

A black box is acceptable only if a reader can see it, and the table is where it is seen. It has one row for each black box, and it stands in this chapter of each release and on the site at `/learn/blackboxes/`.

### The columns

| Column | Content |
|---|---|
| Result | the statement in the handbook's own words, with all its conditions |
| Source | the published proof: authors, title, year, and the theorem number |
| Used by | the volumes and sections of the handbook that use it, and the number of nodes of the map that rest on it |
| Lean | the name of the named hypothesis, such as `TAOCP.Hyp.transfer` |
| State | open, or proved in Lean (with the date), or in Mathlib (with the name) |

A row leaves the table when its result is proved in Lean. The release notes say when a row left, and every node that rested on it moves from `proved-mod` to `proved` at the next index.

The table has no rows yet. The row below is invented, to show the form.

| Result | Source | Used by | Lean | State |
|---|---|---|---|---|
| (invented) If a generating function has a single dominant singularity of a given algebraic type, its coefficients have the matching asymptotic form. | Flajolet and Odlyzko, "Singularity analysis of generating functions", 1990 | P5 Ch. 8; C5 Section 5.2.2 (invented) | `TAOCP.Hyp.transfer` (invented) | open |

**Example P0.6.4.** A special case shows what the invented row promises. The coefficients of $(1 - 4z)^{-1/2}$ are the central binomial coefficients $\binom{2n}{n}$, and the transfer theorem gives $\binom{2n}{n} \sim 4^n/\sqrt{\pi n}$. For $n = 10$, $\binom{20}{10} = 184{,}756$ and $4^{10}/\sqrt{10\pi} \approx 187{,}079$. The ratio is $0.98758$, close to $1 - \frac{1}{8n} = 0.9875$, which is the next term of the expansion. This special case follows from Stirling's formula and needs no black box; the general theorem covers functions for which no such direct route exists.

**Example P0.6.5.** The column "Used by" is the one to consult when you plan your reading. Read it before you start a chapter. If a chapter of a companion volume uses three black boxes, you know in advance which of its results are conditional. The page of each section of the handbook also names the black boxes that it uses.

### How to read a row

1. Read the result and its conditions. A black box applies only when all its conditions hold, and most misuses of a black box come from a missed condition.
2. Look at the source. The handbook gives the theorem number, so you can find the proof.
3. Look at the Lean name. Its docstring has the same statement in Lean, and if the Lean statement and the words differ, that is a mistake to report (Section 3.6).
