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

TAOCP is one long work in several volumes, and its chapters are numbered through the whole series: Chapter 5 is in Volume 3, and Chapter 7 starts in Volume 4A. A section number such as 1.2.6 therefore tells you the chapter (1), the section (1.2) and the subsection (1.2.6). The handbook uses these numbers everywhere, so it is worth knowing where each volume begins and ends.

### The volumes in print

The table gives the five volumes in print, with the edition that the project follows (spec 07.3).

| Volume | Title | Edition | Chapters |
|---|---|---|---|
| 1 | Fundamental Algorithms | 3rd ed., 1997 | 1 Basic Concepts; 2 Information Structures |
| 2 | Seminumerical Algorithms | 3rd ed., 1997 | 3 Random Numbers; 4 Arithmetic |
| 3 | Sorting and Searching | 2nd ed., 1998 | 5 Sorting; 6 Searching |
| 4A | Combinatorial Algorithms, Part 1 | 1st ed., 2011 | 7 (opening), 7.1 Zeros and Ones, 7.2.1 |
| 4B | Combinatorial Algorithms, Part 2 | 1st ed., 2023 | Mathematical Preliminaries Redux, 7.2.2 Backtrack Programming, with 7.2.2.1 and 7.2.2.2 |

Chapter 7, Combinatorial Searching, is so large that it fills Volumes 4A and 4B and goes on into later volumes. Volume 4C is to continue it, and Volume 5, on syntactic algorithms, is planned after that. The project maps a later part only when Knuth releases it (spec 07.4).

**Example P0.1.1.** A section number locates the section without a table. Section 2.3.4.5 is in Volume 1, because Chapter 2 is in Volume 1; it is subsection 5 of 2.3.4, which belongs to 2.3 (Trees).

**Example P0.1.2.** Two sections of one chapter can lie in different books. Section 7.2.2.2 (Satisfiability) is in Volume 4B and Section 7.1.3 (bitwise tricks) is in Volume 4A, though both belong to Chapter 7.

### The fascicles

Knuth publishes parts of a future volume early, as fascicles, so that new sections reach readers sooner and readers can send corrections. When the volume appears, the text of the fascicle goes into it, often changed.

Three fascicles matter to the handbook.
- Volume 1, Fascicle 1 (2005) describes MMIX, the newer machine of the series. Volume 4 uses MMIX, so a reader of Chapter 7 needs this fascicle or P7, the volume of the handbook that teaches the machines.
- Volume 4, Fascicles 5 and 6 held early versions of the material of Volume 4B. The project maps only the text of Volume 4B and keeps the fascicles as a source of errata (spec 07.2).
- Volume 4, Fascicle 7 (2025) gives Section 7.2.2.3, constraint satisfaction, which will go into Volume 4C.

Knuth also posts pre-fascicles on his web page. A pre-fascicle is a draft, and its exercise numbers can change from one draft to the next. For that reason the project gives an exercise of a draft a reference with the date of the draft, for example `7.2.2.4-224@2026-04-10` (spec 07.5).

**Example P0.1.3.** A friend cites "exercise 7.2.2.2-100". You look in Volume 4B, but if your friend used Fascicle 6, the number may point to a different exercise there. Ask which book the number came from.

### What the volumes contain

Each volume has a preface, a list of contents, the chapters, the answers to the exercises, appendices with tables and notation, and an index. Each section of a chapter has text, numbered equations, algorithms, often programs, and a set of exercises; the answers are at the back (Section 1.5).

The handbook distinguishes seven kinds of object in the book: definitions, theorems, algorithms, programs, analyses, exercises, and prose that makes a claim (spec 03.1). It explains all of them, and the map of the project gives each one a node (Chapter 5).

**Example P0.1.4.** The kinds of object differ from section to section. Section 1.2.6 of Volume 1 has many numbered equations, for example eq. 1.2.6(21), Vandermonde's convolution, and no algorithm. Section 1.1 has Algorithm 1.1E, Euclid's algorithm, and no program. Section 1.3.2 has MIX programs with their running times.

**Example P0.1.5.** The exercises are what a student spends most time on, so their number gives a sense of the size of the work. Volume 1 has 861 exercises, Volume 2 has 890, Volume 3 has 942, Volume 4A has 1,464 and Volume 4B has 1,202, in all 5,359 (spec 07.2). These are the counts of the extracted text that the project uses.
