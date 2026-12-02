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

A tape merge is priced in passes, because a tape can only move forward and every pass is a full reading of the file. A disk or a drum is different: any part of the data is reachable at once, and consecutive words move at a high rate. So the price of a sort on a disk is not a count of passes. Each command pays for the arm to move, for the disk to turn to the right place and for the data to pass the head, and a merge of $P$ files with small buffers issues many commands and pays the first two prices over and over. The time of a $P$-way merge turns out to be a linear function of $P$, and that linear form is what the next part uses to choose the best tree. The reader needs the extremal trees of Section 5.4.7.

### The ideas

A command has three costs. Seek is the time to move the arm to the right cylinder, latency is the time for the right sector to come under the head, and transmission is the time for the data to pass the head. A drum has a head for each track, so its seek time is zero.

The latency can be cut by a simple trick. To read part of a track, the controller need not wait for the first word of that part to arrive. It can start at once, store each word at its own place in the buffer, and collect the rest as it comes round. The command ends when every word has passed the head once, so it never lasts more than one turn.

The merge turns these costs into a trade. A merge with $P$ inputs and one output shares the memory among $P+1$ buffers, so a larger $P$ means smaller buffers, hence more commands and more seek and latency time; a smaller $P$ gives big buffers but needs more passes. The linear form below measures exactly this trade.

### Definitions, results and proofs

Before anything can be minimised, the time of one command has to be written down.

**Definition C5.5.4.9.1 (the time of a disk command).** A disk device has a rotation time $R$, and it moves $c_0$ characters in one rotation of one track. A command moves $n$ characters, all on one cylinder. Its time is seek plus latency plus transmission. The seek time from cylinder $i$ to cylinder $j$ is $\sigma(|i-j|)$ for a given function $\sigma$ with $\sigma(0)=0$. The transmission time of $n$ characters is $nR/c_0$. A drum is a disk with $\sigma=0$.

Node: 5.4.9-def-access-time · Lean: not yet stated

The constants below serve for every example of this part. Let $R=20$ ms, $c_0=8000$ characters, and $\sigma(d)=8+0.1d$ ms for $d>0$ on a disk of 300 cylinders. Transmission then takes $n/400$ ms. If $i$ and $j$ are drawn uniformly from $1..300$, the mean of $|i-j|$ is $(300^2-1)/900\approx 99.999$, so a random seek takes about $18.0$ ms, which is already close to the time of one full rotation.

Read a full track, $n=8000$, at a random cylinder. The seek takes $18.0$ ms and the transmission $20$ ms; the latency is $0$ if the controller starts at once (Theorem C5.5.4.9.2), so the command takes $38.0$ ms. Now take a block of $n=1000$ characters, one eighth of a track. Transmission takes $2.5$ ms, and by Theorem C5.5.4.9.2 with $x=1/8$ the mean latency is $\tfrac12(1-\tfrac1{64})\cdot 20=9.84$ ms, so the mean time is $18.0+9.84+2.5=30.3$ ms. Reading eight such blocks one at a time costs about $243$ ms, against $38.0$ ms for the whole track in one command. The overhead of a command, not the transmission, dominates a small block.

The latency of a partial track is where the trick of starting anywhere pays, and it can be computed exactly.

**Theorem C5.5.4.9.2 (the mean latency of a partial track, added by the handbook).** A command reads or writes the fraction $x$ of a track, $0<x\le1$. The disk is at a uniformly random angle when the command arrives. If the controller may start at once and place each word at its own place in the buffer, then the command never takes more than one rotation, and the mean latency is $\tfrac12(1-x^2)$ rotations, which is $0$ for $x=1$.

Node: 5.4.9-thm-latency · Lean: not yet stated

The proof measures the angle of the head from the start of the data and splits on whether the head is over the data or outside it, because the two cases wait for different things.

*Proof.* Let $\theta\in[0,1)$ be the angle of the head, with the data on $[0,x)$. If $\theta<x$ the head is on the data, the controller starts at once, and the command ends when the head returns to $\theta$ after one full rotation. The time is $1$ rotation, of which $x$ is transmission, so the latency is $1-x$. If $\theta\ge x$ the head waits $1-\theta$ rotations for the start of the data, then transmits for $x$. The time is $1-\theta+x\le 1-x+x=1$, and the latency is $1-\theta$. The two cases never exceed one rotation. The mean latency is $\int_0^x(1-x)\,d\theta+\int_x^1(1-\theta)\,d\theta=x(1-x)+\tfrac12(1-x)^2=\tfrac12(1-x)(1+x)=\tfrac12(1-x^2)$. $\square$

For $x=\tfrac12$ the mean latency is $\tfrac38$ rotation, and a numerical integration with 200000 points gives $0.37500$. With $R=20$ ms that is $7.5$ ms, against $10$ ms, half a rotation, if the controller must wait for the start of the data. The gain grows as $x$ shrinks and vanishes for $x$ near $0$: for $x=\tfrac14$ the mean is $\tfrac{15}{32}=0.46875$ rotation, or $9.375$ ms, and for $x=\tfrac34$ it is $\tfrac{7}{32}$ rotation, or $4.375$ ms. At $x=1$ it is $0$, because every starting angle is on the data and the command is one turn.

With the cost of one command known, the cost of a merge follows by counting commands, so the next result gives the time of a $P$-way merge as a function of $P$.

**Theorem C5.5.4.9.3 (the time of a $P$-way merge, added by the handbook).** A $P$-way merge reads $P$ files with $L$ characters in all and writes one file of $L$ characters. The memory of $M$ characters is divided in $P+1$ buffers of $B=M/(P+1)$ characters, and $B$ divides $L$. Each command takes $s$ for seek and latency together and $\tau B$ for transmission. The computing time is $\kappa$ for each character. No reading, writing or computing overlap. The time of the merge is $(\alpha P+\beta)L$ with $\alpha=2s/M$ and $\beta=2s/M+2\tau+\kappa$.

Node: 5.4.9-thm-merge-time · Lean: not yet stated

The proof counts commands first, because only their number depends on $P$; transmission and computing are the same for every $P$.

*Proof.* The merge reads $L$ characters in blocks of $B$ and writes $L$ characters in blocks of $B$, so it gives $2L/B$ commands. They cost $2Ls/B=2s(P+1)L/M$ for seek and latency. The transmission of $2L$ characters costs $2\tau L$, and the computing costs $\kappa L$. The sum is $\bigl(\tfrac{2s}{M}P+\tfrac{2s}{M}+2\tau+\kappa\bigr)L$. $\square$

Take $s=30$ ms, $\tau=0.0025$ ms per character (the disk above), $\kappa=0.002$ ms and $M=64000$. Then $\alpha=0.0009375$ and $\beta=0.0079375$ ms per character, so $\beta/\alpha=8.47$: the fixed cost of a character is about eight and a half times the cost that each extra input file adds. A 4-way merge of $10^6$ characters takes $(4\alpha+\beta)10^6=11687.5$ ms, and a 16-way merge of the same characters takes $(16\alpha+\beta)10^6=22937.5$ ms, almost twice as long.

A larger order is still worth its price when it saves passes. To merge 256 equal runs, four passes of 4-way merging cost $46750$ ms and two passes of 16-way merging cost $45875$ ms. The larger order wins here although each of its passes is slower, because it needs half as many passes. With a smaller memory $\alpha$ grows and the comparison reverses. The question of which order is best for a given number of runs is the subject of the next part.

### Algorithms and programs

The time formula assumes that a $P$-way merge of equal runs is carried out. The following queue discipline chooses which runs to merge so that no run is merged more often than it has to be.

**Algorithm C5.5.4.9.4 (merge on the complete $P$-ary tree).** Input: $S$ sorted runs of equal length, $P\ge2$. Output: one sorted run. The merge pattern is the complete $P$-ary tree with $S$ leaves, so it has the least external path length (Theorem C5.5.4.7.3).

Node: 5.4.9-alg-fifo-merge · Lean: not yet stated

Put the runs in a queue, and add enough empty runs at the front to make the number of runs congruent to $1$ modulo $P-1$. Then take the first $P$ runs, merge them, and put the result at the rear, until one run is left. Empty runs have length zero, so merging them reads nothing.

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

Take $S=9$ and $P=4$, with runs $r_1,\ldots,r_9$. Then $d=(1-9)\bmod 3=1$, and the queue is $e,r_1,\ldots,r_9$ with $e$ empty. Merge $e,r_1,r_2,r_3$ into $A$; the queue is $r_4,\ldots,r_9,A$. Merge $r_4,r_5,r_6,r_7$ into $B$; the queue is $r_8,r_9,A,B$. Merge these four into the result. The leaves $r_1,\ldots,r_7$ are at depth $2$ and $r_8,r_9$ at depth $1$, so $E=7\cdot2+2=16$, which equals $E_{\min}(4,9)=2\cdot 9-\lfloor(16-9)/3\rfloor=16$. The empty run took a place in the first merge so that every later merge is full, and the two runs that were left for last are the ones that sit highest in the tree.

The invariant for correctness is that before each merge the queue holds a number of runs congruent to $1$ modulo $P-1$, because each merge replaces $P$ runs by one. So the last merge has exactly $P$ runs, and since each merge writes a sorted run holding the records of its inputs, the last run is sorted and holds every record.

The cost is the external path length of the merge tree, counted over the real runs. The argument is that the queue performs Huffman's algorithm. Give each run a weight, $0$ for an empty run and $1$ for a real one, and the weight of a merged run is the sum of its inputs. Then the queue is in order of weight at every step. At the start it holds the empty runs and then the real ones. The first merge takes all $d<P-1$ empty runs and at least two real runs, so afterwards every run has weight at least $1$, and the new run has weight at least $2$, which is at least that of every run in the queue. A later merge takes the first $P$ runs of an ordered queue, and its $i$-th run is at least the $i$-th run taken by the previous merge, since those stood in front of it in the same ordered queue. So the new run weighs at least as much as the one the previous merge wrote, and it goes to the rear of an ordered queue without breaking the order. Hence the first $P$ runs of the queue are always the $P$ lightest, and the queue carries out Huffman's algorithm for $P$-ary trees (Section 2.3.4.5) on $S$ weights $1$ and $d$ weights $0$. That algorithm gives the least weighted path length, which is the least external path length of a $P$-ary tree with $S$ leaves. By Theorem C5.5.4.7.3 this is $E_{\min}(P,S)=qS-\lfloor(P^q-S)/(P-1)\rfloor$ with $q=\lceil\log_P S\rceil$. Each record is read and written once at each level above it, so the merge moves $E_{\min}(P,S)$ runs of records.

### Tables

#### Table 1: the mean latency of a partial track

The values of $\tfrac12(1-x^2)$ in rotations and in ms for $R=20$ ms, and the value of the integral by the midpoint rule with 200000 points. The two columns agree to the digits shown, as they must, since the midpoint rule is exact enough for a piecewise linear integrand.

| $x$ | $\tfrac12(1-x^2)$ | ms | integral |
|---|---|---|---|
| 1/4 | 0.46875 | 9.375 | 0.46875 |
| 1/2 | 0.37500 | 7.500 | 0.37500 |
| 3/4 | 0.21875 | 4.375 | 0.21875 |
| 1 | 0 | 0 | 0 |

### The exercises

The table of the 31 exercises of Section 5.4.9 stands in the last file of this chapter. Exercise 1 asks for the best average latency that a controller can reach on a partial track, and is the natural test of Theorem C5.5.4.9.2. Exercise 3 changes Theorem C5.5.4.9.3 by letting memory limit the order of a merge, and Exercise 4 chooses the output buffer for the fewest seeks, which prepares the square-root rule of the third part.

### Lean

The Lean code has nothing yet on disks, latency or seeks, so neither the integral behind Theorem C5.5.4.9.2 nor the linear time of Theorem C5.5.4.9.3 is stated there. The only library fact that the statements would use is the ceiling logarithm `Nat.clog` of Mathlib, which counts the levels of a merge tree.

### Notes and history

The linear form $(\alpha P+\beta)L$ for the time of a merge on a disk is the basis of the theory of merge patterns for disks in the next file. The model has explicit constants, so that each number in the examples can be recomputed.
