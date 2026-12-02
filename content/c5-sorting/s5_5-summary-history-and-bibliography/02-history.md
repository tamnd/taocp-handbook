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

Machine sorting is older than the computer. The census of the United States in 1890 was tabulated on punched cards and sorted by machines that dealt cards into compartments, and when stored-program computers appeared, one of the first things programmers wrote for them was a sorting routine. The internal methods were compared and analysed in reports from 1952 to 1956. The sections below give the line of events as a table of dates, and then the stories behind the dates. The history of each method is also told in the section of Chapter 5 where the method is studied.

### The ideas

The sorting box, the card sorter and the collator did by hand and by electric contact what a computer program later does with distribution and merging, so the computer methods are copies of the card methods.

On cards, a radix sort may start with the highest column or the lowest. Only the lowest-first order works with one pass for each column, and it was probably found by the operators of the machines rather than by the inventors.

Theory came late. The first programs and the first comparisons of methods date from the late 1940s and the early 1950s, and the theory of the cost of sorting grew in the middle 1950s and again at the end of the 1960s.

### Definitions, results and proofs

History has no theorem to prove. The dates below are facts, each given with its year, and they can be checked against the sources in the notes.

### Algorithms and programs

This part has no algorithm of its own; the methods named here are in the sections of Chapter 5.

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

The exercises of Section 5.5 are in the table of the previous file of this chapter, and this file has none of its own.

### Lean

History has no Lean content, and the library has no file on it.

### Notes and history

*The card machines.* The census of 1880 was so slow to tabulate that some of the data gathered were never tabulated. Hollerith, then a young employee of the Census Bureau, built an electric tabulating machine. The operator put a punched card in a press and closed it; pins went through the holes into pools of mercury, completed circuits advanced dials, and opened one of the 26 lids of a sorting box; the operator put the card in that compartment and closed the lid. One operator is reported to have passed 19071 cards through the machine in a working day of 6.5 hours, about 49 cards a minute, while a usual operator worked at about a third of that speed. Hollerith and a second former employee, Powers, founded two companies that later became parts of IBM and Remington Rand. The sorting machine is the origin of the radix methods of Section 5.2.5. Hollerith's patent says that a number of two columns is sorted one column at a time, without saying which column goes first, and the method that starts with the lowest column was probably found by machine operators and passed on by them.

*The first computers.* The designers of the EDVAC were interested in sorting because it is a use of a computer that is not numerical. The programs of von Neumann for merge sorting tested whether the order code was good enough, and special sorting machines gave a standard against which to measure the new computer. Some evidence suggests that the first program written for a stored-program computer was a sorting routine. The report of Eckert and Mauchly of 1945 also pointed out that tape or wire units would let a computer do what the card machines did, at a higher speed. Mauchly in 1946 compared straight insertion, with about $N^2/4$ comparisons on average, with binary insertion, whose count is at most about $N\lg N$ in every case, and showed that two-way merging reaches that count with sequential access only. The second half of his notes treated radix sorting on four tapes with fewer than four passes per digit, which is the subject of Section 5.4.7.

*UNIVAC.* Eckert and Mauchly founded a company that built the BINAC and the UNIVAC, and the Census Bureau received the first UNIVAC. It was not yet clear that computers would pay, since they sorted faster than the card machines but cost more, so the programmers put great effort into fast sorting routines for tape. The UNIVAC I had a memory of 1000 words of 12 characters, and it moved blocks of 60 words to and from tape at 500 words per second. It could read a tape forward or backward, and it could read, write and compute at the same time. The user gave the sort generator the size of a record, the place of up to five keys in it, and the keys that mark the end of the file, and the generator made a sorting program for a file of one reel. The first pass sorted blocks of 60 words in memory by comparison counting, and balanced two-way merge passes followed, reading backward to save time.

*Early analysis.* By 1952 many internal methods were known as folklore, with little theory. Goldenberg sorted one hundred words of 15 bits by an 8-bit key on the Whirlwind and coded five methods. The fastest stored each record in a table cell chosen by its key and then closed the gaps, which loses a record when two keys are equal. Of the other four, two-way merging was the fastest, then radix sorting with base 2, then straight selection, then the bubble sort. Seward in 1954 introduced distribution counting and replacement selection, showed that the first run of a random permutation has the average length $e-1$, and also analysed external sorting on other bulk memories. Demuth in 1956 took cyclic, linear and random-access memories as three abstract models of sorting, with optimal or nearly optimal methods for each, and so helped to lay the base of the theory of the complexity of computation.

*The literature.* Most of the early documents are reports and were not published. Sorting came into print in the surveys of Hosken (1955), Friend (1956) and Davies (1956). Hosken observed that the unit cost of sorting rises, not falls, when the size of an operation grows. Friend gave careful descriptions of many methods, paid attention to buffers and to the tape units, and introduced tree selection, the amphisbaenic sort and forecasting. More surveys followed up to 1967. In November 1962 the ACM held a symposium on sorting, and most of its papers are in the issue of May 1963 of the Communications of the ACM, with a survey of sort generators, a survey of internal sorting in minimum storage, and an early study of sorting on disk files.

*Later developments.* Many algorithms were invented after 1970, and most of them vary the older ideas; a multikey form of quicksort is an example. A line of theory studies adaptive methods that run faster when the input is already close to sorted by some measure. Hardware changes the cost of the methods: the cost of a virtual memory is the subject of Exercise 5.4.9-20, and a study of the caches of modern machines found that finishing quicksort with one pass of straight insertion over the whole array is worse than sorting each short part at once, while its keys are in the cache. In benchmarks of large sorts the input and the output are on disk and the time includes the start of the program. For a million records the cost is mostly start and stop time, so larger sets are used, and a benchmark called MinuteSort asks how many records of 100 characters can be sorted in 60 seconds.
