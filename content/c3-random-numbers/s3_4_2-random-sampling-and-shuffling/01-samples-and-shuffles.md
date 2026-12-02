---
title: Samples and shuffles
follows: "3.4.2"
nodes: [Algorithm 3.4.2S, Algorithm 3.4.2R, Algorithm 3.4.2P, 3.4.2-thm-uniform, 3.4.2-ex-run]
sources: [Knu97]
reads_with: []
requires: [P2, C3.3.4.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Samples and shuffles

### Overview

Section 3.4.2 of TAOCP treats two problems on finite sets. The first is the random sample: pick $n$ of $N$ records so that each of the $\binom Nn$ choices has the same probability. The second is the shuffle: bring $t$ objects into an order so that each of the $t!$ orders has the same probability. The section gives selection sampling for known $N$, reservoir sampling for unknown $N$, and an exchange shuffle, and it ends with a warning on the number of different results that a generator can give. The section uses the random integer in a range of Section 3.4.1 and the counting of Section 1.2.6.

### The ideas

**Decide one record at a time.** A sample is a subset, and the records come in order. At each record the algorithm decides to take it or to skip it, with a probability that depends on how many are still needed and how many records remain. If the probabilities are right, the subset is uniform.

**The rule changes along the way.** The probability to take record $t$ depends on how many records were taken before it, so it changes from record to record. The final sample is still uniform, and each record ends in it with the probability $n/N$. Exercise 3.4.2-3 asks how both statements can hold; its solution is in X2.

**Keep a sample of what has been seen.** When $N$ is unknown, keep a uniform sample of the first $t$ records. The record $t+1$ enters with probability $n/(t+1)$ and, if it enters, takes the place of a random member of the sample. Then the sample of the first $t+1$ records is uniform again.

**Build the order from the end.** A permutation of $t$ objects is built by choosing which object goes last (one of $t$), then which goes second to last (one of the remaining $t-1$), and so on. The exchange shuffle does this in place.

**The state of the generator limits the result.** The whole shuffle is a function of the numbers drawn. If the generator has $m$ possible states at the start, at most $m$ permutations can occur. A shuffle of $9$ objects driven by a $16$-bit state reaches at most $18\%$ of the $9!$ orders.

### Definitions, results and proofs

**Definition C3.3.4.2.1 (the uniform sample and the uniform shuffle).** A random sample of $n$ records from $N$ is uniform when each $n$-subset of the $N$ records has the probability $1/\binom Nn$. A random permutation of $t$ objects is uniform when each of the $t!$ orders has the probability $1/t!$.

Node: none · Lean: not yet stated

*Explanation.* The definition is on the final result, not on the way the algorithm works. A method may take record $t$ with different probabilities along the way and still give a uniform sample. The definition has the consequence that every record is in the sample with the probability $n/N$, since $\binom{N-1}{n-1}/\binom Nn=n/N$.

*Example.* For $N=5$ and $n=2$ the sample space has $10$ subsets, each with the probability $\frac1{10}$, and record $4$ lies in $4$ of them, so it is chosen with probability $\frac4{10}=\frac25=n/N$. For $t=3$ the $6$ orders each have probability $\frac16$.

**Theorem C3.3.4.2.2 (each sample and each shuffle is uniform, TAOCP Section 3.4.2).** (a) Selection sampling (Algorithm C3.3.4.2.4) gives a uniform sample of $n$ from $N$, and it never reads beyond record $N$. (b) Reservoir sampling (Algorithm C3.3.4.2.5) applied to a file of $T\ge n$ records gives a uniform sample of $n$ from $T$, whatever $T$ is. (c) The exchange shuffle (Algorithm C3.3.4.2.6) applied to $t$ objects gives a uniform permutation, provided the integers $k$ drawn are independent and uniform on their ranges.

Node: 3.4.2-thm-uniform · Lean: `TAOCP.S3_4_2.prob_eq_uniform`, `TAOCP.S3_4_2.stateS_inv`, `TAOCP.S3_4_2.Rout_uniform`, `TAOCP.S3_4_2.shufflePerm_bijective`

*Explanation.* The three parts are the correctness of the three algorithms, which follow in the next part. Part (a) is the content of two exercises of the section: Exercise 3.4.2-7 for the uniform law and Exercise 3.4.2-2 for the bound on the records read. Their solutions are in X2, and this chapter checks part (a) on a small case only. Parts (b) and (c) are inductions, on the records read and on the places that remain.

*Example.* For $N=5$, $n=2$, listing all paths of selection sampling gives the $10$ subsets, each with the exact probability $\frac1{10}$ (checked with fractions). For reservoir sampling with $n=2$ and $T=5$ there are $3\cdot4\cdot5=60$ equally likely choices of the three random integers, and each of the $10$ subsets comes from exactly $6$ of them (checked). For the shuffle of $4$ objects the $4\cdot3\cdot2=24$ choices of $(k_4,k_3,k_2)$ give $24$ different orders, each once (checked).

*Proof of (a).* The uniform law is Exercise 3.4.2-7 and the bound on the records read is Exercise 3.4.2-2; see their solutions in X2. The example above checks the law for $N=5$, $n=2$.

*Proof of (b).* Let $A_t$ be the sample after the first $t$ records, $t\ge n$. Claim: $A_t$ is uniform among the $n$-subsets of $\{1,\ldots,t\}$. For $t=n$ there is one subset and probability $1$. Assume the claim for $t$ and let $B$ be an $n$-subset of $\{1,\ldots,t+1\}$. If $t+1\notin B$, then $A_{t+1}=B$ means $A_t=B$ and record $t+1$ was skipped: the probability is $\frac1{\binom tn}\big(1-\frac n{t+1}\big)$. If $t+1\in B$, then $A_{t+1}=B$ means that $A_t=B\setminus\{t+1\}\cup\{y\}$ for some $y\le t$, $y\notin B$ ($t+1-n$ values of $y$, each subset of probability $1/\binom tn$), that the record $t+1$ entered (probability $\frac n{t+1}$) and replaced $y$ (probability $\frac1n$). The total is $(t+1-n)\frac1{\binom tn}\cdot\frac n{t+1}\cdot\frac1n=\frac{t+1-n}{t+1}\cdot\frac1{\binom tn}$. In both cases the probability is $\frac{t+1-n}{t+1}\cdot\frac1{\binom tn}=\frac1{\binom{t+1}n}$, by $\binom{t+1}n=\frac{t+1}{t+1-n}\binom tn$.

*Proof of (c).* Claim: whatever the starting order, the algorithm with $j$ objects in the first $j$ places produces each of the $j!$ orders of them with probability $1/j!$ (the other places are not touched). For $j=1$ there is nothing to do. For $j>1$ the first step exchanges the object at place $k$ with the one at place $j$, and $k$ is uniform on $1,\ldots,j$. So the object at place $j$ is each of the $j$ objects with probability $\frac1j$. After the step the places $1,\ldots,j-1$ hold the other $j-1$ objects in an order that depends on $k$ only, and by induction their final order is uniform and independent of $k$. A final permutation is determined by the last object and by the order of the others, with the probability $\frac1j\cdot\frac1{(j-1)!}=\frac1{j!}$. $\blacksquare$

**Theorem C3.3.4.2.3 (a generator with $m$ states reaches at most $m$ shuffles, TAOCP Section 3.4.2, remark after Algorithm P).** If the uniform numbers of Algorithm C3.3.4.2.6 come from a recurrence $U_{n+1}=f(U_n)$ whose first value $U_1$ takes at most $m$ different values, the shuffle gives at most $m$ different permutations, since the permutation is a function of the first value.

Node: none · Lean: not yet stated

*Explanation.* The book states this for a linear congruential generator of modulus $m$ and for any recurrence of one value. The same limit holds for any generator whose seed has $b$ bits: it gives at most $2^b$ shuffles, so $\lceil\log_2t!\rceil$ bits are needed for all of them.

*Example.* For a $16$-bit state, $m=2^{16}=65\,536$, $8!=40\,320<m$ but $9!=362\,880>m$, so at most $65\,536/362\,880=18.06\%$ of the orders of $9$ objects can occur. For a $48$-bit state, $16!<2^{48}<17!$ with $17!/2^{48}=1.2637$ (checked), so some orders of $17$ objects never occur. With a $64$-bit state, $20!=2\,432\,902\,008\,176\,640\,000<2^{64}$ and $21!=51\,090\,942\,171\,709\,440\,000>2^{64}=18\,446\,744\,073\,709\,551\,616$. A deck of $52$ cards needs $\log_2 52!=225.58$, so $226$ bits of seed.

*Proof.* The first $U$ determines all later $U$ by the recurrence. All $k$ are functions of the $U$, so the final order is a function of $U_1$. A function on a set of at most $m$ elements has at most $m$ values. $\blacksquare$

### Algorithms and programs

**Algorithm C3.3.4.2.4 (selection sampling, TAOCP Algorithm 3.4.2S).** Input: a file of $N$ records in order and $0\le n\le N$. Output: the $n$ records of a uniform sample, in the order of the file.

Node: Algorithm 3.4.2S · Lean: `TAOCP.S3_4_2.runS`, `TAOCP.S3_4_2.stateS`

*The idea.* At record $t$, when $m$ records are already taken, $n-m$ are still wanted among the $N-t+1$ records that remain, so take the record with the probability $(n-m)/(N-t+1)$.

*The steps.*

```text
m <- 0
for t from 1 to N while m < n:
    U <- uniform on [0, 1)
    if (N - t + 1) * U < n - m:
        output record t ; m <- m + 1
```

*A worked run.* Take $N=7$, $n=3$ and the numbers $U=0.62,0.31,0.05,0.88,0.40,0.22$ for the records $1$ to $6$.

| $t$ | $m$ | $(N-t+1)U$ | $n-m$ | probability to take | decision |
|---|---|---|---|---|---|
| 1 | 0 | 4.34 | 3 | 3/7 | skip |
| 2 | 0 | 1.86 | 3 | 1/2 | take |
| 3 | 1 | 0.25 | 2 | 2/5 | take |
| 4 | 2 | 3.52 | 1 | 1/4 | skip |
| 5 | 2 | 1.20 | 1 | 1/3 | skip |
| 6 | 2 | 0.44 | 1 | 1/2 | take |

The sample is records $2,3,6$, and the algorithm stops with $m=3$, so record $7$ is never read. Each of the $\binom73=35$ subsets has the probability $\frac1{35}$.

*Correctness.* By part (a) of Theorem C3.3.4.2.2. The test $(N-t+1)U<n-m$ holds with the probability $(n-m)/(N-t+1)$ since $U$ is uniform on $[0,1)$.

*Cost.* One uniform number and one multiplication per record read. The records read are $t$ at the end, and $t=N$ happens only when the last record is needed, which has the probability $n/N$ (Exercises 3.4.2-5 and 3.4.2-6 give the mean and the standard deviation of $t$).

**Algorithm C3.3.4.2.5 (reservoir sampling, TAOCP Algorithm 3.4.2R).** Input: a file of unknown length $T\ge n$ and $n>0$. Output: the records of a uniform sample of $n$ records, in the order of the file.

Node: Algorithm 3.4.2R · Lean: `TAOCP.S3_4_2.Rout`, `TAOCP.S3_4_2.runR`

*The idea.* The records that may end in the sample are kept in a reservoir (an auxiliary file) and a table $I[1..n]$ holds the positions of the current sample in the reservoir. A record that is skipped is never stored. At the end, one pass over the reservoir copies the records of the table. When the records are short the reservoir is not needed (Exercise 3.4.2-10).

*The steps.*

```text
copy the first n records into the reservoir ; I[j] <- j for 1 <= j <= n
m <- n ; t <- n
while the file has a record:
    t <- t + 1 ; M <- random integer in 1..t
    if M <= n:
        copy the record into the reservoir ; m <- m + 1 ; I[M] <- m
    else: skip the record
sort I ; copy the records of the reservoir whose positions are in I
```

*A worked run.* Take $n=2$, a file of $9$ records, and the random integers $3,1,2,6,2,5,1$ for the records $3,\ldots,9$.

| record $t$ | $M$ | action | table $I$ (reservoir places) | reservoir size $m$ |
|---|---|---|---|---|
| 1, 2 | | stored | (1, 2) | 2 |
| 3 | 3 | skip ($M>2$) | (1, 2) | 2 |
| 4 | 1 | stored in place 3, replaces entry 1 | (3, 2) | 3 |
| 5 | 2 | stored in place 4, replaces entry 2 | (3, 4) | 4 |
| 6 | 6 | skip | (3, 4) | 4 |
| 7 | 2 | stored in place 5, replaces entry 2 | (3, 5) | 5 |
| 8 | 5 | skip | (3, 5) | 5 |
| 9 | 1 | stored in place 6, replaces entry 1 | (6, 5) | 6 |

The reservoir holds the records $1,2,4,5,7,9$ in places $1$ to $6$. The final table points to places $5$ and $6$, so the sample is the records $7$ and $9$ (checked by replaying the run).

*Correctness.* Part (b) of Theorem C3.3.4.2.2: the table always points to a uniform $n$-subset of the records read. The records of the reservoir that no entry of $I$ points to are exactly the records that were replaced. The final pass keeps the $n$ pointed records, and the sort puts them in the order of the file.

*Cost.* One uniform number per record after the first $n$. The mean size of the reservoir is $n(1+H_T-H_n)$, about $n(1+\ln(T/n))$. Exercise 3.4.2-11 derives it, with the generating function and the standard deviation of this size.

**Algorithm C3.3.4.2.6 (the exchange shuffle, TAOCP Algorithm 3.4.2P).** Input: an array $X[1..t]$. Output: the same objects in a uniform random order.

Node: Algorithm 3.4.2P · Lean: `TAOCP.S3_4_2.shufflePerm`, `TAOCP.S3_4_2.shuffle`

*The idea.* For $j=t,t-1,\ldots,2$ choose a random place $k$ between $1$ and $j$ and exchange $X[k]$ with $X[j]$. After the step the place $j$ is final.

*The steps.*

```text
for j from t down to 2:
    k <- floor(j * U) + 1          ( U uniform on [0, 1) )
    exchange X[k] and X[j]
```

*A worked run.* Take $t=5$, $X=\mathrm{abcde}$ and the numbers $0.63,0.12,0.91,0.40$.

| $j$ | $U$ | $k$ | array after the exchange |
|---|---|---|---|
| 5 | 0.63 | 4 | abced |
| 4 | 0.12 | 1 | ebcad |
| 3 | 0.91 | 3 | ebcad |
| 2 | 0.40 | 1 | becad |

The result is $\mathrm{becad}$. At $j=3$ the place $k=3=j$ and the exchange does nothing. The index $k$ comes from the leading digits of $U$; Exercise 3.4.1-3 asks whether a remainder modulo $j$ would do as well.

*Correctness.* Part (c) of Theorem C3.3.4.2.2. Invariant: before the step for $j$, the places $j+1,\ldots,t$ hold their final objects, and the places $1,\ldots,j$ hold the other objects. The exchange puts a uniformly chosen one of the remaining objects in place $j$.

*Cost.* $t-1$ uniform numbers, $t-1$ multiplications and at most $t-1$ exchanges, in place with no extra memory.

**Example C3.3.4.2.7 (the three algorithms on small cases, TAOCP Section 3.4.2).** The listing of every random path for the cases of the examples of Theorem C3.3.4.2.2 is a check of the three algorithms: $N=5$, $n=2$ for Algorithm C3.3.4.2.4 (all $10$ subsets with the probability $\frac1{10}$, summed to $1$), $n=2$, $T=5$ for Algorithm C3.3.4.2.5 ($60$ paths, $6$ for each subset) and $t=4$ for Algorithm C3.3.4.2.6 ($24$ paths, $24$ orders).

Node: 3.4.2-ex-run · Lean: not yet stated

*Explanation.* A check by listing paths is exact and does not need a simulation. It proves nothing for larger cases, but it catches a wrong probability at one record: for the selection sampling, replacing $(n-m)/(N-t+1)$ by the constant $n/N$ gives a different law, and the listing shows it at once.

*Example.* Take at each of the $5$ records an independent choice with probability $n/N=\frac25$. The subset $\{1,2\}$ has the probability $\big(\frac25\big)^2\big(\frac35\big)^3=0.03456$, not $0.1$, and the number taken is $2$ only with the probability $\binom52\cdot0.03456=0.3456$ (checked). So the constant rule is wrong both in the law and in the size of the sample.

### The exercises

The table lists the 19 exercises of Section 3.4.2.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 3.4.2-1 | 12 | M | K1 | not yet stated | X2, Exercise 3.4.2-1 |
| 3.4.2-2 | 20 |  | K1 | not yet stated | X2, Exercise 3.4.2-2 |
| 3.4.2-3 | 22 | ▶ | K1 | not yet stated | X2, Exercise 3.4.2-3 |
| 3.4.2-4 | 23 | M | K1 | not yet stated | X2, Exercise 3.4.2-4 |
| 3.4.2-5 | 24 | M | K3 | not yet stated | X2, Exercise 3.4.2-5 |
| 3.4.2-6 | 24 | M | K3 | not yet stated | X2, Exercise 3.4.2-6 |
| 3.4.2-7 | 25 | M | K1 | not yet stated | X2, Exercise 3.4.2-7 |
| 3.4.2-8 | 39 | ▶ M | K5 | not yet stated | X2, Exercise 3.4.2-8 |
| 3.4.2-9 | 12 |  | K3 | not yet stated | X2, Exercise 3.4.2-9 |
| 3.4.2-10 | 15 |  | K5 | not yet stated | X2, Exercise 3.4.2-10 |
| 3.4.2-11 | 25 | ▶ M | K7 | not yet stated | X2, Exercise 3.4.2-11 |
| 3.4.2-12 | 26 | M | K5 | not yet stated | X2, Exercise 3.4.2-12 |
| 3.4.2-13 | 23 | M | K1 | not yet stated | X2, Exercise 3.4.2-13 |
| 3.4.2-14 | 22 |  | K3 | not yet stated | X2, Exercise 3.4.2-14 |
| 3.4.2-15 | 30 | ▶ | K5 | not yet stated | X2, Exercise 3.4.2-15 |
| 3.4.2-16 | 25 | ▶ M | K5 | not yet stated | X2, Exercise 3.4.2-16 |
| 3.4.2-17 | 22 | M | K1 | not yet stated | X2, Exercise 3.4.2-17 |
| 3.4.2-18 | 32 | ▶ M | K7 | not yet stated | X2, Exercise 3.4.2-18 |
| 3.4.2-19 | 28 | ▶ M | K1 | not yet stated | X2, Exercise 3.4.2-19 |

The solutions of all the exercises are in X2, and the links are in the table.

### Lean

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has the file `TAOCP/V2/S3_4_2.lean`, in the namespace `TAOCP.S3_4_2`. All its theorems are proved, with no `sorry`. Algorithm P is modelled by `shufflePerm`, the permutation of places produced by a choice sequence, and `shuffle` applies it to an array. The theorem `shufflePerm_bijective` says that each of the $t!$ permutations comes from exactly one choice sequence (see also `card_choice` and `existsUnique_choice`). Algorithm S is `runS` on a list of uniform numbers and `stateS` in the stopping form. The theorem `count_runS` says that it selects exactly $n$ records, `stateS_inv` and `stateS_snd_eq` say that it never reads past record $N$, and `prob_eq_uniform` says that each $n$-subset has probability $1/\binom Nn$. A probability is a count here: `wt` is the weight of a decision sequence, and `expect` and `prob` sum the weights. The mean number of records read is `expect_inspected`, equal to $(N+1)n/(n+1)$. Algorithm R is modelled by the multiset `Rout` of all choice sequences, and `Rout_count` and `Rout_uniform` say that each $n$-subset of the first $n+r$ records is the final sample with probability $1/\binom{n+r}n$. The file also proves the same for Floyd's method (`Fout_count`, `Fout_uniform`). The uniform random numbers are not given as a measure. The limit on the shuffles that a generator can reach, the generating function and the deviation estimates are left out. The folders `TAOCP/Problems/S3_4_2` and `TAOCP/Solutions/S3_4_2` state and prove exercises 2, 5, 7, 9 and 17 of this section: `Ex2` is the bound on the records read, `Ex5` the mean number of records read, `Ex7` the uniform law of Algorithm S, `Ex9` the trace of Algorithm R on the 20 records, and `Ex17` the correctness of Floyd's method.

### Notes and history

The book credits selection sampling to Fan, Muller and Rezucha and independently to Jones, reservoir sampling to Waterman, and the exchange shuffle to Fisher and Yates (in words) and to Durstenfeld (as a program). The limit on the number of shuffles that a generator can reach is the remark of the section, attributed there to Saliĭ. The handbook proves the statements of the section that it makes, except part (a) of Theorem C3.3.4.2.2, which is Exercises 3.4.2-2 and 3.4.2-7 and is only checked here on a small case. The runs and the listings of paths use the handbook's own numbers.
