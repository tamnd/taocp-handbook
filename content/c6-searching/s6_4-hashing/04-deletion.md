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

Deleting a key from an open-addressing table looks like the easiest operation: empty its cell. It is not, because an empty cell tells every later search that its key cannot be farther on, and keys that were placed beyond the cell now become unreachable. There are two cures. A marker can keep the cell in use as a dead cell, which works with any probe sequence at the price of slower failures. For linear probing there is a better one, a rule that moves keys back into the hole and leaves a table that no insertion order of the remaining keys could tell apart from a table that never held the deleted key. The second cure is the main result here, and a hand run shows it at work.

### The ideas

The trouble comes from the stop rule. A search stops at the first empty cell, so if a key sits after a gap made by a deletion, the search for that key stops too early and wrongly reports that the key is absent.

One cure keeps the cell in use with a *dead* marker, which a search goes over. It works with any probe sequence, but the dead cells stay and slow down the failures. The other cure, for linear probing only, moves back the keys that follow in the run, so that no gap is left on the path of any key.

The move-back rule does more than keep searches correct. After it, the occupied cells are those of a table built without the deleted key, so the costs of the last file are still the costs of the table.

### Definitions, results and proofs

To say what a deletion must preserve, the first definition names the property that makes a search work.

**Definition C6.6.4.30 (valid table).** A table filled by linear probing is *valid* if for every key $K$ in the cell $c$ all the cells from $h(K)$ up to $c$ (going forward, cyclically) are occupied.

Node: 6.4-def-valid · Lean: `TAOCP.S6_4.Good`

A search for a key of a valid table finds it, because the search goes through exactly the cells from $h(K)$ to the cell of $K$, and none of them is empty. Every table that insertion produces is valid, because the cells before the place of a key were occupied when the key was inserted, and cells do not become empty.

Let $M=7$ and $h(K)=K\bmod7$. The table with $1,8,15$ in the cells $1,2,3$ is valid. If $8$ is removed by marking the cell $2$ empty, the table is no longer valid: the key $15$ is in the cell $3$, and the path from $h(15)=1$ goes through the empty cell $2$, so a search for $15$ stops at the cell $2$ and reports failure. Moving $15$ back into the cell $2$ repairs it: the table with $1$ in the cell $1$ and $15$ in the cell $2$ is valid, and this repair is what the move-back rule below does in general.

A valid table has more structure than the way it was built: it is determined, as a set of cells, by the hash values alone.

**Theorem C6.6.4.31 (carries in a valid table, TAOCP Section 6.4).** Let a valid table hold the keys with $b_j$ keys of hash value $j$, and let $d_j$ be the number of keys whose path (from the hash cell to the cell of the key) contains both $j$ and $j+1$. Then $d_j=\max(0,\ b_j+d_{j-1}-1)$, and the cell $j$ is occupied iff $b_j+d_{j-1}\ge1$. In particular the set of occupied cells depends only on the numbers $b_j$.

Node: 6.4-thm-valid-carries · Lean: not yet stated

So a valid table is the same table, as a set of occupied cells and as a set of displacements, whatever the order of the insertions was. This is the order independence of the last file, now for every valid table and not only for those built by insertion. With $M=5$ and $b=(0,0,2,0,0)$, both valid tables that hold two keys of hash value $2$ in the cells $(2,3)$, in either order, have $d_2=1$ and the occupied set $\{2,3\}$. With $M=7$, $b_4=2$, $b_5=1$ and all other $b_j=0$, one finds $d_4=1$, $d_5=1$, $d_6=0$; the cells $4,5,6$ are occupied and the others are empty in every valid table.

*Proof.* Count the keys whose path contains the cell $j$. These are the keys with the hash value $j$ ($b_j$ keys) and the keys whose path crosses from $j-1$ to $j$ ($d_{j-1}$ keys). Each of these $b_j+d_{j-1}$ keys either is in the cell $j$ (at most one, since the cell holds one key) or crosses to $j+1$. If $b_j+d_{j-1}\ge1$, the cell $j$ is occupied, because a path of a valid table contains only occupied cells. If $b_j+d_{j-1}=0$, no key has a path through $j$, and the cell $j$ holds no key either (a key in the cell $j$ has its own path through $j$), so it is empty. This gives the formula for $d_j$ and the criterion for the cell. For $N<M$ the cyclic system has exactly one solution, by the proof of the carry sequence in the previous file (the book leaves this to exercise 32). So the numbers $d_j$, and with them the occupied cells, are fixed by the numbers $b_j$. $\square$

Now the main result: after a deletion, the table is exactly as good as one that never held the key.

**Theorem C6.6.4.32 (the move-back rule, TAOCP exercise 6.4-22).** Let the table be valid and let the algorithm below delete the key in the cell $j$. The final table is valid and holds the other keys. Its set of occupied cells is the set that linear probing gives to the other keys, in any insertion order. In particular the mean costs $C_{N-1}$ and $C'_{N-1}$ of Theorem 6.4K hold again after the deletion, when the hash sequence of the remaining keys is uniform.

Node: TA97Y9XE4Q · Lean: not yet stated

A deletion therefore costs no quality. This is special to linear probing: with a probe sequence that depends on a second hash function, the keys that follow a key in its sequence need not lie in its run, and no such local rule exists.

In the worked run below, the deletion of $11$ from nine keys gives a table of eight keys. The keys $24,37,12,25$ with the hash values $11,11,12,12$, built alone, occupy $\{11,12,0,1\}$, the same cells that they occupy after the deletion. The small cases can be settled completely: for $(M,N)=(5,4),(6,4),(7,5),(6,5)$ there are $130599$ pairs of a hash sequence and a key to delete, and in every one the final table is valid and has the occupied set of the remaining keys.

The proof tracks the hole. The algorithm walks forward from the hole $j$ with a cell $i$, and a key at $i$ either stays, when its path does not contain the hole, or moves into the hole, which then jumps to $i$. The invariant is the one stated with the algorithm: (a) every cell other than the hole $j$ that lies on the path of a key is occupied, and (b) every occupied cell $c$ strictly between $j$ and $i$ holds a key whose hash value lies in $(j,c]$, so that its path avoids the hole. When $i$ reaches an empty cell, a key whose path still contained the hole would have to lie beyond $i$, and its path would then pass the empty cell $i$, which (a) forbids.

*Proof.* At the start $i=j$, so (b) says nothing, and (a) holds because the table was valid and only the cell $j$ has been emptied.

Take a round, in which $i$ moves forward by one cell. Suppose first that the new cell $i$ holds the key $K$ with the hash value $r$. The path of $K$ is the cyclic interval $[r,i]$.

If $r\in(j,i]$, the path $[r,i]$ lies inside $(j,i]$ and does not contain $j$. Nothing moves, so (a) still holds, and (b) now holds for the cell $i$ as well.

If $r\notin(j,i]$, then $r$ lies in the cyclic interval $(i,j]$, so going forward from $r$ one meets $j$ before $i$, and the path $[r,i]$ contains $j$. Move $K$ to the cell $j$. Its new path is $[r,j]$, a part of the old one: the cells of $[r,j)$ are occupied by (a), and $j$ is now filled. The cell $i$ becomes the hole, and the algorithm sets $j\leftarrow i$. A cell on a path other than the new hole was either occupied before, and still is, or was the old hole, which is now filled, so (a) holds for the new hole. Since $j=i$ again, (b) says nothing.

Suppose now that the new cell $i$ is empty, so that the loop stops. Let a key in the cell $c$ have a path $[r,c]$ that contains $j$. The cell $c$ is not $j$ or $i$, which are empty, and by (b) it is not strictly between $j$ and $i$, so $c$ comes after $i$ in the cyclic order from $j$. A path that contains $j$ and ends at $c$ contains every cell from $j$ to $c$, the empty cell $i$ among them, and (a) forbids that. So no path contains the hole, every path is full, and the table is valid. By the theorem on carries, a valid table with given hash values has a unique set of occupied cells. The table that linear probing builds from the remaining keys is valid and has the same hash values, so it has the same occupied set. The cost statement follows, since the cost $C_n$ is a function of the carry sequence, which is the same. $\square$

The second cure keeps the keys where they are and marks the cell.

**Definition C6.6.4.33 (lazy deletion, TAOCP Section 6.4).** A cell that held a key that was deleted gets the marker *dead*. A search treats a dead cell as occupied by a different key. An insertion that finds the key absent (the search reached an empty cell) may use the first dead cell met on the way.

Node: 6.4-def-delete · Lean: not yet stated

The table stays valid at once, with no moves. The price is that dead cells count as occupied for the stop rule, so the effective load is $(\text{live}+\text{dead})/M$ and the failure cost grows with it. A *rebuild*, which inserts all the live keys into a fresh table, removes the dead cells, and it is done when they become numerous.

Take $M=7$, $h(K)=K\bmod7$ and the keys $1,8,15,2$ with the hash values $1,1,1,2$. They go to the cells $1,2,3,4$. Delete $8$ by a dead marker, so that the cell $2$ is dead. A search for $15$ probes the cells $1,2,3$ and costs $3$ probes, the same as before the deletion. A search for $9$ (hash value $2$) probes $2$ (dead), $3$, $4$ and $5$ (empty), so $4$ probes, and it fails. With the move-back rule instead, the table becomes $1,15,2$ in the cells $1,2,3$. A search for $15$ costs $2$ probes, a search for $2$ costs $2$ probes instead of $3$, and a search for $9$ costs $3$ probes (cells $2,3,4$), so the move-back rule keeps every search short.

### Algorithms and programs

**Algorithm C6.6.4.34 (deletion with linear probing: move back, after TAOCP Algorithm 6.4R).** Input: a valid table of $M$ cells with an empty cell, the hash function $h$, and a cell number $j$ that holds a key. Output: a valid table without that key.

Node: Algorithm 6.4R · Lean: not yet stated

Empty the cell $j$ and walk forward over the cells of the run. A key can stay if its hash cell is after the hole, so that its path does not contain the hole. Otherwise move it into the hole, and its old cell becomes the new hole.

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

At the start of each round the table is valid except for the hole $j$, and for every occupied cell $c$ strictly between $j$ and $i$ (cyclically) the hash value of its key lies in $(j,c]$, so its path does not contain the hole. The cells that the algorithm has not reached are as they were. The proof of Theorem C6.6.4.32 shows that the loop keeps this invariant and that it stops at the first empty cell.

Take $M=13$ and the table of the run in the last file: cell $0$ holds $37$, $1$ holds $12$, $2$ holds $25$, $3$ holds $3$, $4$ holds $16$, $5$ holds $29$, $7$ holds $7$, $11$ holds $11$, $12$ holds $24$, and the cells $6,8,9,10$ are empty. The hash values are $h(11)=h(24)=h(37)=11$, $h(12)=h(25)=12$, $h(3)=h(16)=h(29)=3$ and $h(7)=7$. Delete the key $11$ in the cell $11$.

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

The new table has $12$ in the cell $0$, $25$ in the cell $1$, the cell $2$ empty, $3,16,29$ in the cells $3,4,5$, $7$ in the cell $7$, $24$ in the cell $11$ and $37$ in the cell $12$. It is the table that linear probing gives to the keys $24,37,12,25,3,16,29,7$ in this order. The algorithm made $4$ moves and looked at $8$ cells. In general it looks at the cells from $j+1$ up to the first empty cell, so it costs the length of the rest of the run plus one, and it moves at most as many keys as the run holds. The book's Algorithm 6.4R walks downward, to match its Algorithm 6.4L, and its rule is the mirror image of this one. The mean number of moves is the subject of exercise 64, which is rated M41.

**Algorithm C6.6.4.35 (search and insert with dead cells).** Input: the table with the cell states empty, dead or occupied, with at least one empty cell; a key $K$. Output: the cell of $K$, inserting it if absent.

Node: 6.4-alg-dead-cells · Lean: not yet stated

The walk remembers the first dead cell on the way, because that is where an absent key may be put without making the run longer.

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

The cells from $h(K)$ up to the cell before $i$ hold other keys or dead markers, and `spot` is the first dead cell among them, if any. The key is absent when the loop ends, since a valid table keeps every key on its path.

In the example above, insert $22$ (hash value $1$) into the table with the dead cell $2$. The search goes over the cells $1,2$ (dead, `spot` $\leftarrow2$), $3,4$ and stops at the empty cell $5$. The key goes to the cell $2$, and its later successful search costs $2$ probes.

A failure probes the same cells as in the table in which every dead cell holds a key. When no insertion has reused a dead cell, that table is the table that linear probing builds from all the keys ever inserted, so the costs of Theorem 6.4K hold with $N$ the number of live and dead cells. The loop stops because some cell is empty. Exercise 63 asks for the mean number of insertions until every cell has been used at least once; after that no cell is empty, and every failure runs around the whole table.

### The exercises

The table of all $78$ exercises of Section 6.4 is at the end of the last file of this chapter, with a guide to the order in which to do them.

### Lean

The Lean file for Section 6.4 has no statement on deletion, so the move-back rule and the dead cells are proved only on paper here, with the exhaustive check quoted above. What it does contain is the definition of a valid table: its central invariant, that every key sits at a cell of its own probe sequence with all earlier cells occupied, is the validity of this file for any probe sequence, not only linear ones. The third file of the section describes the rest of the Lean code.

### Notes and history

W. W. Peterson's study of 1957 already noted that the costs of linear probing grow when keys are deleted. The book gives the move-back rule as Algorithm 6.4R and proves in exercise 22 that it leaves the mean costs of Theorem 6.4K unchanged. It notes that no such rule exists for double hashing. T. Gunji and E. Goto (1980) proposed cures that move no key and work with every probe sequence: a count with each key of the other keys that collide with it, so that a dead cell can become empty when its count falls to zero; or a pass over the whole table that clears the dead cells when there are too many.
