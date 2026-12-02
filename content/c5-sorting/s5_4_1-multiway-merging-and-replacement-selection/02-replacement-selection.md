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

The first phase of an external sort turns the file into runs. The simplest way fills the memory, sorts it and writes one run per load, so every run has $P$ records if the memory holds $P$. Replacement selection does better. It keeps $P$ records in memory, writes the least one that can still extend the current run, and reads a new record in its place. A record that is too small for the current run waits in memory for the next run. On random data the runs become about $2P$ records long.

This part defines the method with run tags, proves that it writes ascending runs and that every run except the last has at least $P$ records, and states it as a program on the tree of losers of Part 1. A hand run with $P=3$ and 14 keys shows the memory after every step. The lengths of the runs are the subject of Part 3.

### The ideas

**A tag for every record.** Each record in memory carries the number of the run it will join. The record that leaves is the one with the least pair (tag, key). So all records of run 1 leave before the first record of run 2.

**The new record.** The record that comes in takes the place of the one that left. If its key is at least the key that just left, it can still extend the current run, so it gets the same tag. If its key is smaller, it would break the order, so it gets the next tag and waits.

**Why runs grow.** An incoming key that is smaller than the last output waits, but a key that is larger joins the run at once. So the memory is a filter. It passes the large keys to the current run and keeps the small ones for the next run, and the current run keeps growing as long as some large key arrives.

**The tree.** The pair (tag, key) is the key of the tree of losers of Part 1. One update of the tree per record costs at most $\lceil\lg P\rceil$ comparisons.

### Definitions, results and proofs

**Definition C5.5.4.1.6 (replacement selection, TAOCP Section 5.4.1).** Let $K_1,K_2,\ldots,K_N$ be the input keys, $N\ge1$, and let $P\ge1$ be the number of slots in memory. Replacement selection of capacity $P$ starts with the first $\min(P,N)$ keys in memory, each with the tag 1. It then repeats the following step. Take the pair $(r,K)$ of least (tag, key) from memory, breaking ties by slot, and write $K$ to the output as a member of run $r$. If input remains, read the next key $x$ into the slot of the written pair, with the tag $r$ if $x\ge K$ and the tag $r+1$ if $x<K$. If no input remains, the slot becomes empty. The method stops when the memory is empty. The runs are the groups of output keys with equal tag.

Node: 5.4.1-def-repl · Lean: `TAOCP.S5_4_1.runs`, `TAOCP.S5_4_1.St.step` (partial)

*Explanation.* The tag $r+1$ marks a key that cannot join run $r$. The rule $x\ge K$, not $x>K$, lets equal keys stay in the run. The least pair always has the smallest tag in memory, so run $r$ is finished before run $r+1$ writes anything.

*Example 1.* Take $P=2$ and the keys $5,3,8,1,9$. The memory starts as $(1,5),(1,3)$. Step 1 writes 3 and reads 8, which is at least 3, so the memory is $(1,5),(1,8)$. Step 2 writes 5 and reads 1, which is smaller than 5, so the new pair is $(2,1)$ and the memory is $(1,8),(2,1)$. Step 3 writes 8 and reads 9, so the memory is $(1,9),(2,1)$. Step 4 writes 9 and the input is empty. Step 5 writes 1. The runs are $(3,5,8,9)$ and $(1)$.

*Example 2.* Take $P=1$ and the keys $4,4,2,7$. The memory starts as $(1,4)$. Step 1 writes 4 and reads 4. Since $4\ge4$ the pair is $(1,4)$. Step 2 writes 4 and reads 2, which is smaller, so the pair is $(2,2)$. Step 3 writes 2 and reads 7, so the pair is $(2,7)$, and step 4 writes 7. The runs are $(4,4)$ and $(2,7)$. With one slot, a run is a maximal ascending block of the input.

**Lemma C5.5.4.1.7 (the runs of replacement selection, TAOCP Section 5.4.1).** Let replacement selection of capacity $P$ run on $N\ge1$ keys. Then the following four facts hold. (a) Every input key is written exactly once. (b) The pairs written form a nondecreasing sequence in the order (tag, key). So the keys of each run are in ascending order, and the tags of the written pairs run through $1,2,\ldots,R$ without a gap, where $R$ is the number of runs. (c) Every run except the last has at least $P$ keys. (d) The number of runs satisfies $1\le R\le\lfloor(N-1)/P\rfloor+1$.

Node: 5.4.1-lem-runs · Lean: `TAOCP.S5_4_1.runs_sorted`, `TAOCP.S5_4_1.runs_perm`, `TAOCP.S5_4_1.runs_length_ge` (partial)

*Explanation.* Part (b) says that the output is a list of sorted runs, which is what the first phase needs. Part (c) says that no run except the last is shorter than a plain sort of one memory load, so the method is never worse than that one. Part (d) turns this into a bound on the number of runs.

*Example 1.* In Example 1 of Definition C5.5.4.1.6, the pairs written are $(1,3),(1,5),(1,8),(1,9),(2,1)$, in increasing order. The run 1 has 4 keys and $4\ge P=2$. The bound (d) gives $R\le\lfloor4/2\rfloor+1=3$, and $R=2$.

*Example 2.* In Example 2, the pairs written are $(1,4),(1,4),(2,2),(2,7)$. The run 1 has 2 keys and $2\ge P=1$. The bound (d) gives $R\le\lfloor3/1\rfloor+1=4$, and $R=2$.

*Proof.* Proof plan: first show an invariant on the pairs in memory, then read the four parts off it.

Let $m$ be the least tag in memory. Claim: every tag in memory is $m$ or $m+1$, and every pair in memory is at least the last pair written. At the start, all tags are 1. Suppose the claim holds, and the step writes the least pair $(m,K)$. The new pair is $(m,x)$ with $x\ge K$, or $(m+1,x)$ with $x<K$. In both cases it has the tag $m$ or $m+1$, and it is at least $(m,K)$ in the order (tag, key). The pairs that stay were at least $(m,K)$ because it was the least. After the step, the new least tag $m'$ is $m$ or $m+1$. If $m'=m+1$, all tags in memory are at least $m+1$ and at most $m+1$. If $m'=m$, the tags are $m$ or $m+1$. So the claim holds again.

(a) Each key is read once, put into a slot once, and written once, because the method stops only when memory is empty and no input remains.

(b) Each written pair is the least in memory, and every pair in memory is at least the last written pair. So the next written pair is at least the last one. The tag of the written pair is the least tag $m$ in memory, and $m$ increases by at most 1 from step to step, by the claim. So the tags written are $1,2,\ldots,R$ with no gap, and inside one tag the keys are in ascending order.

(c) Let run $r$ be a run that is not the last. Then some key gets the tag $r+1$. Look at the first step $s$ at which a pair with the tag $r+1$ is created. At step $s$ the written pair has the tag $r$, because a pair gets the tag $r+1$ only when the written key has the tag $r$ and the new key is smaller. Input was available at step $s$, so the memory holds $P$ pairs after the step, and by the claim their tags are $r$ or $r+1$. Let $a$ be the number of pairs with the tag $r+1$ in memory after step $s$, and $b=P-a$ the number with the tag $r$. No pair with the tag $r+1$ was written before step $s$, since the tags written before step $s$ are at most $r$ and the first tag $r+1$ pair is created at step $s$. So the $a$ pairs were all created at steps up to $s$, each at a step where a pair of the tag $r$ was written. Thus at least $a$ pairs of the tag $r$ were written up to step $s$. The $b$ pairs of the tag $r$ in memory are written later in run $r$. So run $r$ has at least $a+b=P$ keys.

(d) The runs $1,\ldots,R-1$ have at least $P$ keys each and the last run has at least 1, so $N\ge(R-1)P+1$, which gives $R\le(N-1)/P+1$. Since $R$ is an integer, $R\le\lfloor(N-1)/P\rfloor+1$. Also $R\ge1$ because $N\ge1$.

*Check.* The hand run below has $N=14$, $P=3$ and $R=3$, against the bound $\lfloor13/3\rfloor+1=5$. Its first two runs have 6 keys each, and $6\ge3$.

### Algorithms and programs

**Algorithm C5.5.4.1.8 (replacement selection on a tree of losers, TAOCP Section 5.4.1).** Input: a stream of keys $K_1,\ldots,K_N$ and the capacity $P\ge1$. Output: the runs of Definition C5.5.4.1.6, one after the other.

Node: Algorithm 5.4.1R · Lean: `TAOCP.S5_4_1.runs`, `TAOCP.S5_4_1.St.step` (partial)

*The idea.* Use the tree of losers of Part 1 on the $P$ pairs of memory, with the order (tag, key, slot). The champion is the pair to write. After a write, replace the champion's pair by the new one and update the tree along one path.

*The steps.*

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

*A worked run.* Take $P=3$ and the $N=14$ keys $41,17,63,28,55,9,72,36,20,48,81,5,59,30$. The memory starts as $(1,41),(1,17),(1,63)$. The columns give the pair written, the key read, the new pair, and the memory after the step in increasing order.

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

*Correctness.* Invariant: before each test of the loop, memory holds the pairs of the input keys read and not yet written, the tree of losers is valid for them, and every pair in memory is at least the last pair written. The start gives the first $\min(P,N)$ keys with the tag 1 and an empty output. A step writes the champion, which is the least pair, and replaces it by a pair that follows the rule of Definition C5.5.4.1.6. Lemma C5.5.4.1.3 restores the tree. By Lemma C5.5.4.1.7, the output is a list of ascending runs that holds every key once.

*Cost.* The tree build costs $P-1$ comparisons of pairs. Each of the $N$ written pairs causes one update, which costs at most $\lceil\lg P\rceil$ comparisons by Lemma C5.5.4.1.3. The test $x\ge k$ costs one comparison for each of the $N-P$ keys read after the start. So the total is at most $(P-1)+N\lceil\lg P\rceil+(N-P)$ comparisons. For the hand run, with $P=3$, $N=14$ and $\lceil\lg3\rceil=2$, the bound is $2+28+11=41$. The memory holds $P$ pairs and the $P-1$ losers.

### The exercises

The table lists the exercises 11 to 18 of Section 5.4.1. The ratings and markers come from the map. The Topic column gives the subject in one phrase. The Solution column names the place of the solution in X3.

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

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has the file `TAOCP/V3/S5_4_1.lean`, in the namespace `TAOCP.S5_4_1` (see Part 1 for the merge). It has no `sorry`. Replacement selection with memory for $P$ records is the function `TAOCP.S5_4_1.runs`, built from the step `TAOCP.S5_4_1.St.step` on a state with the records of the current run and those that wait for the next run. It picks the smallest key by a plain search and has no tree of losers or run numbers, so the Node lines say "partial". For $P \ge 1$ the file proves that every run is increasing (`TAOCP.S5_4_1.runs_sorted`), that the runs together are a permutation of the input (`TAOCP.S5_4_1.runs_perm`), and that every run but the last has at least $P$ records (`TAOCP.S5_4_1.runs_length_ge`). The empty input gives no run (`TAOCP.S5_4_1.runs_nil`). Exercises 5.4.1-7 (in Part 1) and 5.4.1-15 are stated and proved (`TAOCP.S5_4_1.Ex7.solved`, `TAOCP.S5_4_1.Ex15.solved`). The statement of Exercise 5.4.1-15 denies the claim, and `TAOCP.S5_4_1.Ex15.solved` proves the denial. Left out: the run numbers of Algorithm C5.5.4.1.8 and the other exercises.

### Notes and history

Replacement selection keeps the memory full and outputs the least record that fits the current run. Its mean run length on random data is about twice the memory, which Part 3 proves in the form of bounds on the number of runs. The method has a second use: if the input is almost sorted, the runs are very long, and in the best case one run holds the whole file. A file sorted in one pass needs no merge at all, which is the subject of exercise 5.4.1-16. The runs written for tapes in Sections 5.4.2 and 5.4.3 come from this method, with $P$ as large as the memory allows after the buffers are set aside.
