---
title: The plan of the series
sources: [Knu97, Knu97b, Knu98, Knu11, Knu23]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The plan of the series

Knuth planned TAOCP as one work, not as a shelf of separate books, and the numbering shows it: the chapters run on from volume to volume, so Chapter 5 is in Volume 3 and Chapter 7 begins in Volume 4A. A section number such as 1.2.6 is therefore an address. Its first digit is the chapter, 1.2 is the section, and 1.2.6 the subsection. The handbook cites the book by these numbers on every page, so it pays to know where each volume begins and ends.

### The volumes in print

Five volumes are in print. The table gives each one with the edition that the project follows (spec 07.3) and the chapters it holds.

| Volume | Title | Edition | Chapters |
|---|---|---|---|
| 1 | Fundamental Algorithms | 3rd ed., 1997 | 1 Basic Concepts; 2 Information Structures |
| 2 | Seminumerical Algorithms | 3rd ed., 1997 | 3 Random Numbers; 4 Arithmetic |
| 3 | Sorting and Searching | 2nd ed., 1998 | 5 Sorting; 6 Searching |
| 4A | Combinatorial Algorithms, Part 1 | 1st ed., 2011 | 7 (opening), 7.1 Zeros and Ones, 7.2.1 |
| 4B | Combinatorial Algorithms, Part 2 | 1st ed., 2023 | Mathematical Preliminaries Redux, 7.2.2 Backtrack Programming, with 7.2.2.1 and 7.2.2.2 |

The first three volumes hold two chapters each, but Chapter 7, Combinatorial Searching, outgrew any single book: it fills Volumes 4A and 4B and is not finished. Volume 4C is to carry it further, and Volume 5, on syntactic algorithms, is planned after that. The project maps such a part only when Knuth releases it (spec 07.4).

**Example P0.1.1.** A section number is enough to find a section without any table. Section 2.3.4.5 belongs to Chapter 2, so it is in Volume 1; it is the fifth subsection of 2.3.4, which lies inside Section 2.3, Trees.

**Example P0.1.2.** The converse fails for Chapter 7: one chapter can be split across books. Section 7.2.2.2 (Satisfiability) is in Volume 4B, while Section 7.1.3 (bitwise tricks) is in Volume 4A, so for Chapter 7 the chapter digit is not enough and the table above is needed.

### The fascicles

Because Volume 4 is written over decades, Knuth does not wait for a volume to be complete before printing its sections. He issues them as fascicles, so that new material reaches readers early and readers can send corrections while the text can still change. When the volume appears, the fascicle's text goes into it, often revised.

Three fascicles matter to the handbook.
- Volume 1, Fascicle 1 (2005) describes MMIX, the newer machine of the series. Volume 4 writes its programs for MMIX, so a reader of Chapter 7 needs this fascicle, or P7, the volume of the handbook that teaches the machines.
- Volume 4, Fascicles 5 and 6 held early versions of the material of Volume 4B. The project maps only the text of Volume 4B and keeps the fascicles as a source of errata (spec 07.2).
- Volume 4, Fascicle 7 (2025) gives Section 7.2.2.3, constraint satisfaction, which will go into Volume 4C.

Before a fascicle there is often a pre-fascicle, a draft that Knuth posts on his web page. Drafts change, and their exercise numbers change with them, so a bare number for an exercise of a draft is not a stable name. The project attaches the date of the draft to it, as in `7.2.2.4-224@2026-04-10` (spec 07.5).

**Example P0.1.3.** The same problem arises with printed fascicles. A friend cites "exercise 7.2.2.2-100" and you look it up in Volume 4B; but if your friend was reading Fascicle 6, the number may name a different exercise there. Ask which book the number came from before you start work.

### What the volumes contain

Every volume has the same frame: a preface, the contents, the chapters, the answers to the exercises, appendices of tables and notation, and an index. Inside a chapter each section has its text, its numbered equations, its algorithms and often programs, and then a set of exercises whose answers are at the back of the volume (Section 1.5).

The handbook sorts what it finds in the book into seven kinds of object: definitions, theorems, algorithms, programs, analyses, exercises, and prose that makes a claim (spec 03.1). Each kind gets explained, and each object gets its own node in the map of the project (Chapter 5).

**Example P0.1.4.** Sections differ a great deal in which kinds they contain. Section 1.2.6 is almost all numbered equations, among them eq. 1.2.6(21), Vandermonde's convolution, and has no algorithm at all. Section 1.1 has an algorithm, Algorithm 1.1E for Euclid's method, but no program, while Section 1.3.2 is built around MIX programs and their running times.

**Example P0.1.5.** Most of a student's time goes into the exercises, so their number is the best measure of the size of the work. The edition `c97f505` of the map has 874 exercise nodes for Volume 1, 890 for Volume 2, 942 for Volume 3, 1,464 for Volume 4A and 1,202 for Volume 4B, 5,372 in all. These count every numbered exercise that the first index of the books found, including the 147 exercises of the Mathematical Preliminaries Redux in Volume 4B and the 11 sample exercises in the Notes on the Exercises of Volumes 1 to 3; later editions of the map add exercises that this index missed.
