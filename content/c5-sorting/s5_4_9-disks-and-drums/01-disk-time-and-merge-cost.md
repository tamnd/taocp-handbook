---
title: Disk time, latency and the cost of a merge
follows: "5.4.9"
nodes: [5.4.9-def-access-time, 5.4.9-thm-latency, 5.4.9-thm-merge-time, 5.4.9-alg-fifo-merge]
sources: [Knu98]
reads_with: []
requires: [P3, P4, C5.5.4.7]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Disk time, latency and the cost of a merge

### Overview

A disk or a drum gives fast access to any part of the stored data, and it moves blocks of consecutive words at a high rate. A tape has the second property only. The cost of a sort on a disk is therefore not a count of passes. Each command to the device pays a time for the arm to move, a time for the disk to turn to the right place, and a time for the data to pass the head. A merge of $P$ files with small buffers pays the first two many times.

This part of the chapter builds the model of the time of one command, proves the mean latency of a partial-track read when the controller may start in the middle of the block, and derives the time of a $P$-way merge as a linear function of $P$. It then gives a merge on a complete $P$-ary tree with a hand run. The next part uses the linear form to choose the best tree.

### The ideas

**Three times for each command.** Seek is the time to move the arm to the right cylinder. Latency is the time for the right sector to arrive under the head. Transmission is the time for the data to pass the head. A drum has a head for each track, so its seek time is zero.

**Start anywhere in the block.** To read a part of a track, the controller does not have to wait for the first word of the part to arrive. It may start at once, put the words in the right places of the buffer, and wait for the rest. The command ends when every word has passed once, so it never lasts more than one turn.

**Small buffers cost seeks.** A merge with $P$ input files and one output file shares the memory among $P+1$ buffers. A smaller buffer means more commands, so more seek and latency time. A smaller $P$ gives larger buffers but more passes.

### Definitions, results and proofs

**Definition C5.5.4.9.1 (the time of a disk command).** A disk device has a rotation time $R$, and it moves $c_0$ characters in one rotation of one track. A command moves $n$ characters, all on one cylinder. Its time is seek plus latency plus transmission. The seek time from cylinder $i$ to cylinder $j$ is $\sigma(|i-j|)$ for a given function $\sigma$ with $\sigma(0)=0$. The transmission time of $n$ characters is $nR/c_0$. A drum is a disk with $\sigma=0$.

Node: 5.4.9-def-access-time · Lean: not yet stated

*Explanation.* Let $R=20$ ms, $c_0=8000$ characters, and $\sigma(d)=8+0.1d$ ms for $d>0$ on a disk of 300 cylinders. The transmission time is $n/400$ ms. If $i$ and $j$ are drawn uniformly from $1..300$, the mean of $|i-j|$ is $(300^2-1)/900\approx 99.999$, so a random seek takes about $18.0$ ms.

*Example 1.* A full track, $n=8000$, read at a random cylinder. The seek is $18.0$ ms, the transmission is $20$ ms, and the latency is $0$ if the controller starts at once (Theorem C5.5.4.9.2). The time is $38.0$ ms.

*Example 2.* A block of $n=1000$ characters, one eighth of a track, at the same disk. The transmission is $2.5$ ms. By Theorem C5.5.4.9.2 with $x=1/8$ the mean latency is $\tfrac12(1-\tfrac1{64})\cdot 20=9.84$ ms. The mean time is $18.0+9.84+2.5=30.3$ ms. Reading eight such blocks one at a time costs $243$ ms, and reading the whole track costs $38.0$ ms.

**Theorem C5.5.4.9.2 (the mean latency of a partial track, added by the handbook).** A command reads or writes the fraction $x$ of a track, $0<x\le1$. The disk is at a uniformly random angle when the command arrives. If the controller may start at once and place each word at its own place in the buffer, then the command never takes more than one rotation, and the mean latency is $\tfrac12(1-x^2)$ rotations, which is $0$ for $x=1$.

Node: 5.4.9-thm-latency · Lean: not yet stated

*Plan.* Measure the angle in rotations from the start of the data, and split the position of the head into two cases: inside the data and outside.

*Proof.* Let $\theta\in[0,1)$ be the angle of the head, with the data on $[0,x)$. If $\theta<x$ the head is on the data, the controller starts at once, and the command ends when the head returns to $\theta$ after one full rotation. The time is $1$ rotation, of which $x$ is transmission, so the latency is $1-x$. If $\theta\ge x$ the head waits $1-\theta$ rotations for the start of the data, then transmits for $x$. The time is $1-\theta+x\le 1-x+x=1$, and the latency is $1-\theta$. The two cases never exceed one rotation. The mean latency is $\int_0^x(1-x)\,d\theta+\int_x^1(1-\theta)\,d\theta=x(1-x)+\tfrac12(1-x)^2=\tfrac12(1-x)(1+x)=\tfrac12(1-x^2)$. $\square$

*Example 1.* With $x=\tfrac12$ the mean latency is $\tfrac38$ rotation. A numerical integration with 200000 points gives $0.37500$. For $R=20$ ms this is $7.5$ ms, against $10$ ms if the controller must wait for the start of the data.

*Example 2.* With $x=\tfrac14$ the mean is $\tfrac{15}{32}=0.46875$ rotation, which is $9.375$ ms. For $x=\tfrac34$ it is $\tfrac{7}{32}$ rotation, which is $4.375$ ms. For $x=1$ it is $0$.

**Theorem C5.5.4.9.3 (the time of a $P$-way merge, added by the handbook).** A $P$-way merge reads $P$ files with $L$ characters in all and writes one file of $L$ characters. The memory of $M$ characters is divided in $P+1$ buffers of $B=M/(P+1)$ characters, and $B$ divides $L$. Each command takes $s$ for seek and latency together and $\tau B$ for transmission. The computing time is $\kappa$ for each character. No reading, writing or computing overlap. The time of the merge is $(\alpha P+\beta)L$ with $\alpha=2s/M$ and $\beta=2s/M+2\tau+\kappa$.

Node: 5.4.9-thm-merge-time · Lean: not yet stated

*Plan.* Count the commands, then the transmission and the computing, then put $B=M/(P+1)$.

*Proof.* The merge reads $L$ characters in blocks of $B$ and writes $L$ characters in blocks of $B$, so it gives $2L/B$ commands. They cost $2Ls/B=2s(P+1)L/M$ for seek and latency. The transmission of $2L$ characters costs $2\tau L$, and the computing costs $\kappa L$. The sum is $\bigl(\tfrac{2s}{M}P+\tfrac{2s}{M}+2\tau+\kappa\bigr)L$. $\square$

*Example 1.* Let $s=30$ ms, $\tau=0.0025$ ms per character (the disk of Definition C5.5.4.9.1), $\kappa=0.002$ ms, and $M=64000$. Then $\alpha=0.0009375$ and $\beta=0.0079375$ ms per character, and $\beta/\alpha=8.47$. A 4-way merge of $10^6$ characters takes $(4\alpha+\beta)10^6=11687.5$ ms.

*Example 2.* A 16-way merge of the same $10^6$ characters takes $(16\alpha+\beta)10^6=22937.5$ ms. To merge 256 equal runs, four passes of 4-way merge cost $46750$ ms and two passes of 16-way merge cost $45875$ ms. The larger order wins here, although each pass is slower. For a smaller memory the result reverses.

### Algorithms and programs

**Algorithm C5.5.4.9.4 (merge on the complete $P$-ary tree).** Input: $S$ sorted runs of equal length, $P\ge2$. Output: one sorted run. The merge pattern is the complete $P$-ary tree with $S$ leaves, so it has the least external path length (Theorem C5.5.4.7.3).

Node: 5.4.9-alg-fifo-merge · Lean: not yet stated

*The idea.* Put the runs in a queue. Add enough empty runs at the front so that the number of runs is $1$ modulo $P-1$. Take the first $P$ runs of the queue, merge them, and put the result at the rear. Repeat until one run is left. The empty runs have length zero, so merging them reads nothing.

*The steps.*

```text
procedure FifoMerge(runs[1..S], P):
    d <- (1 - S) mod (P - 1)               # number of empty runs, 0 <= d < P-1
    queue <- d empty runs, then runs[1..S] # empty runs are first
    while |queue| > 1:
        take the first P runs of queue
        merge them into one run R
        append R at the rear of queue
    return the only run of queue
```

*A worked run.* $S=9$, $P=4$, runs $r_1,\ldots,r_9$. Then $d=(1-9)\bmod 3=1$. The queue is $e,r_1,\ldots,r_9$ with $e$ empty. Merge $e,r_1,r_2,r_3$ into $A$. The queue is $r_4,\ldots,r_9,A$. Merge $r_4,r_5,r_6,r_7$ into $B$. The queue is $r_8,r_9,A,B$. Merge them into the result. The leaves $r_1,\ldots,r_7$ are at depth $2$, and $r_8,r_9$ are at depth $1$, so $E=7\cdot2+2=16$. This equals $E_{\min}(4,9)=2\cdot 9-\lfloor(16-9)/3\rfloor=16$.

*Correctness.* Invariant: before each merge the number of runs in the queue is $1$ modulo $P-1$, because each merge replaces $P$ runs with $1$. So the last merge has exactly $P$ runs. Each merge writes a sorted run, so the last run is sorted and holds all records.

*Cost.* The cost is the external path length of the merge tree, counted over the real runs. Give each run its length in runs: 0 for an empty run and 1 for a real one. The queue is in order of length at every step. At the start it holds the empty runs and then the real ones. The first merge takes all $d<P-1$ empty runs and at least two real runs, so after it every run has length at least 1, and the new run has length at least 2, which is at least the length of every run in the queue. A later merge takes the first $P$ runs of a queue in order. The $i$-th of them is at least the $i$-th run taken by the previous merge, since those runs stood in front of it in the same ordered queue. So the new run is at least the run written by the previous merge. So each new run is at least the last run of the queue, and the queue stays in order. Then the first $P$ runs of the queue are the $P$ shortest, and the queue performs Huffman's algorithm for $P$-ary trees (Section 2.3.4.5) on the $S$ weights 1 and the $d$ weights 0. That algorithm gives the least weighted path length, which is the least external path length of a $P$-ary tree with $S$ leaves. By Theorem C5.5.4.7.3 this is $E_{\min}(P,S)=qS-\lfloor(P^q-S)/(P-1)\rfloor$ with $q=\lceil\log_P S\rceil$. Each record is read and written once at each level above it, so the merge moves $E_{\min}(P,S)$ runs of records.

### Tables

#### Table 1: the mean latency of a partial track

The values of $\tfrac12(1-x^2)$ in rotations and in ms for $R=20$ ms, and the value of the integral by the midpoint rule with 200000 points.

| $x$ | $\tfrac12(1-x^2)$ | ms | integral |
|---|---|---|---|
| 1/4 | 0.46875 | 9.375 | 0.46875 |
| 1/2 | 0.37500 | 7.500 | 0.37500 |
| 3/4 | 0.21875 | 4.375 | 0.21875 |
| 1 | 0 | 0 | 0 |

### The exercises

The table of the 31 exercises of Section 5.4.9 is in the last file of this chapter. The exercises 1 to 4 belong to this file.

### Lean

A search of the `TAOCP` folder of the Lean project for disk, latency and seek finds no file on this topic. The integral of Theorem C5.5.4.9.2 and the linear time of Theorem C5.5.4.9.3 are not in Lean yet. For the number of levels, Mathlib has `Nat.clog` (file `Mathlib/Data/Nat/Log.lean`).

### Notes and history

The linear form $(\alpha P+\beta)L$ for the time of a merge on a disk is the basis of the theory of merge patterns for disks in the next file. The handbook fixes the model with explicit constants so that each number in the examples can be recomputed.
