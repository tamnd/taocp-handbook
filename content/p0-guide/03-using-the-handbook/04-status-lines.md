---
title: The status lines
sources: [Knu97]
requires: [P0.1]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The status lines

Every section of the handbook has a status, which says how far the section has been checked. A student deciding how far to trust a page should look at it first. It is in the front matter of the section, and the site and the PDF show it. There are three values: drafted, checked and reviewed (spec 11.8).

### The three values

| Status | Meaning | Who sets it |
|---|---|---|
| drafted | the text exists and passes the format check | the writer, a person or a model |
| checked | a second pass and the script checks found no problem | a second model pass and `thb check` |
| reviewed | a person with the right background has read it and signed it | the reviewer, in `reviewed_by` |

A section becomes checked when all of these hold:
- every number in a worked example or a check agrees with a computation;
- every cited item of TAOCP exists at the given number;
- every `Node:` line and every key of `requires` and `reads_with` resolves;
- the parts are present and in order;
- a solution agrees with the Lean `answer` of its node, when there is one;
- the leak guard passes, and the style rules hold.

A section becomes reviewed when a person reads it and adds a name to `reviewed_by`. For the P volumes, the reviewers are graduate students who have taught from the spine text, and one faculty member signs each volume. For the Solutions volumes, a reviewer signs one section of TAOCP as a batch, after reading every exercise rated 30 and above and a sample of the rest.

**Example P0.3.14.** The front matter of a draft section of P2 has the lines `status: drafted`, `drafted_by: writer@claude-sonnet-5-5` and `reviewed_by: []`. They tell you that a model wrote the section, that the format check passed, and that nobody has reviewed it yet.

**Example P0.3.15.** A section with `status: reviewed` and `reviewed_by: [a name]` has been read by that person, and the name is public. If you find an error in a reviewed section, report it (Section 3.6), and the reviewer is told.

### What the status means for you

Only reviewed chapters go into a numbered release of the handbook. Drafts appear in the builds marked `-dev` and on the site with a banner. Read a draft with care: its mathematics has been checked by computation, but no person has signed it.

The status of a section is not the status of a result. A section can be reviewed and still describe a theorem whose Lean proof does not exist yet; the Node lines and the Lean part give the status of each result (Chapter 5).

**Example P0.3.16.** A reviewed companion section says that eq. 1.2.6(21) is "stated" in Lean. The text has been checked by a person, and the Lean statement exists, but no Lean proof does yet. These are two different facts, and the page shows both.

**Example P0.3.17.** You read a draft section of P2 and find a worked example whose numbers you cannot reproduce. Compute it again with a short program, and if your result differs, report it. A draft is the stage at which such a report helps most.

### The names of writers

Each section names its writer in `drafted_by`. A name such as `writer@claude-sonnet-5-5` means that a model role of the agent wrote the draft (spec 14.5), and the handbook says so openly. A model draft is checked by scripts and by people before it is reviewed, in the same way as a draft by a person.
