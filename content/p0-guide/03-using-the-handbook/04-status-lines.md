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

Not every page of the handbook deserves the same trust: some have been signed by a reader with the right background, others have only passed the checks of a program. Every section therefore carries a status in its front matter, which the site and the PDF both display. It takes one of three values, drafted, checked and reviewed (spec 11.8).

### The three values

| Status | Meaning | Who sets it |
|---|---|---|
| drafted | the text exists and passes the format check | the writer, a person or a model |
| checked | a second pass and the script checks found no problem | a second model pass and `thb check` |
| reviewed | a person with the right background has read it and signed it | the reviewer, in `reviewed_by` |

The step from drafted to checked is mechanical, and a section is checked when all of these hold:
- every number in a worked example or a check agrees with a computation;
- every cited item of TAOCP exists at the given number;
- every `Node:` line and every key of `requires` and `reads_with` resolves;
- the parts are present and in order;
- a solution agrees with the Lean `answer` of its node, when there is one;
- the leak guard passes, and the style rules hold.

The step to reviewed is not mechanical: a person reads the section and adds a name to `reviewed_by`. For the P volumes the reviewers are graduate students who have taught from the spine text, and one faculty member signs each volume. For the Solutions volumes a reviewer signs one section of TAOCP as a batch, after reading every exercise rated 30 and above and a sample of the rest.

**Example P0.3.14.** Here is a status in front matter as you will meet it. A draft section of P2 has the lines `status: drafted`, `drafted_by: writer@claude-opus-5-5` and `reviewed_by: []`, which say that a model wrote the section, that it passed the format check, and that nobody has reviewed it yet.

**Example P0.3.15.** A reviewed section names its reviewer publicly. One with `status: reviewed` and `reviewed_by: [a name]` has been read by that person, and if you find an error in it and report it (Section 3.6), the reviewer is told.

### What the status means for you

Only reviewed chapters go into a numbered release of the handbook. Drafts appear in the builds marked `-dev` and on the site under a banner, and they should be read with care: their mathematics has been checked by computation, but no person has yet signed it.

Keep apart two things that are easily confused. The status of a section is not the status of a result: a section can be reviewed and still describe a theorem whose Lean proof does not exist yet, and the Node lines and the Lean part give the status of each result (Chapter 5).

**Example P0.3.16.** A single page can show both kinds of status at once. A reviewed companion section says that eq. 1.2.6(21) is "stated" in Lean, which means that a person has checked the text and that the Lean statement exists, but that no Lean proof exists yet.

**Example P0.3.17.** A draft is where a reader's check helps most. Suppose that you are reading a draft section of P2 and cannot reproduce the numbers of a worked example. Compute them again with a short program, and if your result differs, report it, since a correction is cheapest before the section is reviewed.

### The names of writers

Each section names its writer in `drafted_by`. A name such as `writer@claude-opus-5-5` means that a model role of the agent wrote the draft (spec 14.5), and the handbook says so openly. A model draft is checked by scripts and by people before it is reviewed, exactly as a draft by a person is.
