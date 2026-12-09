---
title: Replacement selection
follows: "5.4.1"
nodes: [5.4.1-def-repl, 5.4.1-lem-runs, Algorithm 5.4.1R, 5.4.1-ex-hand]
sources: [Knu98]
reads_with: []
requires: [P3, P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Replacement selection

### Overview

The first phase of an external sort turns the file into runs. The simplest way fills the memory, sorts it and writes one run per load, so every run has $P$ records if the memory holds $P$. Replacement selection does better. It keeps $P$ records in memory, writes the least one that can still extend the current run, and reads a new record in its place. A record that is too small for the current run waits in memory for the next one. On random data the runs come out about $2P$ records long.

Even in the worst case the method is no worse than sorting memory loads: every run except the last has at least $P$ records. Why the runs are about twice as long on random data is the subject of Part 3.

### The ideas

The bookkeeping is simplest if each record in memory carries the number of the run it will join, its tag. The record that leaves is then the one with the least pair (tag, key), so all records of run 1 leave before the first record of run 2, and no separate test for the end of a run is needed.

The record that comes in takes the place of the one that left. If its key is at least the key just written, it can still extend the current run and gets the same tag; if its key is smaller it would break the order, so it gets the next tag and waits. The memory thus acts as a filter: it passes large keys on to the current run and holds small ones back for the next, and the current run goes on growing as long as large keys keep arriving.

Since the pair (tag, key) is just a key with a richer order, the tree of losers of Part 1 does the selection unchanged, at a cost of at most $\lceil\lg P\rceil$ comparisons per record.

### Definitions, results and proofs

The ideas become a precise rule once the start and the end are fixed: the memory starts full with tag 1, and it drains when the input runs out.

**Definition C5.5.4.1.6 (replacement selection, TAOCP Section 5.4.1).** Let $K_1,K_2,\ldots,K_N$ be the input keys, $N\ge1$, and let $P\ge1$ be the number of slots in memory. Replacement selection of capacity $P$ starts with the first $\min(P,N)$ keys in memory, each with the tag 1. It then repeats the following step. Take the pair $(r,K)$ of least (tag, key) from memory, breaking ties by slot, and write $K$ to the output as a member of run $r$. If input remains, read the next key $x$ into the slot of the written pair, with the tag $r$ if $x\ge K$ and the tag $r+1$ if $x<K$. If no input remains, the slot becomes empty. The method stops when the memory is empty. The runs are the groups of output keys with equal tag.

Node: 5.4.1-def-repl · Lean: `TAOCP.S5_4_1.runs`, `TAOCP.S5_4_1.St.step`

The tag $r+1$ marks a key that cannot join run $r$. The rule $x\ge K$, rather than $x>K$, lets equal keys stay in the run. The least pair always has the smallest tag in memory, so run $r$ is finished before run $r+1$ writes anything.

Take $P=2$ and the keys $5,3,8,1,9$. The memory starts as $(1,5),(1,3)$. Step 1 writes 3 and reads 8, which is at least 3, so the memory is $(1,5),(1,8)$. Step 2 writes 5 and reads 1, which is smaller than 5, so the new pair is $(2,1)$ and the memory is $(1,8),(2,1)$. Step 3 writes 8 and reads 9, so the memory is $(1,9),(2,1)$. Step 4 writes 9 and the input is empty. Step 5 writes 1. The runs are $(3,5,8,9)$ and $(1)$.

With one slot, a run is a maximal ascending block of the input. Take $P=1$ and the keys $4,4,2,7$. The memory starts as $(1,4)$. Step 1 writes 4 and reads 4, and since $4\ge4$ the pair is $(1,4)$. Step 2 writes 4 and reads 2, which is smaller, so the pair is $(2,2)$. Step 3 writes 2 and reads 7, so the pair is $(2,7)$, and step 4 writes 7. The runs are $(4,4)$ and $(2,7)$.

The examples suggest three things that hold in general: the tags never skip a value, each run comes out sorted, and no run but the last is short.

**Lemma C5.5.4.1.7 (the runs of replacement selection, TAOCP Section 5.4.1).** Let replacement selection of capacity $P$ run on $N\ge1$ keys. Then the following four facts hold. (a) Every input key is written exactly once. (b) The pairs written form a nondecreasing sequence in the order (tag, key). So the keys of each run are in ascending order, and the tags of the written pairs run through $1,2,\ldots,R$ without a gap, where $R$ is the number of runs. (c) Every run except the last has at least $P$ keys. (d) The number of runs satisfies $1\le R\le\lfloor(N-1)/P\rfloor+1$.

Node: 5.4.1-lem-runs · Lean: `TAOCP.S5_4_1.runs_sorted`, `TAOCP.S5_4_1.runs_perm`, `TAOCP.S5_4_1.runs_length_ge`

Part (b) says that the output is a list of sorted runs, which is what the first phase needs. Part (c) says that no run except the last is shorter than a plain sort of one memory load, so the method is never worse than that one. Part (d) turns this into a bound on the number of runs.

In the first example above, the pairs written are $(1,3),(1,5),(1,8),(1,9),(2,1)$, in increasing order. Run 1 has 4 keys and $4\ge P=2$. The bound (d) gives $R\le\lfloor4/2\rfloor+1=3$, and in fact $R=2$. In the second example the pairs written are $(1,4),(1,4),(2,2),(2,7)$. Run 1 has 2 keys and $2\ge P=1$. The bound (d) gives $R\le\lfloor3/1\rfloor+1=4$, and $R=2$.

*Proof.* The proof first shows an invariant on the pairs in memory and then reads the four parts off it.

Let $m$ be the least tag in memory. Claim: every tag in memory is $m$ or $m+1$, and every pair in memory is at least the last pair written. At the start, all tags are 1. Suppose the claim holds, and the step writes the least pair $(m,K)$. The new pair is $(m,x)$ with $x\ge K$, or $(m+1,x)$ with $x<K$. In both cases it has the tag $m$ or $m+1$, and it is at least $(m,K)$ in the order (tag, key). The pairs that stay were at least $(m,K)$ because it was the least. After the step, the new least tag $m'$ is $m$ or $m+1$. If $m'=m+1$, all tags in memory are at least $m+1$ and at most $m+1$. If $m'=m$, the tags are $m$ or $m+1$. So the claim holds again.

(a) Each key is read once, put into a slot once, and written once, because the method stops only when memory is empty and no input remains.

(b) Each written pair is the least in memory, and every pair in memory is at least the last written pair. So the next written pair is at least the last one. The tag of the written pair is the least tag $m$ in memory, and $m$ increases by at most 1 from step to step, by the claim. So the tags written are $1,2,\ldots,R$ with no gap, and inside one tag the keys are in ascending order.

(c) The idea is to look at the moment when run $r+1$ is first seeded: at that moment the memory is full, and all but one of its records still belong to run $r$. Let run $r$ be a run that is not the last. Then some key gets the tag $r+1$; let $s$ be the first step at which a pair with the tag $r+1$ is created. A pair gets the tag $r+1$ only when the written pair has the tag $r$ and the new key is smaller, so step $s$ writes a key of run $r$. Input was available at step $s$, so the memory holds $P$ pairs after the step, and by the claim their tags are $r$ or $r+1$. Exactly one of them has the tag $r+1$, the pair just created, because $s$ is the first step that creates such a pair and the tags $r+1$ cannot come from the start, where all tags are 1 and $r+1\ge2$. So the other $P-1$ pairs have the tag $r$, and they are written later in run $r$. Together with the key written at step $s$, run $r$ has at least $P$ keys.

(d) The runs $1,\ldots,R-1$ have at least $P$ keys each and the last run has at least 1, so $N\ge(R-1)P+1$, which gives $R\le(N-1)/P+1$. Since $R$ is an integer, $R\le\lfloor(N-1)/P\rfloor+1$. Also $R\ge1$ because $N\ge1$.

As a check, the hand run below has $N=14$, $P=3$ and $R=3$, against the bound $\lfloor13/3\rfloor+1=5$. Its first two runs have 6 keys each, and $6\ge3$.

### Algorithms and programs

**Algorithm C5.5.4.1.8 (replacement selection on a tree of losers, TAOCP Section 5.4.1).** Input: a stream of keys $K_1,\ldots,K_N$ and the capacity $P\ge1$. Output: the runs of Definition C5.5.4.1.6, one after the other.

Node: Algorithm 5.4.1R · Lean: `TAOCP.S5_4_1.runs`, `TAOCP.S5_4_1.St.step`

The algorithm keeps the tree of losers of Part 1 on the $P$ pairs of memory, with the order (tag, key, slot). The champion is the pair to write. After a write, the champion's pair is replaced by the new one and the tree is updated along one path.

```text
procedure ReplacementSelection(stream K, P):
    for q <- 0 to P-1:
        x <- read the next key, or none
        pair[q] <- (1, x) if x exists, else INF
    build the tree of losers on pair[0..P-1], order (tag, key, slot), INF last
    run <- 1
    while the champion's pair is not INF:
        (r, k) <- pair[c]                          # c is the champion slot
        if r != run:  end the current run;  run <- r
        write k to the current run
        x <- read the next key, or none
        if x does not exist:   pair[c] <- INF
        else if x >= k:        pair[c] <- (r, x)
        else:                  pair[c] <- (r + 1, x)
        update the tree for slot c (path from leaf P + c to the root)
    end the current run
```

For $P=1$ the tree has no internal node: the leaf is the root, the champion is always slot 0, and the update loop does not run.

A worked run takes $P=3$ and the $N=14$ keys $41,17,63,28,55,9,72,36,20,48,81,5,59,30$. The memory starts as $(1,41),(1,17),(1,63)$. The columns give the pair written, the key read, the new pair, and the memory after the step in increasing order.

| Step | Written | Read | New pair | Memory after |
|---|---|---|---|---|
| 1 | $(1,17)$ | 28 | $(1,28)$ | $(1,28),(1,41),(1,63)$ |
| 2 | $(1,28)$ | 55 | $(1,55)$ | $(1,41),(1,55),(1,63)$ |
| 3 | $(1,41)$ | 9 | $(2,9)$ | $(1,55),(1,63),(2,9)$ |
| 4 | $(1,55)$ | 72 | $(1,72)$ | $(1,63),(1,72),(2,9)$ |
| 5 | $(1,63)$ | 36 | $(2,36)$ | $(1,72),(2,9),(2,36)$ |
| 6 | $(1,72)$ | 20 | $(2,20)$ | $(2,9),(2,20),(2,36)$ |
| 7 | $(2,9)$ | 48 | $(2,48)$ | $(2,20),(2,36),(2,48)$ |
| 8 | $(2,20)$ | 81 | $(2,81)$ | $(2,36),(2,48),(2,81)$ |
| 9 | $(2,36)$ | 5 | $(3,5)$ | $(2,48),(2,81),(3,5)$ |
| 10 | $(2,48)$ | 59 | $(2,59)$ | $(2,59),(2,81),(3,5)$ |
| 11 | $(2,59)$ | 30 | $(3,30)$ | $(2,81),(3,5),(3,30)$ |
| 12 | $(2,81)$ | none | none | $(3,5),(3,30)$ |
| 13 | $(3,5)$ | none | none | $(3,30)$ |
| 14 | $(3,30)$ | none | none | empty |

The runs are $(17,28,41,55,63,72)$, $(9,20,36,48,59,81)$ and $(5,30)$, so $R=3$ and the lengths are $6,6,2$. The tags in memory are always $m$ or $m+1$, as the claim in the proof of Lemma C5.5.4.1.7 says. The keys that got a larger tag are $9,36,20,5,30$, five of them. The first two runs have at least $P=3$ keys, and the last run has 2, which is allowed.

The algorithm is correct because of an invariant. Before each test of the loop, memory holds the pairs of the input keys read and not yet written, the tree of losers is valid for them, and every pair in memory is at least the last pair written. The start gives the first $\min(P,N)$ keys with the tag 1 and an empty output. A step writes the champion, which is the least pair, and replaces it by a pair that follows the rule of Definition C5.5.4.1.6. Lemma C5.5.4.1.3 restores the tree. By Lemma C5.5.4.1.7, the output is a list of ascending runs that holds every key once.

The tree build costs $P-1$ comparisons of pairs. Each of the $N$ written pairs causes one update, which costs at most $\lceil\lg P\rceil$ comparisons by Lemma C5.5.4.1.3. The test $x\ge k$ costs one comparison for each of the $N-P$ keys read after the start. So the total is at most $(P-1)+N\lceil\lg P\rceil+(N-P)$ comparisons. For the hand run, with $P=3$, $N=14$ and $\lceil\lg3\rceil=2$, the bound is $2+28+11=41$. The memory holds $P$ pairs and the $P-1$ losers.

### The exercises

Exercises 11 to 18 of Section 5.4.1 belong to this part. Exercises 13 and 17 are the quickest: one asks why the second run tends to be longer than the first, and the other asks for the output on input in decreasing order. Exercise 15, a true or false question about the length of the final run, is a good test of part (c) of Lemma C5.5.4.1.7 and of what it leaves open. Exercise 18 asks what a second pass over the output does, and Exercise 14 uses the snowplow picture of Part 3 for the last two runs. Exercise 16, on sorting a file in a single pass, and Exercise 12, a detailed operation count rated 46, need the most work and are best left for last.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.4.1-11 | 20 | M | true or false: the probability that a new key is below the last key written is about 50 percent on random input | not yet stated | X3, Exercise 5.4.1-11 |
| 5.4.1-12 | 46 | M | a detailed count of how often each part of the selection algorithm is executed | not yet stated | X3, Exercise 5.4.1-12 |
| 5.4.1-13 | 13 |  | why the second run of replacement selection is usually longer than the first | not yet stated | X3, Exercise 5.4.1-13 |
| 5.4.1-14 | 25 | ▶ HM | the mean length of the last two runs, by the snowplow picture | not yet stated | X3, Exercise 5.4.1-14 |
| 5.4.1-15 | 20 |  | true or false: the final run never has more than $P$ records | `TAOCP.S5_4_1.Ex15.solved` | X3, Exercise 5.4.1-15 |
| 5.4.1-16 | 26 | M | a condition for the file to be fully sorted in one pass, and its probability for a random permutation | not yet stated | X3, Exercise 5.4.1-16 |
| 5.4.1-17 | 20 |  | the output when the input keys are in decreasing order | not yet stated | X3, Exercise 5.4.1-17 |
| 5.4.1-18 | 22 | ▶ | what happens when the method is applied again to its own output file | not yet stated | X3, Exercise 5.4.1-18 |

### Lean

The Lean development has a function for replacement selection with memory for $P$ records. It works on a state that holds the records of the current run and those that wait for the next run, and it picks the smallest key by a plain search. There is no tree of losers and there are no run numbers in it, so it models the method of Definition C5.5.4.1.6 rather than the program of Algorithm C5.5.4.1.8. For $P\ge1$ it is proved that every run is increasing, that the runs together are a permutation of the input, and that every run but the last has at least $P$ records, which are parts (a) to (c) of Lemma C5.5.4.1.7. The empty input gives no run. Exercise 5.4.1-15, on whether the final run can have more than $P$ records, is stated and settled there, so a reader who has answered it can compare with a checked proof. The run numbers of the algorithm and the other exercises are not formalized.

### Notes and history

Replacement selection keeps the memory full and outputs the least record that fits the current run. Its mean run length on random data is about twice the memory, which Part 3 makes precise in the form of bounds on the number of runs. The method has a second use: if the input is almost sorted, the runs are very long, and in the best case one run holds the whole file. A file sorted in one pass needs no merge at all, which is the subject of exercise 5.4.1-16. The runs written for tapes in Sections 5.4.2 and 5.4.3 come from this method, with $P$ as large as the memory allows after the buffers are set aside.
