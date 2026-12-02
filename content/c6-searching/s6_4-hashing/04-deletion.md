---
title: Deletion
follows: "6.4"
nodes: ["6.4-def-valid", "6.4-thm-valid-carries", "TA97Y9XE4Q", "6.4-def-delete", "Algorithm 6.4R", "6.4-alg-dead-cells"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Deletion

### Overview

Deleting a key from an open-addressing table is not as simple as marking its cell empty. This file shows why, gives the two cures (a marker for a dead cell, and the move-back rule that is special to linear probing), proves that the move-back rule leaves a table that no insertion order of the remaining keys could tell apart from a table that never held the deleted key, and gives a hand run.

### The ideas

**An empty cell ends a search.** A search stops at the first empty cell. If a key sits after a gap that was made by a deletion, the search for that key stops too early and wrongly reports that the key is absent.

**Two cures.** The first cure keeps the cell in use with a *dead* marker, so a search goes over it. This works with any probe sequence, but the dead cells stay and slow down the failures. The second cure, for linear probing only, moves back the keys that follow in the run, so that no gap is left that a path of a key crosses.

**The result is a table that was never touched.** After the move-back rule, the occupied cells are those of a table that was built without the deleted key. The costs of the last file are therefore still the costs of the table.

### Definitions, results and proofs

**Definition C6.6.4.30 (valid table).** A table filled by linear probing is *valid* if for every key $K$ in the cell $c$ all the cells from $h(K)$ up to $c$ (going forward, cyclically) are occupied.

Node: 6.4-def-valid · Lean: `TAOCP.S6_4.Good`

*Explanation.* A search for a key that is in a valid table finds it, because the search goes through exactly the cells from $h(K)$ to the cell of $K$, and none of them is empty. Every table that insertion produces is valid, because the cells before the place of a key were occupied when the key was inserted, and cells do not become empty.

*Example.* Let $M=7$ and $h(K)=K\bmod7$. The table with $1,8,15$ in the cells $1,2,3$ is valid. If $8$ is removed by marking the cell $2$ empty, the table is not valid: the key $15$ is in the cell $3$, and the path from $h(15)=1$ goes through the empty cell $2$. A search for $15$ stops at the cell $2$ and reports failure.

*Example.* The table with $1$ in the cell $1$ and $15$ in the cell $3$ (the cell $2$ empty) is not valid for the same reason. The table with $15$ in the cell $2$ and $1$ in the cell $1$ is valid.

**Theorem C6.6.4.31 (carries in a valid table, TAOCP Section 6.4).** Let a valid table hold the keys with $b_j$ keys of hash value $j$, and let $d_j$ be the number of keys whose path (from the hash cell to the cell of the key) contains both $j$ and $j+1$. Then $d_j=\max(0,\ b_j+d_{j-1}-1)$, and the cell $j$ is occupied iff $b_j+d_{j-1}\ge1$. In particular the set of occupied cells depends only on the numbers $b_j$.

Node: 6.4-thm-valid-carries · Lean: not yet stated

*Explanation.* This says that a valid table is the same table, as a set of occupied cells and as a set of displacements, whatever the order of the insertions was. It is a form of the order independence of the last file, now for every valid table.

*Example.* Let $M=5$ and $b=(0,0,2,0,0)$. Both valid tables, with the keys $x,y$ of hash value $2$ in the cells $(2,3)$ in either order, have $d_2=1$ and the occupied set $\{2,3\}$.

*Example.* Let $M=7$ and $b_4=2$, $b_5=1$ and all other $b_j=0$. Then $d_4=1$, $d_5=1$, $d_6=0$. The cells $4,5,6$ are occupied, and the others are empty, in every valid table.

*Proof.* The cell $j$ lies on the path of a key iff the key has the hash value $j$ ($b_j$ keys) or the path of the key crosses from $j-1$ to $j$ ($d_{j-1}$ keys). Each of these $b_j+d_{j-1}$ keys either is in the cell $j$ (at most one, since the cell holds one key) or crosses to $j+1$. If $b_j+d_{j-1}\ge1$, the cell $j$ is occupied, because a path of a valid table contains only occupied cells. If $b_j+d_{j-1}=0$, no key has a path through $j$, and the cell $j$ holds no key either (a key in the cell $j$ has its own path through $j$), so it is empty. This gives the formula for $d_j$ and the criterion for the cell. For $N<M$ the cyclic system has exactly one solution, by the proof of the carry sequence in the previous file (the book leaves this to exercise 32). So the numbers $d_j$, and with them the occupied cells, are fixed by the numbers $b_j$. $\square$

**Theorem C6.6.4.32 (the move-back rule, TAOCP exercise 6.4-22).** Let the table be valid and let the algorithm delete the key in the cell $j$. The final table is valid and holds the other keys. Its set of occupied cells is the set that linear probing gives to the other keys, in any insertion order. In particular the mean costs $C_{N-1}$ and $C'_{N-1}$ of Theorem 6.4K hold again after the deletion, when the hash sequence of the remaining keys is uniform.

Node: TA97Y9XE4Q · Lean: not yet stated

*Explanation.* The deletion causes no loss of quality. This is special to linear probing: with a probe sequence that depends on a second hash function, a key that follows in the sequence of one key need not lie in the same run as the key, and no such local rule exists.

*Example.* In the worked run the deletion of $11$ from nine keys gives a table of eight keys. The table that is built from the keys $24,37,12,25$ with the hash values $11,11,12,12$ alone has the occupied set $\{11,12,0,1\}$, the same as in the run.

*Example.* An exhaustive run deletes every key from the table of every hash sequence, for $(M,N)=(5,4),(6,4),(7,5),(6,5)$. These are $130599$ pairs of a sequence and a deleted key. Every final table is valid and has the occupied set of the remaining keys.

*Plan of the proof.* Show that the invariant holds in every round, so the final table is valid. Then use the theorem on carries, which says that a valid table has the occupied set that is determined by the hash values.

*Proof.* At the start $i=j$ and no cell lies strictly between, so the invariant holds, with the table valid except for the hole $j$, because the hole was a cell on some paths (the paths of the keys that follow in the run).

Take a round. Let the cell $i$ hold the key $K$ with the hash value $r$.

If $r\in(j,i]$, then the path of $K$ goes from $r$ to $i$ and does not contain $j$, since $j<r$ in the cyclic order from $j$. All the cells of the path were occupied before, and they are not the hole, so the path is still full. The invariant extends to the cell $i$.

If $r\notin(j,i]$, then, because the path of $K$ before the deletion was full and ended at $i$, it contains the old cell $j$ (the hole was on it, since the path is the cyclic interval $[r,i]$ and $r\notin(j,i]$ means $j\in[r,i)$). Move $K$ to the cell $j$. The path of $K$ is now the interval from $r$ to $j$, which is a part of the old path before the hole, and all its cells are occupied (the cells before the first hole are unchanged, and the cells of an earlier hole have been refilled). The cell $i$ is now the hole. The keys in the cells strictly between the old $j$ and $i$ have the paths in $(j,c]$ with $c<i$, so they do not contain $i$ either, and the invariant holds with the hole $i$ and the empty gap of cells between.

When the cell $i$ is empty, the loop stops. All the keys of the run after the hole have paths that do not contain the hole (invariant), and the keys that are after the empty cell $i$ are not affected, since their paths cannot contain the hole (they would have to contain the empty cell $i$ first, but a path contains only occupied cells). So the table is valid. By the theorem on carries, a valid table with the given hash values has a unique set of occupied cells. The table of the remaining keys that linear probing builds is valid and has the same hash values, so it has the same occupied set. The cost statement follows from this, since the cost $C_n$ is a function of the carry sequence, which is the same. $\square$

**Definition C6.6.4.33 (lazy deletion, TAOCP Section 6.4).** A cell that held a key that was deleted gets the marker *dead*. A search treats a dead cell as occupied by a different key. An insertion that finds the key absent (the search reached an empty cell) may use the first dead cell met on the way.

Node: 6.4-def-delete · Lean: not yet stated

*Explanation.* The table stays valid at once, with no moves. The price is that dead cells count as occupied for the stop rule, so the effective load is $(\text{live}+\text{dead})/M$ and the failure cost grows with it. A *rebuild* (insert all the live keys into a fresh table) removes the dead cells, and it is done when the number of dead cells is large.

*Example.* Take $M=7$, $h(K)=K\bmod7$ and the keys $1,8,15,2$ with the hash values $1,1,1,2$. They go to the cells $1,2,3,4$. Delete $8$ by a dead marker: the cell $2$ is dead. A search for $15$ probes the cells $1,2,3$ and costs $3$ probes, the same as before the deletion. A search for $9$ (hash value $2$) probes $2$ (dead), $3$, $4$ and $5$ (empty), so $4$ probes, and it fails.

*Example.* With the move-back rule instead the table becomes $1,15,2$ in the cells $1,2,3$. A search for $15$ costs $2$ probes, a search for $2$ costs $2$ probes instead of $3$, and a search for $9$ costs $3$ probes (cells $2,3,4$).

### Algorithms and programs

**Algorithm C6.6.4.34 (deletion with linear probing: move back, after TAOCP Algorithm 6.4R).** Input: a valid table of $M$ cells with an empty cell, the hash function $h$, and a cell number $j$ that holds a key. Output: a valid table without that key.

Node: Algorithm 6.4R · Lean: not yet stated

*The idea.* Empty the cell $j$. Then walk forward over the cells of the run. A key can stay if its hash cell is after the hole, so that its path does not contain the hole. Otherwise move it into the hole, and its old cell becomes the new hole.

*The steps.*

```text
function lp_delete(j):
    T[j] <- nil
    i <- j
    loop:
        i <- (i + 1) mod M
        if T[i] = nil: return
        r <- h(T[i])
        if r lies cyclically in (j, i]:       // 0 < (r - j) mod M <= (i - j) mod M
            continue                           // the key stays
        T[j] <- T[i]; T[i] <- nil; j <- i      // the key moves into the hole
```

*Invariant.* At the start of each round, the table is valid except for the hole $j$, and for every occupied cell $c$ strictly between $j$ and $i$ (cyclically) the hash value of its key lies in $(j,c]$, so its path does not contain the hole. Also the cells that the algorithm has not reached are as they were.

*A worked run.* Take $M=13$ and the table of the run in the last file: cell $0$ holds $37$, $1$ holds $12$, $2$ holds $25$, $3$ holds $3$, $4$ holds $16$, $5$ holds $29$, $7$ holds $7$, $11$ holds $11$, $12$ holds $24$, and the cells $6,8,9,10$ are empty. The hash values are $h(11)=h(24)=h(37)=11$, $h(12)=h(25)=12$, $h(3)=h(16)=h(29)=3$ and $h(7)=7$. Delete the key $11$ in the cell $11$.

| $i$ | key | $h$ | $h$ in $(j,i]$? | action | hole $j$ after |
|---|---|---|---|---|---|
| 12 | 24 | 11 | no, $(11,12]$ | move $24$ to $11$ | 12 |
| 0 | 37 | 11 | no, $(12,0]$ | move $37$ to $12$ | 0 |
| 1 | 12 | 12 | no, $(0,1]$ | move $12$ to $0$ | 1 |
| 2 | 25 | 12 | no, $(1,2]$ | move $25$ to $1$ | 2 |
| 3 | 3 | 3 | yes, $(2,3]$ | stays | 2 |
| 4 | 16 | 3 | yes, $(2,4]$ | stays | 2 |
| 5 | 29 | 3 | yes, $(2,5]$ | stays | 2 |
| 6 | empty | | | stop | 2 |

The new table has $12$ in the cell $0$, $25$ in the cell $1$, the cell $2$ empty, $3,16,29$ in the cells $3,4,5$, $7$ in the cell $7$, $24$ in the cell $11$ and $37$ in the cell $12$. It is the table that linear probing gives to the keys $24,37,12,25,3,16,29,7$ in this order. The algorithm made $4$ moves and looked at $8$ cells.

*Cost.* The algorithm looks at the cells from $j+1$ up to the first empty cell, so it costs the length of the rest of the run plus one, and it moves a number of keys that is at most the length of the run. The book's Algorithm 6.4R walks downward, to match its Algorithm 6.4L, and the rule is the mirror image of this one. The mean number of moves is the subject of exercise 64, which is rated M41.

**Algorithm C6.6.4.35 (search and insert with dead cells).** Input: the table with the cell states empty, dead or occupied, with at least one empty cell; a key $K$. Output: the cell of $K$, inserting it if absent.

Node: 6.4-alg-dead-cells · Lean: not yet stated

*The steps.*

```text
function lp_lazy(K):
    i <- h(K); spot <- nil
    while T[i] is not empty:
        if T[i] is dead:
            if spot = nil: spot <- i
        else if T[i] = K: return i
        i <- (i + 1) mod M
    if spot = nil: spot <- i
    T[spot] <- K
    return spot
```

*Invariant.* The cells from $h(K)$ up to the cell before $i$ hold other keys or dead markers, and `spot` is the first dead cell among them, if any. The key is absent when the loop ends, since a valid table keeps every key on its path.

*A worked run.* In the example above, insert $22$ (hash value $1$) into the table with the dead cell $2$. The search goes over the cells $1,2$ (dead, `spot` $\leftarrow2$), $3,4$ and stops at the empty cell $5$. The key goes to the cell $2$. Its later successful search costs $2$ probes.

*Cost.* A failure probes the same cells as in the table in which every dead cell holds a key. When no insertion has reused a dead cell, that table is the table that linear probing builds from all the keys ever inserted, so the costs of Theorem 6.4K hold with $N$ the number of live and dead cells. The loop stops because some cell is empty. Exercise 63 asks for the mean number of insertions until every cell has been used at least once. After that no cell is empty, and every failure runs around the whole table.

### The exercises

The table of all $78$ exercises of Section 6.4 is in the last file of this chapter.

### Lean

The file `TAOCP/V3/S6_4.lean` of tamnd/taocp-lean at main (commit 978c0ec) leaves out deletion, and so Algorithm R and the dead cells are not stated in Lean. Its invariant `TAOCP.S6_4.Good` is the definition of a valid table, for any probe sequences. The third file of the section describes the rest of the Lean code.

### Notes and history

W. W. Peterson's study of 1957 already noted that the costs of linear probing grow when keys are deleted. The book gives the move-back rule as Algorithm 6.4R and proves in exercise 22 that it leaves the mean costs of Theorem 6.4K unchanged. It notes that no such rule exists for double hashing. T. Gunji and E. Goto (1980) proposed cures that move no key and work with every probe sequence: a count with each key of the other keys that collide with it, so that a dead cell can become empty when its count falls to zero; or a pass over the whole table that clears the dead cells when there are too many.
