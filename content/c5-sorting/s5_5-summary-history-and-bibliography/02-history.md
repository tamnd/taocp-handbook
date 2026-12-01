---
title: The history of sorting
follows: "5.5"
nodes: []
sources: [Knu98]
reads_with: []
requires: [P3, P4]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## The history of sorting

### Overview

Machine sorting goes back to the card machines of the census of the United States of 1890. Some evidence points to a sorting routine among the first programs of a stored-program computer, and the internal methods were compared and analysed in reports from 1952 to 1956. This part gives the line of events, with a table of dates, and a note on later developments. The history of each method is also told in the section of Chapter 5 where the method is studied.

### The ideas

**Machines before computers.** The sorting box, the card sorter and the collator did the work of a distribution and a merge by hand and by electric contact. The computer methods copy them.

**The order of the digits.** A radix sort on cards can start with the highest column or with the lowest. Starting with the lowest column is the method that works with a pass for each column, and it was probably found by the operators of the machines.

**Theory comes late.** The first programs and the first comparisons of methods were made in the late 1940s and the early 1950s. The theory of the cost of sorting grew in the middle 1950s and again at the end of the 1960s.

### Definitions, results and proofs

This part has no definition and no theorem. The facts below are history. Each one is given with its date, and none of them is a mathematical statement.

### Algorithms and programs

This part has no algorithm. The methods that are named here are in the sections of Chapter 5.

### Tables

#### Table 1: dates in the history of sorting

| Year | Event |
|---|---|
| 1890 | About 100 tabulating machines of Hollerith are used for the census of the United States. They sort cards into 26 compartments. |
| 1894 | A patent of Gore describes a card sorter that starts with the tens column. |
| 1901, 1904 | Hollerith patents a machine with an automatic card feed, the shape of the later card sorters. |
| 1929 | A book of Feindler is the first known text that gives the sort that starts with the lowest column. |
| 1936 | The earliest known manual of the IBM sorter gives the lowest column first. The collator, a machine that merges two sorted decks, appears in the same year. |
| 1945 | Von Neumann writes programs for internal merge sorting, to test an order code for the EDVAC. Zuse writes a program for straight insertion in his Plankalkül. A report of Eckert and Mauchly describes radix sorting and merging, both balanced and two-way, on four magnetic wire or tape units. |
| 1946 | Mauchly lectures on sorting and collating at the Moore School. These notes are the first published discussion of sorting on a computer. |
| 1948 | Snyder designs a two-way merge with six input buffers that overlaps reading, writing and computing completely. |
| 1951 | The UNIVAC I is dedicated. |
| 1952 | A sort generator for the UNIVAC is described in a report, and is called the first major software routine for automatic programming. Goldenberg analyses five internal methods for the Whirlwind. |
| 1954 | Seward writes a thesis with distribution counting and replacement selection. |
| 1955, 1956 | Three surveys of sorting appear in print: by Hosken, by Friend and by Davies. |
| 1956 | Demuth writes a thesis on three abstract models of sorting, with cyclic, linear and random-access memory. |
| 1956 to 1964 | Address calculation (1956), merge insertion, radix exchange, cascade merge and Shellsort (1959), polyphase merge and tree insertion (1960), the oscillating sort and quicksort (1962), heapsort and Batcher's merge exchange (1964). |

### The exercises

See the table of the exercises of Section 5.5 in the previous file of this chapter. This file has no exercise of its own.

### Lean

The history has no Lean content. A search of the `TAOCP` folder of the Lean project for sorting history finds no file.

### Notes and history

*The card machines.* The census of 1880 was so slow to tabulate that some of the data that had been gathered were never tabulated. Hollerith, then a young employee of the Census Bureau, built an electric tabulating machine. The operator put a punched card in a press and closed it. Pins went through the holes into pools of mercury, completed circuits advanced dials, and opened one of the 26 lids of a sorting box. The operator put the card in that compartment and closed the lid. One operator is reported to have passed 19071 cards through the machine in a working day of 6.5 hours, about 49 cards a minute. A usual operator worked at about one third of this speed. Hollerith and a second former employee, Powers, founded two companies that later became parts of the firms IBM and Remington Rand. The sorting machine is the origin of the radix sorting methods of Section 5.2.5. The patent of Hollerith says that a number of two columns is sorted one column at a time, without saying which column goes first. The method that starts with the lowest column was probably found by machine operators and passed on to others.

*The first computers.* The designers of the EDVAC were interested in sorting because it is a use of a computer that is not numerical. The programs of von Neumann for merge sorting tested whether the order code was good enough, and special sorting machines gave a standard against which to measure the new computer. Some evidence suggests that the first program written for a stored-program computer was a sorting routine. The report of Eckert and Mauchly of 1945 also pointed out that tape or wire units would let a computer do what the card machines did, at a higher speed. Mauchly in 1946 compared straight insertion, with about $N^2/4$ comparisons on average, with binary insertion, whose count is at most about $N\lg N$ in every case, and he showed that two-way merging reaches that count with sequential access only. The second half of his notes treated radix sorting on four tapes with fewer than four passes per digit, which is the subject of Section 5.4.7.

*UNIVAC.* Eckert and Mauchly founded a company that built the BINAC and the UNIVAC. The Census Bureau received the first UNIVAC. At the time it was not clear that computers would pay, since they sorted faster than the card machines and cost more, and the programmers put great effort into fast sorting routines for tape. The UNIVAC I had a memory of 1000 words of 12 characters, and it moved blocks of 60 words to and from tape at 500 words per second. It could read a tape forward or backward, and it could read, write and compute at the same time. The user gave the sort generator the size of a record, where up to five keys lie in it, and the keys that mark the end of the file, and the generator made a sorting program for a file of one reel. The first pass sorted blocks of 60 words in memory by comparison counting, and then balanced two-way merge passes followed. It read backward to save time.

*Early analysis.* By 1952 many internal methods were known as folklore, with little theory. Goldenberg sorted one hundred words of 15 bits by an 8-bit key on the Whirlwind and coded five methods. The fastest one stored each record in a table cell chosen by its key and then closed the gaps, which loses a record when two keys are equal. Of the other four, two-way merging was the fastest, then radix sorting with 2 as the base, then straight selection, then the bubble sort. Seward in 1954 introduced distribution counting and replacement selection, showed that the first run of a random permutation has the average length $e-1$, and also analysed external sorting on other bulk memories. Demuth in 1956 considered cyclic, linear and random-access memories as three abstract models of sorting, with optimal or nearly optimal methods for each one. It helped to lay the base of the theory of the complexity of computation.

*The literature.* Most of the early documents are reports and were not published. Sorting came into print in the surveys of Hosken (1955), Friend (1956) and Davies (1956). Hosken observed that the unit cost of sorting rises, not falls, when the size of an operation grows. Friend gave careful descriptions of many methods and paid attention to buffers and to the tape units, and he introduced tree selection, the amphisbaenic sort and forecasting. More surveys followed in the years up to 1967. In November 1962 a symposium on sorting of the ACM took place, and most of its papers are in the issue of May 1963 of the Communications of the ACM, with a survey of sort generators, a survey of internal sorting in minimum storage, and an early study of sorting on disk files.

*Later developments.* Many algorithms were invented after 1970, and most of them vary the older ideas. A multikey form of quicksort is an example. A line of theory studies adaptive methods that run faster when the input is already close to sorted by some measure. Hardware changes the cost of the methods: the cost of a virtual memory is discussed in Exercise 5.4.9-20, and a study of the caches of modern machines found that finishing quicksort with one pass of straight insertion over the whole array is worse than sorting each short part at once, when its keys are in the cache. For benchmarks of large sorts the input and the output are on disk and the time includes the start of the program. For a million records the cost is mostly start and stop time, and larger sets are used. A benchmark called MinuteSort asks how many records of 100 characters can be sorted in 60 seconds.
