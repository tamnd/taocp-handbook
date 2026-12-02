---
title: Buffers, forecasting and striping over several disks
follows: "5.4.9"
nodes: [5.4.9-thm-sqrt-buffers, 5.4.9-lem-forecast, 5.4.9-alg-forecast-order, 5.4.9-thm-gilbreath, 5.4.9-alg-window-reading]
sources: [Knu98]
reads_with: []
requires: [P3, P4, C5.5.4.9]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Buffers, forecasting and striping over several disks

### Overview

The merge time of the last part counted commands under the assumption that every buffer has the same size and that blocks are fetched when needed. Three things can be improved. Memory can be divided unevenly among the buffers, the blocks can be fetched in an order known in advance, and several disks can work at the same time. The questions come in this order: how large each buffer should be, how to know which block is wanted next, and how to lay the blocks on the disks so that reads do not collide. The answers are a square-root rule for buffer sizes, a way to read the future from the last key of each block, and a layout in which two files striped in opposite directions never compete for a disk. For many runs no fixed layout is safe against all merge orders, and a model of randomized striping with a window of lookahead is tested by simulation.

### The ideas

A file of length $L$ read through a buffer of size $B$ needs about $L/B$ commands, so the number of commands is the sum of such terms and has to be minimised for a fixed total memory. A long file deserves a larger buffer, but how much larger is a question for the inequality of Cauchy and Schwarz.

The runs are sorted, so the last key of a block says when the merge will need the next block of the same run: when the output passes that key. Comparing the last keys of all blocks therefore orders all the future reads in advance.

With $D$ disks one wants $D$ reads at a time. Put block $i$ of the first file on disk $i \bmod D$ and block $j$ of the second on disk $D-1-j \bmod D$, so that the two files run through the disks in opposite directions. Then, however the merge interleaves the two files, any $D$ reads in a row at positions that are multiples of $D$ use $D$ different disks.

With many runs no fixed layout works for every merge order, because an adversary can choose an order that hits one disk repeatedly. A random start disk for each run makes such an order unlikely.

### Definitions, results and proofs

First the memory. If one buffer is too small the file pays in commands, and the following theorem says how to balance them.

**Theorem C5.5.4.9.12 (square-root buffers; Eqs. 5.4.9-(17) and (18)).** A merge reads $P$ files of lengths $L_1,\ldots,L_P$ and writes one file of length $L_{P+1}=L_1+\cdots+L_P$. The file $k$ has a buffer of $B_k>0$ characters, and $B_1+\cdots+B_{P+1}=M$. The number of commands is taken as $S=\sum_{k=1}^{P+1}L_k/B_k$. Then $S\ge(\sum_k\sqrt{L_k})^2/M$, with equality if and only if $B_k=M\sqrt{L_k}/\sum_j\sqrt{L_j}$.

Node: 5.4.9-thm-sqrt-buffers · Lean: not yet stated

The sum $S$ pairs the lengths with the reciprocals of the buffers, and the constraint is a sum of the buffers, so Cauchy and Schwarz applies to the vectors $\sqrt{L_k/B_k}$ and $\sqrt{B_k}$, whose product has the simple sum $\sum_k\sqrt{L_k}$.

*Proof.* Cauchy-Schwarz gives $\bigl(\sum_k\sqrt{L_k}\bigr)^2=\bigl(\sum_k\sqrt{L_k/B_k}\sqrt{B_k}\bigr)^2\le\bigl(\sum_kL_k/B_k\bigr)\bigl(\sum_kB_k\bigr)=SM$. Equality holds if and only if the two vectors are proportional, that is $\sqrt{L_k/B_k}=\lambda\sqrt{B_k}$ for all $k$, so $B_k=\sqrt{L_k}/\sqrt\lambda$, which is proportional to $\sqrt{L_k}$. The sum condition fixes the constant. $\square$

Take four input runs of lengths $1,4,9,16$ units and an output of $30$ units. With five equal buffers of $M/5$ the count is $5\cdot60/M=300/M$. With square-root buffers it is $(1+2+3+4+\sqrt{30})^2/M=239.5/M$, with buffer sizes $M\cdot(0.0646,0.1292,0.1938,0.2584,0.3539)$, so the output, which is the longest file, gets over a third of the memory. By the theorem no other split gives a count below $239.5/M$, a saving of about a fifth.

The saving depends on how unequal the lengths are. Two runs of $1$ unit each and an output of $2$ units give $3\cdot4/M=12/M$ with equal buffers and $(1+1+\sqrt2)^2/M=11.66/M$ with square-root buffers, a gain of under three percent, because the lengths are nearly equal.

The buffers are now sized; the next question is which block to fetch next, and the answer comes from the sortedness of the runs.

**Lemma C5.5.4.9.13 (the forecast, added by the handbook).** In a $P$-way merge of runs with distinct keys, let the buffer of run $k$ hold a block whose largest key is $\lambda_k$. The merge outputs records in increasing key order. Then the buffer of the run with the least $\lambda_k$ is the first to be empty, and the next block of that run is needed before the next block of any other run. The block $j\ge1$ of run $k$ is needed when the output passes the largest key $\lambda_{k,j-1}$ of block $j-1$ of the same run.

Node: 5.4.9-lem-forecast · Lean: not yet stated

*Proof.* A record of block $j-1$ of run $k$ can leave the merge only when it is the least key of all runs. The largest key of the block leaves last, since the run is sorted. After it has left, the buffer of that block has nothing more to give, and the merge needs block $j$ of run $k$ for its next record from that run. So the need arises exactly when the output passes $\lambda_{k,j-1}$. With distinct keys, the block with the smaller largest key is passed first. $\square$

Suppose three buffers hold blocks with largest keys $\lambda=(14,8,19)$. The second run is the first to need a block. When it reads its next block, with largest key $25$, the keys are $(14,25,19)$ and the first run is next. Only one key per block has to be consulted, so the keys can be kept in a small separate file.

The lemma tells the next need at each moment, and iterating it gives the whole order of reads at once.

### Algorithms and programs

**Algorithm C5.5.4.9.14 (the order of reads by forecasting).** Input: for each run $k$ of $P$ runs, the largest keys $\lambda_{k,0},\ldots,\lambda_{k,n_k-1}$ of its blocks (the last key of each block, kept in a separate small file), all distinct. Output: the chronological list of all blocks.

Node: 5.4.9-alg-forecast-order · Lean: not yet stated

The first block of each run is needed at the start, and block $(k,j)$ with $j\ge1$ is needed when the output passes $\lambda_{k,j-1}$ (Lemma C5.5.4.9.13). So sort the blocks $(k,j)$ with $j\ge1$ by the key $\lambda_{k,j-1}$ and put them after the first blocks.

```text
procedure ForecastOrder(lambda[k][j] for k in 1..P, j in 0..n_k-1):
    order <- [(k, 0) for k in 1..P]
    pairs <- [(lambda[k][j-1], k, j) for all k and for j in 1..n_k-1]
    sort pairs by the first component
    append (k, j) of each pair, in order, to order
    return order
```

Take $P=3$ runs of three blocks each, with largest keys $A:\ 14,31,50$; $B:\ 8,25,47$; $C:\ 19,22,60$. The first blocks are $A_0,B_0,C_0$. The pairs are $(14,A,1)$, $(31,A,2)$, $(8,B,1)$, $(25,B,2)$, $(19,C,1)$, $(22,C,2)$. Sorted by the key they read $8\to B_1$, $14\to A_1$, $19\to C_1$, $22\to C_2$, $25\to B_2$, $31\to A_2$, so the order is $A_0,B_0,C_0,B_1,A_1,C_1,C_2,B_2,A_2$. Note that the last keys $47,50,60$ of the final blocks are never used, since nothing follows those blocks.

The invariant is that the list is in the order of the times at which the merge needs the blocks. The first blocks are needed before any record leaves. The other blocks are needed when the output passes the key used for sorting, by Lemma C5.5.4.9.13, and the block $(k,j)$ comes after $(k,j-1)$ in the list because $\lambda_{k,j-1}>\lambda_{k,j-2}$ in a sorted run. The sort of $n$ pairs takes $O(n\log n)$ time on small records that hold only keys and two indexes, and the big records are not touched.

Now the layout. The order is known, and the question is on which disks to put the blocks so that consecutive reads can overlap.

**Theorem C5.5.4.9.15 (opposite stripes never meet; the Gilbreath principle).** Let $D$ disks be numbered $0,\ldots,D-1$. The blocks $a_0,a_1,\ldots$ of a file are stored with $a_i$ on disk $i\bmod D$. The blocks $b_0,b_1,\ldots$ of a second file are stored with $b_j$ on disk $(D-1-j)\bmod D$. Let the blocks of both files be listed in any order that keeps the order of each file. Then each group of $D$ consecutive blocks of the list, starting at positions $0,D,2D,\ldots$, uses each disk exactly once. A group of $D$ reads, one on each disk, can all be done at the same time.

Node: 5.4.9-thm-gilbreath · Lean: not yet stated

The proof counts how many blocks of each file came before the group. The first file's disks then form a run of consecutive residues counting up from $i$, the second file's disks form a run counting down from $i-1$, and the two runs together fill the residues once.

*Proof.* Before a group of the list at a position that is a multiple of $D$, let $i$ blocks of the first file and $j$ blocks of the second have been listed. Then $i+j$ is a multiple of $D$, so $j\equiv-i\pmod D$. The group contains $k$ blocks $a_i,\ldots,a_{i+k-1}$ and $D-k$ blocks $b_j,\ldots,b_{j+D-k-1}$ for some $0\le k\le D$. The disks of the $a$ blocks are $i,i+1,\ldots,i+k-1$ modulo $D$. The disk of $b_{j+s}$ is $D-1-j-s\equiv i-1-s$, for $s=0,\ldots,D-k-1$. These are $i-1,i-2,\ldots,i-(D-k)$, and modulo $D$ they equal $i+D-1,\ldots,i+k$. The two sets together are the $D$ consecutive residues $i,\ldots,i+D-1$, each once. $\square$

Take $D=4$ and the list $a_0,b_0,b_1,a_1,\ a_2,b_2,a_3,b_3$. The blocks lie on the disks $0,3,2,1,\ 2,1,3,0$, and each group of four uses each of the four disks once. The second group starts after $i=2$ blocks of $a$ and $j=2$ blocks of $b$, and has $k=2$. The extreme interleavings work as well: for $D=3$ the list $b_0,b_1,b_2,a_0,a_1,a_2$ lies on the disks $2,1,0,0,1,2$, and the groups are $\{2,1,0\}$ and $\{0,1,2\}$.

For two files this layout is perfect. With many runs there are too many interleavings, and the next algorithm measures what a random layout achieves.

**Algorithm C5.5.4.9.16 (reading in rounds with a window of lookahead; a handbook model).** Input: the chronological list of $n$ blocks, with the disk $d[p]$ of the block at position $p$, a number $D$ of disks, and a window $W\ge1$. Output: the number of read rounds. In one round each disk reads at most one block.

Node: 5.4.9-alg-window-reading · Lean: not yet stated

Let $w$ be the first position of the list that is not yet read, which is the block the merge is waiting for. In each round, each disk reads the first unread block of the window $w,\ldots,w+W-1$ that lies on it. A bigger window is a bigger memory for blocks that are read before they are needed. The model is a simplified form of randomized striping: it keeps the window and the one read per disk, and it leaves out the exact count of scratch buffers.

```text
procedure WindowRounds(d[0..n-1], W):
    read[0..n-1] <- false; w <- 0; rounds <- 0
    while w < n:
        rounds <- rounds + 1
        used <- empty set of disks
        for p <- w to min(n, w + W) - 1:
            if not read[p] and d[p] not in used:
                read[p] <- true; add d[p] to used
        while w < n and read[w]: w <- w + 1
    return rounds
```

Take $D=3$, $W=4$, and the disks of the list $0,0,0,1,2,1,0,2$. Round 1 has $w=0$ and the window $0..3$: position $0$ (disk $0$) is read, positions $1$ and $2$ are blocked by disk $0$, and position $3$ (disk $1$) is read. Round 2 has $w=1$ and the window $1..4$: position $1$ is read and so is position $4$ (disk $2$). Round 3 has $w=2$ and the window $2..5$: position $2$ and position $5$ (disk $1$) are read. Round 4 has $w=6$, and positions $6$ and $7$ are read. The list is read in $4$ rounds against the lower bound $\lceil8/3\rceil=3$, and the loss comes from the three consecutive blocks on disk $0$, which only a larger window could overlap with later reads.

The invariant is that at the start of each round all positions below $w$ are read. The scan starts at $w$ with an empty set of disks, so position $w$ is read, and $w$ grows by at least $1$. The loop therefore ends after at most $n$ rounds. Each round reads at most $D$ blocks, so at least $\lceil n/D\rceil$ rounds are needed. The loop takes $O(nW)$ steps.

For a given chronological order, layout and window, the model gives an exact count of rounds between $\lceil n/D\rceil$ and $n$. It is a tool for comparing layouts and windows on the same order, as in Tables 1 and 2. It proves no bound on the buffers or on the time of randomized striping, and it does not prove the guarantee of Barve, Grove and Vitter.

### Tables

#### Table 1: rounds against the lower bound for random chronological orders

The model of Algorithm C5.5.4.9.16 with $D=4$ disks and $P=8$ runs of $50$ blocks each, $n=400$ blocks, lower bound $n/D=100$ rounds. The chronological order starts with block $0$ of each run, and then each next block is of a run drawn uniformly among the runs that have blocks left. Block $j$ of run $k$ is on disk $(o_k+j)\bmod4$, where the offset $o_k$ is $0$ for all runs ("zero"), $k\bmod4$ ("cyclic"), or a random number in $0..3$ ("random"). The entries are the mean number of rounds divided by $100$, over $200$ random orders. Generator: `random.seed(11)` of Python, then for each of the $200$ trials, first the $8$ random offsets by `random.randrange(4)` for runs $0,\ldots,7$, then the order, each next run by `random.choice` from the list of the runs with blocks left, in increasing run number. All three columns use the same order in each trial.

| $W$ | zero | cyclic | random |
|---|---|---|---|
| 4 | 1.536 | 1.477 | 1.492 |
| 8 | 1.186 | 1.121 | 1.133 |
| 16 | 1.056 | 1.001 | 1.016 |
| 32 | 1.040 | 1.000 | 1.014 |
| 64 | 1.040 | 1.000 | 1.014 |

#### Table 2: rounds for the lockstep order

The chronological order is block $j$ of run $0,1,\ldots,7$, for $j=0,1,\ldots,49$ in turn. The entries are as in Table 1. The "random" entries are the mean over $300$ random choices of the offsets, drawn after `random.seed(11)` as $300$ lists of $8$ values of `random.randrange(4)`.

| $W$ | zero | cyclic | random |
|---|---|---|---|
| 8 | 2.010 | 1.000 | 1.142 |
| 16 | 1.360 | 1.000 | 1.017 |
| 32 | 1.040 | 1.000 | 1.016 |

With all offsets zero, the lockstep order puts $8$ blocks on one disk in each step, so a small window reads at about half the full rate. Random offsets make the same order nearly as good as the best fixed offsets. The cyclic offsets are best for this order and for the random orders, but an order built to defeat a given fixed layout can be bad for it, whereas against random offsets no fixed order is likely to be bad.

### The exercises

The table of the 31 exercises of Section 5.4.9 stands in the last file of this chapter. Exercise 4 prepares Theorem C5.5.4.9.12 by choosing the output buffer for the fewest seeks, and Exercise 21 counts the blocks of a striped file on each disk, a short warm-up for Theorem C5.5.4.9.15. Exercise 22 uses that theorem to decide where the keys of two merged files belong, and Exercise 23 turns to the input buffer space of two-way merging with striping. Exercises 24 to 26 refine the model of randomized striping, and Exercises 27 to 31, rated up to 48, lead to the cyclic occupancy problem and to the true average behaviour of randomized striping, which the simulation above only samples.

### Lean

The Lean code has nothing yet on buffers, forecasting or striping. Theorem C5.5.4.9.12 needs only the inequality of Cauchy and Schwarz in the form $(\sum f)^2/\sum g\le\sum f^2/g$ with $f=\sqrt{L_k}$ and $g=B_k$, which Mathlib has as `Finset.sq_sum_div_le_sum_sq_div`, so a statement of the theorem would be short. The other results are not stated.

### Notes and history

Different buffer sizes for the inputs of a merge to cut seek time were suggested by Ferguson (1971), and at about the same time by Waters (1971) and by Walker (1970). Forecasting for tape merging is treated in Section 5.4.6. Randomized striping, with the proof that it keeps the disks nearly busy with $O(P+D\log D)$ buffer blocks, is due to Barve, Grove and Vitter (1997). A technique by Whitlow and Sasson called SyncSort needs three buffers of one block and a memory pool of $P$ blocks with pointers. The details of these two methods are in the book.
