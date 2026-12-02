---
title: Measuring the sorting methods and choosing one
follows: "5.5"
nodes: [5.5-def-cost-model, 5.5-thm-exact-counts, 5.5-alg-measure]
sources: [Knu98]
reads_with: []
requires: [P3, P4, C5.5.2, C5.5.4]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Measuring the sorting methods and choosing one

### Overview

No sorting method wins in every situation. The size of the file, the length of the records, the need for a stable result, the order of the input and the kind of memory each change the answer, so a choice has to rest on numbers. This part measures eight internal methods in one cost model, proves exact counts for three of them, and turns the tables into rules of choice. The measurements come from programs run on stated inputs, and they describe the model; on a real machine the ratio of a move to a comparison can differ, and a table of this kind can be reversed by it. The guide at the end says where.

### The ideas

A comparison sort spends its time on two things, comparing keys and moving records. Counting both gives a view that does not depend on the machine, and a weight $w$ for a move turns the two counts into one cost, $C+wM$.

The weight decides the winner. If a move costs many times a comparison, the method with the fewest moves wins even when it compares a great deal; straight selection exchanges at most once per round, so it is the method for small files of long records.

Averages over random keys hide the extremes, because they say nothing about how a method treats a file that is already sorted or exactly reversed. A second table therefore gives those two inputs.

Finally, simple methods have counts that depend on almost nothing but $N$. Selection, top-down merging and the radix sort of fixed key length are of this kind, and for them a short argument gives the count exactly.

### Definitions, results and proofs

Before any count can be compared, the operations to be counted must be fixed, and the fixing matters: an exchange is three moves, not one, and a move that writes into a buffer is a move like any other.

**Definition C5.5.5.1 (the cost model of the measuring runs).** A run sorts an array of $N$ records with integer keys. The count $C$ is the number of key comparisons. The count $M$ is the number of record moves, where a move is a write of a whole record into a cell of the array, of a buffer or of a hold place, and an exchange of two records counts as $3$ moves. A method with no key comparison, the radix sort, has $C=0$. The cost with weight $w$ is $C+wM$, and for the radix sort the digit work $6N+300$ is added, as the text of Table 3 says.

Node: 5.5-def-cost-model · Lean: not yet stated

Take straight insertion on the keys $5,2,9$. The step for the key $2$ loads it (one move), compares it with $5$ (one comparison), shifts $5$ (one move) and stores $2$ at the front (one move), so it has $C=1$ and $M=3$. The step for $9$ loads it, compares it with $5$, finds that $5$ is not greater and stores $9$ back, so $C=1$ and $M=2$. The total is $C=2$ and $M=5$; the moves outnumber the comparisons because every step pays a load and a store besides the shifts. An exchange behaves the same way: it uses the hold place once and writes two cells, so sorting $3,1$ by one exchange has $C=1$ and $M=3$.

With the counts defined, three of them can be found exactly, without any measurement.

**Theorem C5.5.5.2 (exact counts in the model, added by the handbook).** (a) Straight selection on $N$ records makes $C=N(N-1)/2$ comparisons on every input, and $M\le3(N-1)$. (b) Top-down merge sort on $N=2^n$ records makes exactly $M=nN$ moves on every input, and $\frac N2n\le C\le nN-N+1$. (c) The radix sort with $d$ digit passes makes $C=0$ and $M=dN$ on every input.

Node: 5.5-thm-exact-counts · Lean: not yet stated

In each case the work divides into units of equal size, a round, a merge level, a pass, and the proof counts one unit and multiplies. The merge sort is the only one with a range, because the comparisons of a merge stop when one run is exhausted, and that depends on the keys.

*Proof.* (a) Round $i$, for $i=1,\ldots,N-1$, finds the smallest of the records $i,\ldots,N$ with $N-i$ comparisons. The sum is $N(N-1)/2$. A round exchanges at most once, so there are at most $N-1$ exchanges and $M\le3(N-1)$. (b) The method splits the array in halves down to single records, and then merges. A merge of two runs of length $h$ writes $2h$ records, one move per record, and the merges of one level write $N$ records. There are $n$ levels, so $M=nN$. A merge of two runs of length $h$ needs at least $h$ comparisons, when one run is all smaller than the other, and at most $2h-1$, because each comparison but the last puts one record in place and the last record needs none. Level $k$, for $k=1,\ldots,n$, has $N/2^k$ merges with $h=2^{k-1}$. So the least count is $\sum_kN/2=nN/2$ and the greatest count is $\sum_k(N/2^k)(2^k-1)=nN-(N-1)$. (c) Each pass writes each record once and compares no key. $\square$

The run of Algorithm C5.5.5.3 below has $N=6$, and straight selection made $C=15=6\cdot5/2$ and $M=12\le15$, as part (a) says. Part (b) needs $N$ a power of 2, so take the first eight keys of the same generator and seed, the six keys of the run and then $519197$ and $221401$. The merge sort made $M=24=3\cdot8$ and $C=15$, which lies between $12$ and $8\cdot3-7=17$. The radix sort on the six keys made $M=18=3\cdot6$.

For a larger case, $N=256$ and $n=8$, the merge sort makes $M=2048$ and $1024\le C\le1793$. Table 2 has $C=1024$ for the sorted and the reversed input, which is the least count, and Table 1 has $C=1728.8$ for random keys, which is near the greatest. So random keys leave the merge sort close to its worst comparison count, and ordered input brings it to its best.

### Algorithms and programs

The tables below are produced by one procedure, and the procedure has to be exact, so that every reader gets the same numbers: the keys come from a fixed generator, and every counter lives inside the method being measured.

**Algorithm C5.5.5.3 (the measuring run).** Input: a method $A$ from the eight of Table 1, a size $N$, a number $r$ of repeats, a base seed $s_0$. Output: the average $\bar C$ and $\bar M$ over the $r$ inputs.

Node: 5.5-alg-measure · Lean: not yet stated

Each method works on a copy of the input, adds to the counters at each comparison and move, and has its output checked against the sorted input.

```text
procedure Generate(N, s):
    x <- s
    repeat N times:
        x <- (69069 * x + 1) mod 2^32
        emit (x >> 12) mod 10^6
procedure Measure(A, N, r, s0):
    totalC <- 0;  totalM <- 0
    for i in 0..r-1:
        input <- Generate(N, s0 + i)
        work <- copy of input;  c <- 0;  m <- 0
        run A on work, adding 1 to c at each key comparison and the move cost to m
        assert work equals sorted(input)
        totalC <- totalC + c;  totalM <- totalM + m
    return (totalC / r, totalM / r)
```

To see the counters at work, take the seed $20250101$ and $N=6$. The generator gives $x_1=69069\cdot20250101+1\bmod2^{32}=2789854770$ and $x_1\gg12=681116$, and the next two steps give $748618$ and $225$. The six keys are $681116,\ 748618,\ 225,\ 928720,\ 214752,\ 624774$, and the method is straight insertion.

| Step | Key loaded | Comparisons | Moves | Array after the step |
|---|---|---|---|---|
| 1 | 748618 | 1 | 2 | 681116, 748618, 225, 928720, 214752, 624774 |
| 2 | 225 | 2 | 4 | 225, 681116, 748618, 928720, 214752, 624774 |
| 3 | 928720 | 1 | 2 | 225, 681116, 748618, 928720, 214752, 624774 |
| 4 | 214752 | 4 | 5 | 225, 214752, 681116, 748618, 928720, 624774 |
| 5 | 624774 | 4 | 5 | 225, 214752, 624774, 681116, 748618, 928720 |

The totals are $C=12$ and $M=18$. The same six keys under the other methods give $C=10$ and $M=20$ for Shellsort, $14$ and $24$ for bubble, $15$ and $12$ for selection, $17$ and $30$ for heapsort, $25$ and $18$ for quicksort, $11$ and $16$ for merge, $0$ and $18$ for radix. All eight outputs equal the sorted list $225,\ 214752,\ 624774,\ 681116,\ 748618,\ 928720$. Even on six keys the spread is visible: selection moves least among the comparison methods, quicksort compares most, and radix never compares.

The loop keeps one invariant: after $i$ runs, the counters hold the sums over those runs, and the sorted check has passed for each. The counters change only inside the methods, so they count exactly the operations of Definition C5.5.5.1, and since neither the inputs nor the methods make a random choice, a run can be repeated with the same result. One run costs the time of the method on $N$ keys; the sorted check adds $O(N\log N)$ and the generator $O(N)$.

The eight methods are used in the following forms, and the exact counts depend on these conventions. Straight insertion shifts each record left past larger keys. Shellsort is insertion with the gaps $3h+1$, that is $1,4,13,40,\ldots$ below $N$. Bubble sort passes over the array, exchanges adjacent records that are out of order, and stops at the last exchange of the pass. Straight selection exchanges the smallest remaining record with the record at the front. Heapsort builds a heap and then moves the root to its final cell, with the sift of the held record. Quicksort takes the median of the first, middle and last key as pivot, partitions with two pointers, and recurses on the smaller part first. The merge sort splits in halves, sorts them, and merges, with a buffer of $N$ records. The radix sort uses $3$ passes of base $100$ on the six-digit key, by counting, from the least digit. Three conventions fix the counts: the median of three always counts $3$ comparisons; an exchange in the partition counts $3$ moves even when the two pointers meet at one cell; and the merge sort counts only the writes into the buffer, so the copy back into the array is free.

### Tables

#### Table 1: average counts on random keys

The inputs are $r=40$ files for $N=16$, $r=20$ for $N=256$ and $r=5$ for $N=4096$, with the generator of Algorithm C5.5.5.3 and the seeds $20250101+i$ for $i=0,\ldots,r-1$. Each entry is the mean of $C$ or of $M$, from a python3 program.

| Method | $C$ at 16 | $M$ at 16 | $C$ at 256 | $M$ at 256 | $C$ at 4096 | $M$ at 4096 |
|---|---|---|---|---|---|---|
| straight insertion | 76.4 | 94.3 | 16426.5 | 16687.8 | 4181005.8 | 4185106.8 |
| Shellsort (gaps 3h+1) | 53.6 | 89.3 | 2469.7 | 3690.9 | 80325.6 | 109831.0 |
| bubble | 108.5 | 193.1 | 31930.5 | 48533.6 | 8371584.4 | 12530750.4 |
| straight selection | 120.0 | 38.1 | 32640.0 | 749.9 | 8386560.0 | 12257.4 |
| heapsort | 80.7 | 97.5 | 3310.6 | 2595.3 | 85643.4 | 57809.8 |
| quicksort, median of 3 | 120.2 | 61.5 | 3207.8 | 1700.0 | 71082.0 | 38772.0 |
| merge, top down | 46.0 | 64.0 | 1728.8 | 2048.0 | 43965.0 | 49152.0 |
| radix, base 100, 3 passes | 0.0 | 48.0 | 0.0 | 768.0 | 0.0 | 12288.0 |

The table separates the quadratic methods from the others at once. For $N=4096$ the ratio of $C$ to $N\lg N=49152$ is $1.63$ for Shellsort, $1.74$ for heapsort, $1.45$ for quicksort and $0.89$ for the merge sort, so these four stay within a small factor of $N\lg N$. The ratio of $C$ to $N^2$ is $0.249$ for insertion and $0.499$ for bubble, near $1/4$ and $1/2$, which are the leading constants of their mean counts.

#### Table 2: sorted and reversed input, $N=256$

The file is the output of the generator of Algorithm C5.5.5.3 with $N=256$ and the seed $5$. The sorted input is this file in increasing order, and the reversed input is the same file in decreasing order. Each is one input, so there is no average.

| Method | $C$ sorted | $M$ sorted | $C$ reversed | $M$ reversed |
|---|---|---|---|---|
| straight insertion | 255 | 510 | 32640 | 33150 |
| Shellsort (gaps 3h+1) | 1101 | 2202 | 1883 | 3178 |
| bubble | 255 | 0 | 32640 | 97920 |
| straight selection | 32640 | 0 | 32640 | 384 |
| heapsort | 3452 | 2738 | 3106 | 2408 |
| quicksort, median of 3 | 2186 | 384 | 2197 | 768 |
| merge, top down | 1024 | 2048 | 1024 | 2048 |
| radix, base 100, 3 passes | 0 | 768 | 0 | 768 |

#### Table 3: the cost $C+wM$ for three weights

The cost is $C+wM$ with $w=1,4,16$, from the averages of Table 1. For the radix sort the digit work $6N+300$ is added: a count and a placement for each record in each of $3$ passes, and $100$ counters in each pass. The least cost in each column is the best method for that case.

| Method | 16, $w=1$ | 16, $w=4$ | 16, $w=16$ | 4096, $w=1$ | 4096, $w=4$ | 4096, $w=16$ |
|---|---|---|---|---|---|---|
| straight insertion | 171 | 454 | 1585 | 8366113 | 20921433 | 71142715 |
| Shellsort (gaps 3h+1) | 143 | 411 | 1482 | 190157 | 519650 | 1837622 |
| bubble | 302 | 881 | 3198 | 20902335 | 58494586 | 208863591 |
| straight selection | 158 | 272 | 730 | 8398817 | 8435590 | 8582678 |
| heapsort | 178 | 471 | 1641 | 143453 | 316883 | 1010600 |
| quicksort, median of 3 | 182 | 366 | 1104 | 109854 | 226170 | 691434 |
| merge, top down | 110 | 302 | 1070 | 93117 | 240573 | 830397 |
| radix, base 100, 3 passes | 444 | 588 | 1164 | 37164 | 74028 | 221484 |

#### Table 4: the properties of the measured methods

Speed is not the only thing that separates the methods; stability and extra space decide a choice as often, and Table 4 gathers them.

| Method | Stable | Extra space | Worst case | Section |
|---|---|---|---|---|
| straight insertion | yes | none | order $N^2$ | 5.2.1 |
| Shellsort | no | none | depends on the gaps | 5.2.1 |
| bubble | yes | none | order $N^2$ | 5.2.2 |
| straight selection | no | none | order $N^2$ comparisons on every input | 5.2.3 |
| heapsort | no | none | order $N\log N$ | 5.2.3 |
| quicksort, median of 3 | no | a stack of $O(\log N)$ cells | order $N^2$ is possible | 5.2.2 |
| merge, top down | yes | a buffer of $N$ records | order $N\log N$ | 5.2.4 |
| radix, base 100 | yes | a buffer of $N$ records and 100 counters | order $N$ for fixed key length | 5.2.5 |

The entries on stability describe the programs of this part. Selection with exchanges is not stable, because an exchange carries the record at the front behind keys equal to it.

### A guide to choosing a method

The rules below read the tables above and apply to one file in memory. Each names the number it rests on.

1. **Very small files.** For $N$ near $16$ and cheap moves, the merge sort has the least cost (Table 3, $w=1$), and straight insertion is within $60$ percent of it and is the shortest program. If a move is $4$ or more times as costly as a comparison, straight selection wins at $N=16$ (Table 3, $w=4$ and $w=16$), because it makes at most $N-1$ exchanges. For $N$ of about five or six records, merge insertion of Section 5.3.1 makes the fewest comparisons, and it can be written as straight-line code.
2. **Short fixed-length keys and large $N$.** The radix sort has the least cost for $N=4096$ at every weight (Table 3). It needs a buffer of $N$ records, and its cost grows with the number of digits, so it is not the best at $N=16$, where the digit work dominates (Table 3). Use it when the keys are integers or short strings. A radix sort on linked lists, Section 5.2.5, avoids the buffer.
3. **General keys, no extra memory.** Quicksort has the least cost among the comparison methods of Table 3 at $N=4096$ for $w\ge4$, and heapsort costs $1.31$ times as much at $w=1$ and $1.46$ times as much at $w=16$. Heapsort has a guaranteed order $N\log N$ and quicksort does not, so a file that an adversary may choose is a case for heapsort, or for quicksort with a better choice of pivot. The median of three makes a bad file unlikely and does not make it impossible.
4. **A stable result.** Use the merge sort, a list merge of Section 5.2.4, or the radix sort. Straight insertion is stable and costs $N^2/4$ comparisons, so it fits only small files. Quicksort, heapsort and Shellsort are not stable.
5. **Nearly sorted input.** Straight insertion makes $C=255$ and $M=510$ on the sorted file with $N=256$, which ties bubble sort for the fewest comparisons in Table 2, and its work grows with the number of inversions. Heapsort gains nothing from the order: it makes $3452$ comparisons on the sorted file against $3310.6$ on random files. The merge sort makes $1024$ comparisons against $1728.8$, the least count of Theorem C5.5.5.2(b), but its moves stay at $2048$ (Table 2 against Table 1).
6. **Long records.** Compare the cost at a large $w$. Selection has the fewest moves of the comparison methods (Table 1), and quicksort has the fewest moves of the $N\log N$ methods. For records much longer than keys, sort a file of keys with links or indexes and move each record once: use the list sorts of Chapter 5, or the keysort of Section 5.4.9.
7. **Many comparisons at the same time.** If the hardware can make many comparisons in one step, the sorting networks of Section 5.3.4, such as Batcher's, beat the methods above, which compare one pair at a time.
8. **A file larger than the memory.** The methods above do not apply. Merge, with the pattern that suits the device: polyphase for tapes (Section 5.4.2), the radix distribution of Section 5.4.7, and the buffers, forecasting and trees of Section 5.4.9 for disks.

The weights in Table 3 are three samples. The true ratio of a move to a comparison depends on the machine and on the length of the record, and the rules change where the lines of the table cross.

### The exercises

Exercise 1 is a one-line summary of the whole chapter and the right place to start; Exercise 2 then applies the timing table to a concrete choice, and Exercise 4 asks which of the methods in that table are parsimonious, which tests the reading of the counts above. Exercises 3 and 5 lead further: the first is a research-level construction of a stable sort in minimum storage, the second a call for a benchmark with non-random keys.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.5-1 | 5 |  | A one-line summary of the chapter that generalizes Theorem A of Section 5.4.6 | not yet stated | not yet in X3 |
| 5.5-2 | 20 |  | Choosing a list sort for six-digit keys from the MIX timing table | not yet stated | not yet in X3 |
| 5.5-3 | 37 |  | A stable sort in minimum storage in $O(N(\log N)^2)$ time | not yet stated | not yet in X3 |
| 5.5-4 | 28 | ▶ | Which sorting methods of the timing table are parsimonious | not yet stated | not yet in X3 |
| 5.5-5 | 46 |  | A sorting benchmark of lasting interest with non-random keys | not yet stated | not yet in X3 |

### Lean

The Lean library has no file on the cost counts of the measured sorting methods, so the definition, the theorem and the measuring run of this part are stated and proved on paper only. The tables are the output of a program, which is evidence for the model and not a proof about it. Theorem C5.5.5.2 is the part most within reach of a formal proof, since each count is a sum over rounds, levels or passes.

### Notes and history

Counting key comparisons and record moves separately is the usual way to compare sorting programs when the machine is not fixed, and the weight $w$ is the single parameter that carries the machine into the comparison. The next file tells how the methods came about.
