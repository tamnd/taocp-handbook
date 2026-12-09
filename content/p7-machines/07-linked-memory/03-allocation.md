---
title: Allocation of nodes
follows: "2.5"
sources: [Knu97]
reads_with: []
requires: [P1, P7.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Allocation of nodes

### Statement

The operations of Section 2 need fresh nodes, and they free nodes that a program no longer uses. Something must track the available nodes at a cost that does not grow with the size of the pool, and the answer is to link them into a list of their own. The pool has a fixed size of $N$ nodes of size $2$, and each node is free, in use or lost.

**Definition P7.7.48 (the available space list).** The *available space list* is a singly linked list of the free nodes. A variable $\text{AVAIL}$ holds its first pointer, and $\text{AVAIL} = \Lambda$ means that no node is free. The nodes on this list are called *free*. A node that a program holds and uses is *in use*.

**Example P7.7.49.** A pool of $N = 6$ nodes at the addresses $2, 4, 6, 8, 10, 12$ has at the start $\text{LINK}(2) = 4$, $\text{LINK}(4) = 6$, $\text{LINK}(6) = 8$, $\text{LINK}(8) = 10$, $\text{LINK}(10) = 12$, $\text{LINK}(12) = \Lambda$ and $\text{AVAIL} = 2$ (the word $M[a+1]$ of the node $a$ holds the link, as in Section 1). All six nodes are free.

**Example P7.7.50.** After the program takes the nodes $2$ and $4$, the available space list is $6, 8, 10, 12$ and $\text{AVAIL} = 6$. Two nodes are in use and four are free.

**Algorithm P7.7.51 (allocate and free).** Allocation takes the first node of the available space list. Freeing puts a node at the front of it.

```
allocate:                       free(x):
    if AVAIL = Λ then overflow      LINK(x) <- AVAIL
    x <- AVAIL                      AVAIL <- x
    AVAIL <- LINK(x)
    return x
```

On MIX, with $\text{rI1}$ for the node, the allocation is

```
ALLOC   LD1   AVAIL
        J1Z   OVERFLOW
        LD2   1,1
        ST2   AVAIL
```

and the freeing of the node whose address is in $\text{rI1}$ is

```
FREE    LD2   AVAIL
        ST2   1,1
        ST1   AVAIL
```

The time of ALLOC is $2 + 1 + 2 + 2 = 7u$ and the time of FREE is $2 + 2 + 2 = 6u$, by the table of times of P7.3. Both are independent of the size of the pool.

**Example P7.7.52.** From the initial pool above, three allocations give the nodes $2, 4, 6$ and $\text{AVAIL} = 8$. The call free($4$) sets $\text{LINK}(4) = 8$ and $\text{AVAIL} = 4$. The next allocation returns $4$ and sets $\text{AVAIL} = 8$ again.

**Example P7.7.53.** Free the nodes $2$ and then $6$. Free($2$): $\text{LINK}(2) = 8$, $\text{AVAIL} = 2$. Free($6$): $\text{LINK}(6) = 2$, $\text{AVAIL} = 6$. The available list is $6, 2, 8, 10, 12$. The order of the list is the reverse of the order of freeing, followed by the older free nodes.

**Theorem P7.7.54 (last in, first out).** If free($x$) is followed at once by an allocation, the allocation returns $x$. In general, the available space list behaves like a stack: the allocation pops it and free pushes it.

*Proof.* Free followed by allocation undoes itself, because the two operations are inverse at the front of the list. After free($x$), $\text{AVAIL} = x$ by the last line of free. The allocation returns $\text{AVAIL} = x$ and sets $\text{AVAIL} = \text{LINK}(x)$, which is the old $\text{AVAIL}$ by the first line of free. So the list is the same as before the free. $\square$

**Example P7.7.55.** This is the case of the example above: free($4$) then allocate returns $4$ and the list $8, 10, 12$ is back.

A stack of free nodes is useful only if it stays a proper list whose length can be predicted, and one rule of use gives both: a program frees only what it has allocated and not yet freed.

**Theorem P7.7.56 (conservation of nodes).** Let a program start with a full pool and use only the operations allocate and free(x), where each free applies to a node that the program got from an earlier allocate and has not freed since. Then at every moment the available space list is a proper list of distinct nodes of the pool, and the number of free nodes is $N - a + f$, where $a$ is the number of allocations that succeeded and $f$ is the number of calls of free so far.

*Proof.* There are two claims, the shape of the list and the count, and each follows by induction on the number of operations. For the shape, the list at the start is $s, s+2, \dots$, which is proper with distinct nodes. An allocation removes the first node of a proper list of distinct nodes, so the rest is still proper and distinct. A free($x$) applies to a node that is in use, so $x$ is not on the available list (a node is on the list or in use, and not both, by the rule of use), and the new list, $x$ followed by the old list, is proper with distinct nodes. For the count, the list starts with $N$ nodes, each allocation removes one, and each free adds one. $\square$

**Example P7.7.57.** Take the pool of $6$ nodes. After three allocations ($a = 3$) and one free ($f = 1$) there are $6 - 3 + 1 = 4$ free nodes. The list is $4, 8, 10, 12$.

**Example P7.7.58.** If the program frees a node twice, the rule of use is broken and the theorem does not apply. Free($4$) twice in a row: the first call gives $\text{LINK}(4) = 8$ and $\text{AVAIL} = 4$. The second call gives $\text{LINK}(4) = \text{AVAIL} = 4$ and $\text{AVAIL} = 4$. The node $4$ links to itself, and the nodes $8, 10, 12$ are lost.

The theorem speaks only of the free nodes, and the two classic errors occur among the nodes in use. One loses a node, the other keeps a pointer to a node that is no longer the program's.

**Definition P7.7.59 (lost node and dangling pointer).** A node is *lost*, or *garbage*, if it is not free and no pointer that the program holds reaches it by a chain. A pointer is *dangling* if it points to a free node.

**Example P7.7.60.** A program allocates the node $6$ and keeps its address in a variable $v$. If it then sets $v \leftarrow \Lambda$ without a call of free, the node $6$ is neither on the available list nor reachable. It is lost, and the pool has one node less for ever, unless a program of recovery finds it.

**Example P7.7.61.** The program allocates the node $4$ and copies the pointer: $v \leftarrow 4$, $w \leftarrow 4$. It calls free($v$). The pointer $w$ is now dangling. The next allocation returns $4$ for another use, and a write through $w$ changes the data of that other use.

The initial linking of the $N$ nodes costs $N$ writes, 

**Algorithm P7.7.62 (the lazy pool).** A program can avoid this cost. It keeps a variable $\text{POOLMAX}$ with the address of the first node that was never used, and the available space list holds only the nodes that were freed.

```
allocate:
    if AVAIL != Λ then  x <- AVAIL ;  AVAIL <- LINK(x) ;  return x
    if POOLMAX > LAST then overflow
    x <- POOLMAX ;  POOLMAX <- POOLMAX + 2 ;  return x
```

Here $\text{LAST}$ is the address of the last node of the pool. Free is the same as before.

**Example P7.7.63.** The pool at $2, \dots, 12$ with $\text{POOLMAX} = 2$, $\text{AVAIL} = \Lambda$ and $\text{LAST} = 12$. Three allocations return $2, 4, 6$ and $\text{POOLMAX} = 8$. Free($4$) gives $\text{AVAIL} = 4$. The next allocation returns $4$. The next after it returns $8$ and $\text{POOLMAX} = 10$. After seven allocations in all, with the one free, the pool is used up, and the eighth without a free gives overflow.

**Theorem P7.7.64 (the lazy pool is exact).** The lazy pool returns the nodes of the pool in a valid way, and an overflow occurs only if all $N$ nodes are in use.

*Proof.* The idea is to sort the nodes into three kinds by address and by membership in the available list, and to check that each operation keeps the sorting. At each moment each node of the pool is of one of three kinds. A node with an address $a \ge \text{POOLMAX}$ was never used. A node with $a < \text{POOLMAX}$ that is on the available list is free. A node with $a < \text{POOLMAX}$ that is not on the list is in use. The allocation takes from the available list first and then from the never used nodes, and it moves $\text{POOLMAX}$ past the node that it takes; a free moves a node from the third kind to the second. So the three kinds stay as described. An overflow occurs when $\text{AVAIL} = \Lambda$ and $\text{POOLMAX} > \text{LAST}$. Then no node is free and no node is never used, so all $N$ nodes are in use. $\square$

### Examples

**A run of the pool.** The table gives the state after each operation of the sequence: allocate $\to a$, allocate $\to b$, allocate $\to c$, free($b$), allocate $\to d$, free($a$), free($c$), on the pool of six nodes.

| operation | result | AVAIL | the available list | free nodes |
|---|---|---|---|---|
| start | | 2 | 2, 4, 6, 8, 10, 12 | 6 |
| allocate | $a = 2$ | 4 | 4, 6, 8, 10, 12 | 5 |
| allocate | $b = 4$ | 6 | 6, 8, 10, 12 | 4 |
| allocate | $c = 6$ | 8 | 8, 10, 12 | 3 |
| free($b$) | | 4 | 4, 8, 10, 12 | 4 |
| allocate | $d = 4$ | 8 | 8, 10, 12 | 3 |
| free($a$) | | 2 | 2, 8, 10, 12 | 4 |
| free($c$) | | 6 | 6, 2, 8, 10, 12 | 5 |

The count of free nodes is $6 - 4 + 3 = 5$ at the end, as the theorem says, with $a = 4$ allocations and $f = 3$ frees.

**A node of size $k$.** The nodes of size $3$ have the addresses $s, s+3, s+6, \dots$. The same algorithms apply, with $\text{POOLMAX} \leftarrow \text{POOLMAX} + 3$. Nodes of several sizes in one pool need a more complicated method, which is not in this chapter.

**The cost of a program with $n$ nodes.** A program that builds a list of $n$ nodes by $n$ allocations spends $7n\,u$ in the allocations alone. A program that frees the nodes of the list one by one calls FREE $n$ times and spends $6n\,u$ in FREE, besides the time of the walk that finds the nodes.

### Exercises

Start with the hand computations, Exercises 1, 2, 4, 7, 10 and 11; Exercises 7, 10 and 11 show the errors of a program at work. Exercises 3, 5, 6 and 12 test the proofs, Exercises 8, 9 and 13 ask what a program may assume about the order of the available list, and Exercises 14 to 16 lead to costs.

1. [10] Give the available space list of the pool $2, 4, 6, 8, 10, 12$ after four allocations.
2. [10] Run the sequence allocate, allocate, free(first), allocate on the pool of six nodes. Give the three results and the list after each step.
3. [M15] Prove that after $a$ successful allocations and no free, the allocated nodes are $s, s+2, \dots, s + 2(a-1)$.
4. [15] Give the time of ALLOC followed by FREE on the same node, on MIX.
5. [M20] Prove that the allocation takes $2$ reads and $1$ write, and that free takes $1$ read and $2$ writes.
6. [M20] Show that if each free is paired with an earlier allocation, then the number of free nodes is never more than $N$ and never negative.
7. [15] A program frees the same node twice. Show the state of the memory after the second free for the node $2$ and the available list $2, 4, 6$.
8. [20] Give a sequence of operations on the pool of six nodes in which the allocation returns the nodes in the order $2, 4, 6$ and a later sequence in which the order is $6, 2, 4$.
9. [M20] Show that the order of the nodes on the available list can be any permutation of the free nodes, and that the program cannot rely on it.
10. [15] A variable $v$ is the only holder of the head of a list of three nodes, and the program sets $v \leftarrow \Lambda$ with no call of free. Which nodes are lost? Explain with the definition.
11. [20] Give a program of three steps with a dangling pointer, and say what the read through the pointer gives.
12. [M20] On the lazy pool of $N$ nodes, let $m$ be the number of allocations that came from the never used region and $a$ the number of allocations in all. Show that $m = (\text{POOLMAX} - s)/2$ and that $m \le a$.
13. [M25] Prove that the lazy pool and the full pool, run on the same correct sequence of allocations and frees, return the same address for each allocation. Hint: the available list of the full pool is the available list of the lazy pool followed by the never used nodes in the order of their addresses.
14. [20] Give the time on MIX of the lazy allocation of a node from the never used region, in the case $\text{AVAIL} = \Lambda$.
15. [M25] A program builds $n$ nodes into a singly linked list and then frees them all in one pass from the head. Give the number of accesses of the construction and of the freeing, and show that after the freeing the pool has the same number of free nodes as before the construction.
16. [20] Show a way to free a whole circular list of $m$ nodes in $3$ steps without a walk, by a trick like that of the splice of Section 2.

### Lean

The Lean project has no model of a pool of nodes, so nothing in this section is formalised. A model would take the heap as a map and the available list as a list of addresses, with the conservation theorem as an invariant of the pair; Section 4 gives the heap.

### Notes and history

The available space list is the oldest method for the memory of a program that uses lists, and the lazy pool avoids the cost of the first linking. The lost node and the dangling pointer are the reason why later systems collect garbage by themselves, with the methods of Section 2.3.5 of Volume 1. A program in a language with such a collector cannot make a dangling pointer, and it pays with the time of the collector.
