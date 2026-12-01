---
title: External hashing and the comparison of methods
follows: "6.4"
nodes: ["6.4-def-bucket", "Theorem 6.4E", "6.4-def-compare"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## External hashing and the comparison of methods

### Overview

When the table lives on a disk, the unit of cost is a page access, and a page holds several records. External hashing makes each hash cell a bucket of $b$ records and uses linear probing on the buckets. This file defines the method, proves the identity that turns the total displacement of the records into a sum of carries, computes the stationary costs for $b=1,2,5,10$ and shows how fast the cost falls when $b$ grows. It ends with the comparison of the methods of the chapter on one table of $1000$ cells, and with the table of all the exercises of Section 6.4.

### The ideas

**A bucket is a cell with room for $b$ records.** A record whose home bucket is full goes on to the next bucket, cyclically, exactly as linear probing does with $b=1$. A search reads one bucket per access.

**Carries count the extra accesses.** The number of records that cross the boundary between bucket $j$ and bucket $j+1$ is a number $c_j$ that does not depend on the insertion order. A record that ends at distance $d$ from its home crosses $d$ boundaries, so the sum of the $c_j$ is the total of the extra accesses.

**Poisson loads and a random walk.** With many buckets, the number of records with a given home bucket is nearly Poisson with mean $\alpha b$, and the carries form a random walk that is held at zero from below. Its stationary law gives the costs.

### Definitions, results and proofs

**Definition C6.6.4.48 (external hashing with buckets).** A table has $M$ buckets $0,\ldots,M-1$ of capacity $b$ each. A record with the hash value $h$ goes into the bucket $h$ if it has fewer than $b$ records, and otherwise into the first bucket after $h$ (cyclically) that has fewer than $b$ records. A search for a key starts at the bucket $h$ and reads the buckets in this order until it finds the key (successful) or reads a bucket that is not full (unsuccessful). The cost is the number of buckets read. The load factor is $\alpha=N/(bM)$.

Node: 6.4-def-bucket · Lean: not yet stated

*Explanation.* An unsuccessful search can stop at a bucket that is not full, because a record with this home would have been put there. This is the same argument as for linear probing, with a bucket in place of a cell.

*Example.* $M=4$, $b=2$, and five records with the home buckets $0,0,0,1,1$ inserted in this order. The first two go to the bucket $0$, which is now full. The third goes on to the bucket $1$. The fourth goes to the bucket $1$, which is now full. The fifth finds the bucket $1$ full and goes to the bucket $2$. The costs of the successful searches are $1,1,2,1,2$, with the mean $7/5$. The unsuccessful searches from the home buckets $0,1,2,3$ read $3,2,1,1$ buckets, with the mean $7/4$.

*Example.* With $b=1$ the definition is the table of linear probing of a previous file, and a bucket read is a probe.

**Theorem C6.6.4.49 (carries).** Let $n_j$ be the number of records with the home bucket $j$, for the $M$ buckets in a cycle, and let $c_j$ be the number of records that go from the bucket $j$ to the bucket $j+1$ (that is, whose path contains both). If some bucket is not full, then $c_j=\max(0,\ c_{j-1}+n_j-b)$ for every $j$. The set of the numbers $c_j$ does not depend on the order of insertion, and the total of the costs of the successful searches is $N+\sum_jc_j$. The bucket $j$ is full iff $c_{j-1}+n_j\ge b$.

Node: Theorem 6.4E · Lean: not yet stated

*Explanation.* The bucket $j$ receives the $c_{j-1}$ records that arrive from the left and the $n_j$ records with the home $j$. If there are more than $b$, the others leave. This is the equation of a queue with one server and the service $b$ per step.

*Example.* In the example above the numbers $n_j$ are $3,2,0,0$, and the carries are $c_0=\max(0,0+3-2)=1$, $c_1=\max(0,1+2-2)=1$, $c_2=\max(0,1+0-2)=0$, $c_3=0$. The costs add up to $5+2=7$, as the costs $1,1,2,1,2$ do.

*Example.* With $b=1$ and $n=(2,0,1,0)$: $c_0=1$, $c_1=\max(0,1+0-1)=0$, $c_2=\max(0,0+1-1)=0$ and $c_3=0$. The total cost is $3+1=4$, with the costs $1,2,1$.

*Proof.* A record that leaves the bucket $j$ goes to the bucket $j+1$ and joins the records there. The bucket $j$ holds at the end $\min(b,\ c_{j-1}+n_j)$ records, whatever the order, because a record is put in a bucket whenever it has room, and a record only leaves for the next bucket when the bucket is full at that moment. A bucket that is full never gets room again. So the number of records that pass over the bucket $j$ is the number that come in minus the $b$ that stay, if the number that come in exceeds $b$, and this is $c_j=\max(0,c_{j-1}+n_j-b)$. This is a system of equations on the cycle. It has the carries as a solution; the solution is unique when some bucket is not full, since then there is a bucket $j_0$ with $c_{j_0}=0$ and the equations determine all the other carries going forward from $j_0$ (the value $c_{j_0}=0$ holds because a bucket that is not full lets no record pass). The cost of a record is $1$ plus the number of boundaries between its home and its bucket. Each boundary is crossed by $c_j$ records at the bucket boundary $j$. So the sum of the costs is $N+\sum c_j$. $\square$

**Stationary costs.** Let $M\to\infty$ with $\alpha<1$ fixed. The numbers $n_j$ become independent Poisson numbers with the mean $\lambda=\alpha b$, and the carries $c_j$ form the Markov chain $c\mapsto\max(0,c+B-b)$ with $B$ Poisson of mean $\lambda$. This chain has a stationary law $\pi$ when $\alpha<1$, because the mean step is $\lambda-b<0$ when the chain is away from $0$. Then the mean cost of a successful search is $C=1+E_\pi[c]/\lambda$ (the mean of $N+\sum c_j$ over $N$), and the mean cost of an unsuccessful search is $C'=1+\sum_{m\ge1}\Pr[\text{the buckets }j,\ldots,j+m-1\text{ are all full}]$ for a uniform start $j$. The probability of the event is computed by the same chain, by following only the mass that has been full at each step. This is a limit statement used as the definition of the stationary costs; the finite tables are as close as the Poisson approximation. With $b=1$ the values are $C=\frac12\big(1+\frac1{1-\alpha}\big)$ and $C'=\frac12\big(1+\frac1{(1-\alpha)^2}\big)$, which are the formulas of linear probing.

Node: Theorem 6.4E · Lean: not yet stated

*Explanation.* The number of buckets read falls fast with $b$ because a full bucket becomes rare: the number of records with the home $j$ is $\lambda=\alpha b$ on the mean with a spread of about $\sqrt{\alpha b}$, so for large $b$ the relative spread is small and a bucket overflows only if it is near the top.

*Example.* The stationary costs, computed by the iteration of the chain (the left number is $C$ and the right is $C'$).

| $b$ | $\alpha=0.5$ | $\alpha=0.8$ | $\alpha=0.9$ |
|---|---|---|---|
| 1 | 1.5000 / 2.5000 | 3.0000 / 13.0000 | 5.5000 / 50.5000 |
| 2 | 1.1767 / 1.6305 | 1.9033 / 6.8500 | 3.1469 / 25.5922 |
| 5 | 1.0307 / 1.1562 | 1.2891 / 3.1871 | 1.7767 / 10.6687 |
| 10 | 1.0047 / 1.0358 | 1.1098 / 1.9870 | 1.3446 / 5.7087 |

*Example.* The fraction of the records that do not stay in their home bucket is $E[(B-b)^+]/\lambda$ for the Poisson number $B$, with the values below.

| $b$ | $\alpha=0.5$ | $\alpha=0.8$ | $\alpha=0.9$ |
|---|---|---|---|
| 1 | 0.2131 | 0.3117 | 0.3406 |
| 2 | 0.1036 | 0.2043 | 0.2379 |
| 5 | 0.0248 | 0.1026 | 0.1378 |
| 10 | 0.0044 | 0.0532 | 0.0859 |

This fraction is the share of the records that need a second access or more, so $C-1$ is at least this share, and the numbers $C-1$ of the first table are larger than it, because a record can be moved more than one bucket.

### Algorithms and programs

**Algorithm C6.6.4.50 (search and insert with buckets).** Input: the table of $M$ buckets, each with a count and $b$ slots, the key $K$ and the function $h$. Output: the bucket of $K$, inserted if it was absent and some bucket has room.

Node: 6.4-def-bucket · Lean: not yet stated

*The idea.* Read the buckets from the home bucket forward. Stop at the key, or at the first bucket that is not full.

*The steps.*

```text
function bucket_search_insert(K):
    j <- h(K)
    loop:
        read bucket j
        if K is in bucket j: return j
        if count(j) < b:
            put K in bucket j; count(j) <- count(j) + 1
            return j
        j <- (j + 1) mod M
        if j = h(K): error "table full"
```

*Invariant.* Every key sits in a bucket reached from its home bucket through full buckets only (the property of a valid table, with buckets in place of cells). The loop stops at the first bucket that is not full, because a key with this home would have been put there.

*A worked run.* $M=4$, $b=2$, five records with the home buckets $0,0,0,1,1$, called $A,B,C,D,E$. Read $0$: $A$ goes in. Read $0$: $B$ goes in, so bucket $0$ is full. $C$ reads the bucket $0$ (full), then the bucket $1$ (room): placed, $2$ reads. $D$ reads the bucket $1$ (one record, room): placed, $1$ read, and the bucket $1$ is full. $E$ reads the buckets $1$ (full) and $2$: placed, $2$ reads. The reads are $1,1,2,1,2$, which add up to $7$, as the carry theorem says: $5+c_0+c_1=5+1+1$.

*Cost.* One bucket read per step. The mean costs are those of the stationary table above.

### The comparison

**Definition C6.6.4.51 (the comparison on a table of 1000 cells).** For $M=1000$ cells and $N$ keys, the table below lists the mean number of probes of a successful search $C$ and of an unsuccessful search $C'$ for the methods of this chapter. For separate chaining, $C=1+\frac{N-1}{2M}$ and the unsuccessful value is the mean number of list nodes read, $N/M$ (the head cell is not counted as a probe). For the other columns the unsuccessful value counts the last probe, at the empty cell. The coalesced, linear and uniform values are the exact formulas of the previous files, evaluated at $M=1000$.

Node: 6.4-def-compare · Lean: not yet stated

*Explanation.* The conventions differ by one probe for the separate chaining column, so compare it with the others by adding the one probe at the head. The Brent column is a simulation (the cost of a table with $M=1009$ cells for the same load factors), and it has no exact formula.

*Example.* The comparison, with $\alpha=N/M$.

| $N$ | separate $C$ | separate $C'$ | coalesced $C$ | coalesced $C'$ | linear $C$ | linear $C'$ | uniform $C$ | uniform $C'$ | Brent $C$ (simulated) |
|---|---|---|---|---|---|---|---|---|---|
| 500 | 1.2495 | 0.500 | 1.3036 | 1.1789 | 1.4960 | 2.4882 | 1.3847 | 1.9980 | 1.288 |
| 800 | 1.3995 | 0.800 | 1.5662 | 1.5863 | 2.9414 | 12.3236 | 2.0063 | 4.9801 | 1.592 |
| 900 | 1.4495 | 0.900 | 1.6746 | 1.8097 | 5.1014 | 41.0123 | 2.5461 | 9.9109 | 1.788 |
| 950 | 1.4745 | 0.950 | 1.7337 | 1.9433 | 8.3603 | 110.1039 | 3.1270 | 19.6275 | 1.954 |

*Example.* The reading of the table: at $N=900$ linear probing needs $41$ probes for a failed search and uniform probing needs $9.9$, while coalesced chaining needs $1.81$ node reads and separate chaining $0.9$ node reads. The price of chaining is the memory for the links.

*Remarks.* Which method to choose depends on what the table holds. Separate chaining and coalesced chaining need a link field in each record, and they allow the load factor above $1$ (separate chaining). Linear probing has the simplest code and the best locality, and its cost grows as $(1-\alpha)^{-2}$ for a failed search, so it needs a table that is not nearly full. Double hashing is near uniform probing with no extra storage, and Brent's rule or ordered hashing lower the cost of a search when the table is nearly full, at a cost on insertion. The external table with buckets of $b$ records reduces the number of page accesses to near $1$ for the load factors that are used in practice.

### The exercises

The table lists the 78 exercises of Section 6.4, with the exercises on all the methods of this chapter. The Solution column names the solutions in X3.

| Exercise | Rating | Markers | Solution |
|---|---|---|---|
| 6.4-1 | 20 |  | X3, Exercise 6.4-1 |
| 6.4-2 | 20 |  | X3, Exercise 6.4-2 |
| 6.4-3 | 23 |  | X3, Exercise 6.4-3 |
| 6.4-4 | 30 | M | X3, Exercise 6.4-4 |
| 6.4-5 | 15 |  | X3, Exercise 6.4-5 |
| 6.4-6 | 15 |  | X3, Exercise 6.4-6 |
| 6.4-7 | 30 | HM | X3, Exercise 6.4-7 |
| 6.4-8 | 34 | M | X3, Exercise 6.4-8 |
| 6.4-9 | 30 | M | X3, Exercise 6.4-9 |
| 6.4-10 | 38 | M | X3, Exercise 6.4-10 |
| 6.4-11 | 16 |  | X3, Exercise 6.4-11 |
| 6.4-12 | 21 | ▶ | X3, Exercise 6.4-12 |
| 6.4-13 | 24 | ▶ | X3, Exercise 6.4-13 |
| 6.4-14 | 24 |  | X3, Exercise 6.4-14 |
| 6.4-15 | 16 |  | X3, Exercise 6.4-15 |
| 6.4-16 | 10 |  | X3, Exercise 6.4-16 |
| 6.4-17 | 15 |  | X3, Exercise 6.4-17 |
| 6.4-18 | 21 | ▶ | X3, Exercise 6.4-18 |
| 6.4-19 | 40 |  | X3, Exercise 6.4-19 |
| 6.4-20 | 25 | M | X3, Exercise 6.4-20 |
| 6.4-21 | 20 | ▶ | X3, Exercise 6.4-21 |
| 6.4-22 | 27 |  | X3, Exercise 6.4-22 |
| 6.4-23 | 33 | ▶ | X3, Exercise 6.4-23 |
| 6.4-24 | 20 | M | X3, Exercise 6.4-24 |
| 6.4-25 | 19 | M | X3, Exercise 6.4-25 |
| 6.4-26 | 20 | M | X3, Exercise 6.4-26 |
| 6.4-27 | 27 | M | X3, Exercise 6.4-27 |
| 6.4-28 | 30 | M | X3, Exercise 6.4-28 |
| 6.4-29 | 21 | M | X3, Exercise 6.4-29 |
| 6.4-30 | 38 | M | X3, Exercise 6.4-30 |
| 6.4-31 | 40 | M | X3, Exercise 6.4-31 |
| 6.4-32 | 27 | M | X3, Exercise 6.4-32 |
| 6.4-33 | 23 | ▶ M | X3, Exercise 6.4-33 |
| 6.4-34 | 23 | ▶ M | X3, Exercise 6.4-34 |
| 6.4-35 | 24 | M | X3, Exercise 6.4-35 |
| 6.4-36 | 23 | M | X3, Exercise 6.4-36 |
| 6.4-37 | 29 | ▶ M | X3, Exercise 6.4-37 |
| 6.4-38 | 32 | M | X3, Exercise 6.4-38 |
| 6.4-39 | 28 | M | X3, Exercise 6.4-39 |
| 6.4-40 | 33 | M | X3, Exercise 6.4-40 |
| 6.4-41 | 40 | M | X3, Exercise 6.4-41 |
| 6.4-42 | 20 | ▶ M | X3, Exercise 6.4-42 |
| 6.4-43 | 44 | HM | X3, Exercise 6.4-43 |
| 6.4-44 | 43 | M | X3, Exercise 6.4-44 |
| 6.4-45 | 43 | M | X3, Exercise 6.4-45 |
| 6.4-46 | 42 | M | X3, Exercise 6.4-46 |
| 6.4-47 | 25 | M | X3, Exercise 6.4-47 |
| 6.4-48 | 21 | ▶ M | X3, Exercise 6.4-48 |
| 6.4-49 | 24 | HM | X3, Exercise 6.4-49 |
| 6.4-50 | 20 | M | X3, Exercise 6.4-50 |
| 6.4-51 | 17 | HM | X3, Exercise 6.4-51 |
| 6.4-52 | 20 | HM | X3, Exercise 6.4-52 |
| 6.4-53 | 20 | HM | X3, Exercise 6.4-53 |
| 6.4-54 | 28 | HM | X3, Exercise 6.4-54 |
| 6.4-55 | 43 | HM | X3, Exercise 6.4-55 |
| 6.4-56 | 43 | HM | X3, Exercise 6.4-56 |
| 6.4-57 | 47 | M | X3, Exercise 6.4-57 |
| 6.4-58 | 21 | M | X3, Exercise 6.4-58 |
| 6.4-59 | 25 | M | X3, Exercise 6.4-59 |
| 6.4-60 | 47 | M | X3, Exercise 6.4-60 |
| 6.4-61 | 46 | M | X3, Exercise 6.4-61 |
| 6.4-62 | 49 | M | X3, Exercise 6.4-62 |
| 6.4-63 | 25 | M | X3, Exercise 6.4-63 |
| 6.4-64 | 41 | M | X3, Exercise 6.4-64 |
| 6.4-65 | 20 |  | X3, Exercise 6.4-65 |
| 6.4-66 | 25 |  | X3, Exercise 6.4-66 |
| 6.4-67 | 41 | M | X3, Exercise 6.4-67 |
| 6.4-68 | 41 | M | X3, Exercise 6.4-68 |
| 6.4-69 | 25 | M | X3, Exercise 6.4-69 |
| 6.4-70 | 43 | HM | X3, Exercise 6.4-70 |
| 6.4-71 | 40 |  | X3, Exercise 6.4-71 |
| 6.4-72 | 28 | ▶ M | X3, Exercise 6.4-72 |
| 6.4-73 | 26 | M | X3, Exercise 6.4-73 |
| 6.4-74 | 29 | M | X3, Exercise 6.4-74 |
| 6.4-75 | 26 | M | X3, Exercise 6.4-75 |
| 6.4-76 | 21 | ▶ M | X3, Exercise 6.4-76 |
| 6.4-77 | 22 | M | X3, Exercise 6.4-77 |
| 6.4-78 | 26 | M | X3, Exercise 6.4-78 |

### Lean

External hashing and the carry theorem are not stated in Lean yet.

### Notes and history

The external table with buckets is the standard way to use hashing on a disk, where a bucket is a page. The values of the tables of this page were made for this chapter: the stationary costs by iteration of the chain, and the comparison by evaluation of the exact formulas at $M=1000$, with the Brent column simulated.
