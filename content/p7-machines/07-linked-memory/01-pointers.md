---
title: Pointers and nodes
follows: "2.1"
sources: [Knu97]
reads_with: []
requires: [P1, P7.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Pointers and nodes

### Statement

A machine word holds a number, and a program may read that number as a quantity or as the address of another word. The second reading is the origin of every linked structure, and it needs a precise vocabulary: the pointer, the null pointer, the node and the list. A program that follows links may never stop, so the question that matters most is what a chain of links can look like in a finite memory; the answer is Theorem P7.7.12. A pointer must be a number that a program can test, so that it can tell a link that leads somewhere from one that ends the chain.

**Definition P7.7.1 (memory and pointer).** A *memory* of this chapter is a map $M$ from the addresses $1, 2, \dots, m$ to integers. The number $0$ is not an address. A *pointer* is an integer $p$ with $0 \le p \le m$. If $p \ge 1$ the pointer *points to* the word $M[p]$. The pointer $0$ is the *null pointer*, written $\Lambda$, and it points to no word. A program must never read or write $M[\Lambda]$.

**Example P7.7.2.** Let $m = 40$ and $M[12] = 3$. The pointer $12$ points to the word that holds $3$. The integer $3$, read as a pointer, points to $M[3]$. The pointer $\Lambda = 0$ points to nothing, so a program must test a pointer against $\Lambda$ before it reads through it.

**Example P7.7.3.** MIX has $m = 4000$ words, and an address fits in the two low bytes of a word, so an index register holds a pointer. The instruction `LD1 5,2` reads the word at the address $5 + \text{rI2}$ and puts its two low bytes in $\text{rI1}$. If $\text{rI2}$ points to a node, `LD1 5,2` follows a link that is stored $5$ words after the node.

An item needs room beside its link, so words are grouped into nodes.

**Definition P7.7.4 (node).** A *node* of size $k$ is a group of $k$ words at the addresses $a, a+1, \dots, a+k-1$. The address $a$ names the node. A *field* is a word of the node, named by its offset. In this chapter $k = 2$, with the fields $\text{INFO}(a) = M[a]$ and $\text{LINK}(a) = M[a+1]$. The value $\text{LINK}(a)$ is a pointer. A *node address* is the address $a$ of the first word of a node.

**Example P7.7.5.** Take $a = 20$. Then $\text{INFO}(20)$ is the word $M[20]$ and $\text{LINK}(20)$ is the word $M[21]$. If $M[20] = 7$ and $M[21] = 12$, the node at $20$ holds the information $7$ and it links to the node at $12$.

**Example P7.7.6.** A node of size $3$ at $a = 9$ has the words $M[9], M[10], M[11]$. A program may name them $\text{INFO}(9)$, $\text{LLINK}(9)$ and $\text{RLINK}(9)$, as the doubly linked nodes of Section 2 do.

Two nodes that share a word would corrupt each other, and a one-line lemma tests for that.

**Lemma P7.7.7 (overlap).** Two nodes of size $k$ at the addresses $a < b$ share a word if and only if $b - a < k$.

*Proof.* The first node covers $a, \dots, a + k - 1$ and the second covers $b, \dots, b + k - 1$. A common address $c$ has $b \le c \le a + k - 1$. Such a $c$ exists if and only if $b \le a + k - 1$, which is $b - a < k$. $\square$

**Example P7.7.8.** Two nodes of size $2$ at $20$ and $21$ share the word $M[21]$, since $21 - 20 = 1 < 2$. The nodes at $20$ and $22$ share nothing. A pool of nodes of size $k$ that starts at the address $s$ therefore uses the addresses $s, s + k, s + 2k, \dots$ as node addresses, so that no two nodes overlap.

Following links is what a program does with them, and the definition names what that produces.

**Definition P7.7.9 (chain and list).** Let $p_0$ be a pointer. The *chain* from $p_0$ is the sequence $p_0, p_1, p_2, \dots$ with $p_{i+1} = \text{LINK}(p_i)$, which stops at the first $p_i = \Lambda$. A chain that has a stop is a *proper list*. Its *length* is the number $n$ of pointers before the stop, and its *items* are $\text{INFO}(p_0), \dots, \text{INFO}(p_{n-1})$. A proper list of length $0$ is the *empty list*, and its pointer is $\Lambda$.

**Example P7.7.10.** Let the memory have the nodes $(20: 7, 12)$, $(12: 3, 16)$ and $(16: 9, 0)$, written as $(a: \text{INFO}, \text{LINK})$. The chain from $20$ is $20, 12, 16, 0$. It is a proper list of length $3$ with the items $7, 3, 9$.

**Example P7.7.11.** Add the nodes $(30: 1, 32)$, $(32: 2, 34)$ and $(34: 3, 32)$. The chain from $30$ is $30, 32, 34, 32, 34, 32, \dots$ and it never reaches $\Lambda$. It is not a proper list.

The chain from $30$ runs for ever by going round a cycle. In a finite memory that is the only way to run for ever, and a chain that has not stopped within $N$ steps never will.

**Theorem P7.7.12 (the shape of a chain).** Let the memory have $N$ node addresses, and let every non-null $p_i$ of the chain $p_0, p_1, \dots$ be a node address. Then one of two cases holds. (a) Some $p_i$ with $i \le N$ is $\Lambda$. The chain is then a proper list of length at most $N$, and its pointers are distinct. (b) There are indices $i < j \le N$ with $p_i = p_j$. The chain is then periodic from $i$ on, $p_{i+t} = p_{j+t}$ for every $t \ge 0$, and it never reaches $\Lambda$.

The proof rests on two facts: the next pointer depends only on the present one, so a repeated pointer repeats everything after it, and $N+1$ pointers cannot all differ when there are only $N$ node addresses. It goes in three steps.

*Proof.* Step 1, a repeat gives a period. If $p_s = p_t$ with $s < t$, then $p_{s+1} = \text{LINK}(p_s) = \text{LINK}(p_t) = p_{t+1}$, and by induction on $u$, $p_{s+u} = p_{t+u}$ for all $u \ge 0$.

Step 2, no stop within $N$ steps gives case (b). Suppose none of $p_0, \dots, p_N$ is $\Lambda$. These are $N + 1$ values that are node addresses, and there are $N$ node addresses, so two are equal by the pigeonhole principle. This gives $i < j \le N$ with $p_i = p_j$, and by Step 1 the chain is periodic from $i$. The values $p_i, \dots, p_{j-1}$ of the period are non-null, so the chain never reaches $\Lambda$.

Step 3, a stop within $N$ steps gives case (a). Suppose some $p_i$ with $i \le N$ is $\Lambda$, and let $i_0$ be the least such index. If $p_s = p_t$ with $s < t < i_0$, the chain would be periodic from $s$ by Step 1, and $p_{s + (i_0 - t)} = p_{i_0} = \Lambda$ with $s + (i_0 - t) < i_0$, which is false by the choice of $i_0$. So $p_0, \dots, p_{i_0 - 1}$ are distinct node addresses, and there are at most $N$ of them. $\square$

**Example P7.7.13.** In the memory above, $N = 6$ with the node addresses $12, 16, 20, 30, 32, 34$. The chain from $20$ is case (a) with length $3$. The chain from $30$ has $p_1 = 32$ and $p_3 = 32$, so $i = 1$, $j = 3$, and the period is $2$. This is case (b).

**Example P7.7.14.** The chain from $34$ is $34, 32, 34, 32, \dots$ with $p_0 = p_2$, so $i = 0$ and $j = 2$. It is all cycle. The chain from $30$ has a tail of one node, $30$, followed by a cycle of two nodes. The letter $\rho$ has this shape, a path that ends in a loop, and the theorem says that no other shape is possible in a finite memory.

The hypothesis that every non-null $p_i$ is a node address cannot be dropped. Take nodes of size $2$ at $20$ and $22$ only, so $N = 2$, and let $M[20] = 5$, $M[21] = 22$, $M[22] = 21$, $M[23] = 21$. The link of the node at $22$ is the pointer $21$, which points into the middle of the first node and is no node address. The chain from $20$ is $20, 22, 21, 21, \dots$: its first repeat is $p_2 = p_3$, so $j = 3 > N$, and the bound of the theorem fails.

**Corollary P7.7.15 (the test for a proper list).** A chain is a proper list if and only if it reaches $\Lambda$ within $N$ steps.

*Proof.* If the chain has not reached $\Lambda$ after $N$ steps, then $p_0, \dots, p_N$ are all non-null, and by the theorem it is in case (b) and never reaches $\Lambda$. The other direction is case (a). $\square$

The simplest traversal adds up the items, and its invariant is the pattern that later proofs follow.

**Program P7.7.16 (the sum of a list).** Let $\text{HEAD}$ be a word that holds the pointer to a proper list whose items are integers with a sum that fits in a word. The following MIX fragment puts the sum in $\text{TOTAL}$. Register $\text{rI1}$ holds the pointer to the current node, and $\text{rA}$ holds the sum so far.

```
        ENTA  0
        LD1   HEAD
        J1Z   DONE
LOOP    ADD   0,1
        LD1   1,1
        J1NZ  LOOP
DONE    STA   TOTAL
```

The invariant at the label LOOP is: $\text{rI1}$ points to a node of the list, and $\text{rA}$ is the sum of the items before that node. The instruction `ADD 0,1` adds $\text{INFO}(\text{rI1})$. The instruction `LD1 1,1` replaces $\text{rI1}$ by $\text{LINK}(\text{rI1})$, so the invariant holds again for the next node, and the test J1NZ goes back to LOOP if there is one. The loop ends when the link is $\Lambda$, and then $\text{rA}$ is the sum of all items.

The times are those of P7.3: ENTA takes $1u$, LD1 takes $2u$, J1Z takes $1u$, ADD takes $2u$, J1NZ takes $1u$ and STA takes $2u$. A list of $n \ge 1$ nodes takes $1 + 2 + 1 + n(2 + 2 + 1) + 2 = 5n + 6$. The empty list stops at J1Z and takes $1 + 2 + 1 + 2 = 6 = 5 \cdot 0 + 6$, so the formula holds for $n = 0$ also.

**Example P7.7.17.** For the list $20, 12, 16$ with the items $7, 3, 9$: before the loop $\text{rA} = 0$ and $\text{rI1} = 20$. After the first pass $\text{rA} = 7$ and $\text{rI1} = 12$. After the second pass $\text{rA} = 10$ and $\text{rI1} = 16$. After the third pass $\text{rA} = 19$ and $\text{rI1} = 0$, and the program stores $19$. The time is $5 \cdot 3 + 6 = 21u$.

**Example P7.7.18.** For one node with the item $4$, the first pass gives $\text{rA} = 4$ and $\text{rI1} = 0$, and the time is $11u$. The cost is $5u$ per node and $6u$ fixed.

### Examples

**A list in a memory table.** Each row is one node.

| address | INFO | LINK | role |
|---|---|---|---|
| 12 | 3 | 16 | second node of list A |
| 16 | 9 | 0 | last node of list A |
| 20 | 7 | 12 | first node of list A |
| 30 | 1 | 32 | tail of the rho |
| 32 | 2 | 34 | start of the cycle |
| 34 | 3 | 32 | end of the cycle |

The head pointer of list A is $20$. The addresses in memory ($12, 16, 20$) are in a different order from the list ($20, 12, 16$). That separates a list from an array: the next item is given by a stored link, not by the address plus one.

**Two lists that share a node.** Let one list have the chain $20, 12, 16$ and a second list have the chain $40, 12, 16$, where the node at $40$ links to $12$. The two lists share the nodes $12$ and $16$, so a change of $\text{INFO}(12)$ is seen from both lists. This is *sharing*, and later sections avoid it or say when it is allowed.

**The size of a pool.** A pool of $100$ nodes of size $2$ that starts at the address $101$ uses the addresses $101$ to $300$. The node addresses are the $100$ odd numbers $101, 103, \dots, 299$. By the lemma on overlap no two nodes overlap, so $N = 100$ in the theorem on the shape of a chain.

### Exercises

Start with the hand computations, Exercises 1, 2, 4 and 7. Exercises 3, 6 and 9 test the proofs, and Exercise 5 asks whether the bound $N$ can be improved. Exercises 8, 10 and 11 build on the sum program, and Exercise 12 leads further, to finding a cycle when $N$ is not known.

1. [10] Let $M[40] = 5$, $M[41] = 44$, $M[44] = 8$, $M[45] = 0$, with nodes of size $2$. Give the chain from $40$, its length and its items.
2. [10] A node of size $3$ starts at $a$. Give the addresses of its three words. Give all the addresses $b$ such that a node of size $3$ at $b$ overlaps it.
3. [M15] Prove that in a pool of nodes of size $k$ that starts at $s$, the node addresses $s + jk$ for $0 \le j < N$ have no two nodes that overlap.
4. [15] A chain starts at $50$ and has $p_1 = 52$, $p_2 = 54$, $p_3 = 52$. Give $i$, $j$ and the period of the theorem on the shape of a chain. How many different pointers does the chain visit?
5. [M20] Show that the bound $N$ of the theorem is sharp. For each $N \ge 1$ give a memory with $N$ node addresses and a proper list of length $N$. Give also a chain in case (b) with $j = N$.
6. [M20] Let $j$ be the first index for which $p_j$ equals an earlier pointer $p_i$. Prove that $p_0, \dots, p_{j-1}$ are distinct, and give the length of the tail and the length of the cycle in terms of $i$ and $j$.
7. [15] Give the time of the sum program for a list of $n = 0, 1, 10, 100$ nodes.
8. [20] Change the sum program so that it also counts the nodes and puts the count in $\text{rI2}$. Give the new time.
9. [M20] Prove the invariant of the sum program by induction on the number of passes.
10. [20] Write a MIX fragment that finds the last node of a non-empty proper list and leaves its address in $\text{rI1}$. Give its time for $n$ nodes.
11. [M25] A list of $n$ nodes of size $2$ is traversed. Prove that the loop of the sum program makes $2n$ reads of memory, and that a sum over an array of the same $n$ items needs $n$ reads. Say what a list gains in return.
12. [M25] A program detects a cycle without knowing $N$. It keeps two pointers. The slow one moves one link at a time and the fast one moves two links. Show that in case (b) the two meet after at most $j$ moves of the slow pointer, and that they never meet in a proper list.

### Lean

The Lean model of MIX has the registers, the memory and the timing that the sum program needs, but the project has no pointers, nodes or chains, so nothing in this section is formalised. A model would take the memory as a function from the natural numbers to the integers and the chain as a recursive function with a bound on the number of steps; the pigeonhole principle on $N + 1$ values would then give the theorem on the shape of a chain.

### Notes and history

The idea of an address as a datum came with the machines that stored their program and their data in one memory, and lists of nodes joined by links go back to the early work on list processing in the middle of the 1950s. A chain in a finite memory has the shape of the Greek letter rho, a tail that leads into a cycle. Volume 2 uses this shape for cycle detection in random number generators.
