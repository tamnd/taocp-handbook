---
title: Lists
follows: "2.2.3"
sources: [Knu97]
reads_with: []
requires: [P1, P7.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Lists

### Statement

A list is a chain that ends at the null pointer, and an item can be inserted or removed by changing a few links, with no item moved. Each operation must leave a list of the same form that visits every item once, and the order of the assignments decides whether it does. The singly linked list has one link in each node, the circular list has a last node that links back to the first, and the doubly linked list has two links, one in each direction; for each form the insertion and the deletion are proved to keep the form. The nodes come from the pool of Section 3; here, a *fresh node* is a node that is in no list.

**Definition P7.7.19 (singly linked list).** A *singly linked list* is a proper list in the sense of Section 1, with a variable $\text{head}$ that holds its first pointer. Its picture for the items $7, 3, 9$ is

```
head -> [7|*]-> [3|*]-> [9|Λ]
```

where $[x|*]$ is a node with $\text{INFO} = x$ and the arrow is the link.

**Example P7.7.20.** The memory of Section 1 with $\text{head} = 20$ is a singly linked list with the items $7, 3, 9$ and the nodes $20, 12, 16$.

**Example P7.7.21.** The empty list has $\text{head} = \Lambda$. A list of one node has a node whose link is $\Lambda$.

The first operation is insertion after a given node. It has to do two things, point the new node at the rest of the list and point the old node at the new one, and the order of the two matters.

**Algorithm P7.7.22 (insert after).** Input: a node $p$ of a singly linked list, a fresh node $q$ and an item $x$. Output: the list with $x$ inserted after $p$.

```
INFO(q) <- x
LINK(q) <- LINK(p)
LINK(p) <- q
```

The second line copies the old link of $p$ before the third line overwrites it. With the two lines exchanged, the old link of $p$ is lost, and $\text{LINK}(q) = q$ would make a cycle of one node.

**Theorem P7.7.23 (insertion is correct).** Let the list have the nodes $a_1, \dots, a_n$ with the items $x_1, \dots, x_n$, and let $p = a_i$ with $1 \le i \le n$. After the algorithm the list from $\text{head}$ is a proper list with the nodes $a_1, \dots, a_i, q, a_{i+1}, \dots, a_n$ and the items $x_1, \dots, x_i, x, x_{i+1}, \dots, x_n$. The algorithm makes $1$ read and $3$ writes, and its cost does not depend on $n$.

*Proof.* The idea is to finish the fresh node while nothing points to it, and then connect it with one assignment. Before the algorithm, $\text{LINK}(a_i) = a_{i+1}$ (or $\Lambda$ if $i = n$). The first two lines write only the fresh node $q$, which no chain reaches, so they change no chain; after the second line $\text{LINK}(q) = a_{i+1}$. The third line sets $\text{LINK}(a_i) = q$, and no other link changes. So the chain from $\text{head}$ goes through $a_1, \dots, a_i$ as before, then $q$, then $\text{LINK}(q) = a_{i+1}$ and on as before, to $\Lambda$. The node $q$ is not in the old list, so the nodes are distinct. The one read is the $\text{LINK}(p)$ of the second line, and the three writes are one for each line, the first of them to the $\text{INFO}$ of the fresh node. $\square$

**Example P7.7.24.** Start from the list $20, 12, 16$ with the items $7, 3, 9$. Let $q = 24$ and $x = 5$, and insert after $p = 20$. Line 1 gives $\text{INFO}(24) = 5$. Line 2 gives $\text{LINK}(24) = \text{LINK}(20) = 12$. Line 3 gives $\text{LINK}(20) = 24$. The chain from $20$ is $20, 24, 12, 16$ with the items $7, 5, 3, 9$.

**Example P7.7.25.** Insert after the last node $p = 16$ with $q = 26$ and $x = 8$. Line 2 gives $\text{LINK}(26) = \Lambda$, and line 3 gives $\text{LINK}(16) = 26$. The chain is $20, 12, 16, 26$ with the items $7, 3, 9, 8$. To insert *before* the first node, the program changes $\text{head}$ instead: $\text{LINK}(q) \leftarrow \text{head}$ and $\text{head} \leftarrow q$.

A singly linked node knows only its successor, so the node that can be deleted is the one after a given node. One assignment suffices, and the node removed must be remembered if the program wants to use it again.

**Algorithm P7.7.26 (delete after).** Input: a node $p$ of a singly linked list that has a successor. Output: the list without the successor $r = \text{LINK}(p)$, and the node $r$, free to use again.

```
r <- LINK(p)
LINK(p) <- LINK(r)
```

**Theorem P7.7.27 (deletion is correct).** Let the list have the nodes $a_1, \dots, a_n$, and let $p = a_i$ with $1 \le i < n$. After the algorithm the list has the nodes $a_1, \dots, a_i, a_{i+2}, \dots, a_n$, and $r = a_{i+1}$ is in no chain from $\text{head}$. The cost is $2$ reads and $1$ write.

*Proof.* One assignment makes $a_i$ skip $a_{i+1}$. The first line gives $r = a_{i+1}$, and $\text{LINK}(r) = a_{i+2}$ (or $\Lambda$). The second line sets $\text{LINK}(a_i) = a_{i+2}$. The chain from $\text{head}$ now goes from $a_i$ to $a_{i+2}$, so $a_{i+1}$ is skipped. No other link changed. The node $a_{i+1}$ can still be reached from outside only if some other list shares it, so the claim assumes a list with no sharing, in the sense of Section 1. $\square$

**Example P7.7.28.** From the list $20, 24, 12, 16$ of the last example, delete after $p = 20$. Then $r = 24$ and $\text{LINK}(20) \leftarrow \text{LINK}(24) = 12$. The chain is $20, 12, 16$ again, and $24$ is free.

**Example P7.7.29.** A program cannot delete the node $p$ itself from a singly linked list when it knows only $p$, because the node before $p$ holds the link to it. It must find that node by a walk from $\text{head}$, which costs $i - 1$ steps for the node $a_i$. The doubly linked list below removes this cost.

Reversal is the next test of the order of assignments, since it rewrites every link, and each old link must be read before it is overwritten.

**Algorithm P7.7.30 (reversal).** Input: a proper singly linked list. Output: the same nodes with each link turned around, so that $\text{head}$ points to the old last node.

```
r <- Λ ;  p <- head
while p != Λ do
    q <- LINK(p)        // the rest of the list
    LINK(p) <- r        // turn this link around
    r <- p ;  p <- q
head <- r
```

**Theorem P7.7.31 (reversal is correct).** Let the input have the nodes $a_1, \dots, a_n$. After $k$ passes, with $0 \le k \le n$, the pointer $r$ heads the proper list $a_k, a_{k-1}, \dots, a_1$ and $p$ heads the list $a_{k+1}, \dots, a_n$ (so $p = \Lambda$ if $k = n$). The algorithm stops after $n$ passes with $\text{head} = a_n$ and the list $a_n, \dots, a_1$. It makes $2n$ accesses to memory, one read and one write for each node.

*Proof.* The claim is a loop invariant, and the proof is an induction on $k$: at every moment the list splits into a reversed part and a part still to do. For $k = 0$ it says $r = \Lambda$ (the empty list) and $p = a_1$, which is the start. Suppose it holds for a $k < n$. Then $p = a_{k+1}$, so $q = \text{LINK}(a_{k+1}) = a_{k+2}$ (or $\Lambda$). The write $\text{LINK}(a_{k+1}) \leftarrow r$ makes $a_{k+1}$ point to $a_k$ (or $\Lambda$ if $k = 0$), so the list from $a_{k+1}$ is now $a_{k+1}, a_k, \dots, a_1$. Then $r \leftarrow a_{k+1}$ and $p \leftarrow a_{k+2}$, and the invariant holds for $k + 1$. The loop stops when $p = \Lambda$, which is $k = n$. The measure $n - k$ falls by $1$ in each pass, so the loop does stop. $\square$

**Example P7.7.32.** Take the list at $10, 14, 18, 22$ with the items $5, 6, 7, 8$.

| pass $k$ | $p$ | $r$ | $q$ | links after the pass |
|---|---|---|---|---|
| 0 | 10 | $\Lambda$ | | $10 \to 14 \to 18 \to 22 \to \Lambda$ |
| 1 | 14 | 10 | 14 | $10 \to \Lambda$ |
| 2 | 18 | 14 | 18 | $14 \to 10$ |
| 3 | 22 | 18 | 22 | $18 \to 14$ |
| 4 | $\Lambda$ | 22 | $\Lambda$ | $22 \to 18$ |

The final head is $22$ and the chain is $22, 18, 14, 10$ with the items $8, 7, 6, 5$. The memory has $M[11] = 0$, $M[15] = 10$, $M[19] = 14$ and $M[23] = 18$.

**Example P7.7.33.** For $n = 1$ one pass turns $\text{LINK}(a_1)$ from $\Lambda$ to $\Lambda$ and the list does not change. For $n = 0$ no pass runs and $\text{head} = \Lambda$ stays.

With a singly linked list, reaching the last node costs a walk. A circular list removes that cost: the last node links back to the first, so one pointer to the last node reaches both ends.

**Definition P7.7.34 (circular list).** A *circular list* with the nodes $a_1, \dots, a_n$ ($n \ge 1$) has $\text{LINK}(a_i) = a_{i+1}$ for $i < n$ and $\text{LINK}(a_n) = a_1$. It is kept by the pointer $t = a_n$ to its *last* node. The first node is $\text{LINK}(t)$. The empty circular list has $t = \Lambda$.

```
t -> [a_n] -> [a_1] -> [a_2] -> ... -> [a_n]   (back to the start)
```

**Example P7.7.35.** The circular list of the items $4, 5, 6$ on the nodes $30, 32, 34$ has $\text{LINK}(30) = 32$, $\text{LINK}(32) = 34$, $\text{LINK}(34) = 30$ and $t = 34$. The first node is $\text{LINK}(34) = 30$.

**Example P7.7.36.** A circular list of one node has $\text{LINK}(a) = a$ and $t = a$.

Insertion at the front is the same two assignments as insertion after $t$, and insertion at the back differs from it only in moving $t$. Joining two circular lists takes four assignments and no walk.

**Algorithm P7.7.37 (circular insertion and splice).** To insert a fresh node $q$ at the *front* of the circular list with the last node $t \ne \Lambda$:

```
LINK(q) <- LINK(t)
LINK(t) <- q
```

To insert at the *back*, do the same and then set $t \leftarrow q$. If $t = \Lambda$ the list is empty, and the program sets $\text{LINK}(q) \leftarrow q$ and $t \leftarrow q$.

To join two non-empty circular lists with the last nodes $t_1$ and $t_2$:

```
u <- LINK(t1)
LINK(t1) <- LINK(t2)
LINK(t2) <- u
t <- t2
```

**Theorem P7.7.38 (the splice).** Let the first circular list have the nodes $a_1, \dots, a_n$ with $t_1 = a_n$ and the second have $b_1, \dots, b_m$ with $t_2 = b_m$. After the splice, with $t = t_2$, the circular list with the last node $t$ has the nodes $a_1, \dots, a_n, b_1, \dots, b_m$ in this order.

*Proof.* The exchange cuts both cycles open and ties them together the other way. Before the splice, $\text{LINK}(a_n) = a_1$ and $\text{LINK}(b_m) = b_1$. After the first line $u = a_1$. The second line makes $\text{LINK}(a_n) = b_1$. The third line makes $\text{LINK}(b_m) = a_1$. The other links did not change. From $a_1$ the chain goes $a_1, \dots, a_n$, then $b_1, \dots, b_m$, then $a_1$. This is a circular list with the last node $b_m = t_2$. The splice makes $2$ reads ($\text{LINK}(t_1)$ and $\text{LINK}(t_2)$) and $2$ writes, and it does not depend on $n$ or $m$. $\square$

**Example P7.7.39.** Let the first list be $30 \to 32 \to 34 \to 30$ with $t_1 = 34$ and the second be $40 \to 42 \to 40$ with $t_2 = 42$. Then $u = 30$, $\text{LINK}(34) \leftarrow \text{LINK}(42) = 40$ and $\text{LINK}(42) \leftarrow 30$. The new cycle is $30, 32, 34, 40, 42, 30$ with $t = 42$.

**Example P7.7.40.** The splice of a list with itself does nothing useful. Take $t_1 = t_2 = 34$: $u = 30$, then $\text{LINK}(34) \leftarrow \text{LINK}(34) = 30$, then $\text{LINK}(34) \leftarrow u = 30$, and no link changed. The theorem needs two lists with no node in common.

Deleting a node $x$ from a singly linked list needs the node before $x$; if each node also links to its predecessor, $x$ alone suffices. A header node keeps the ends of the list from being special cases. The price of the second link is a new rule to keep, the double link law, which every operation must respect.

**Definition P7.7.41 (doubly linked list).** A *doubly linked list* has nodes with two links, $\text{LLINK}$ and $\text{RLINK}$. A *header node* $h$ is a node without an item. The list with the nodes $a_1, \dots, a_n$ and the header $h$ is *circular and doubly linked* if $\text{RLINK}(h) = a_1$, $\text{RLINK}(a_i) = a_{i+1}$, $\text{RLINK}(a_n) = h$ and $\text{LLINK}$ is the reverse: $\text{LLINK}(h) = a_n$, $\text{LLINK}(a_{i+1}) = a_i$, $\text{LLINK}(a_1) = h$. The *double link law* is: for every node $x$ of the list, $\text{LLINK}(\text{RLINK}(x)) = x$ and $\text{RLINK}(\text{LLINK}(x)) = x$. The empty list has $\text{RLINK}(h) = \text{LLINK}(h) = h$.

```
h <-> [a_1] <-> [a_2] <-> ... <-> [a_n] <-> h
```

**Example P7.7.42.** Let $h = 50$ and the items be $1, 2$ on the nodes $52, 54$. Then $\text{RLINK}(50) = 52$, $\text{RLINK}(52) = 54$, $\text{RLINK}(54) = 50$, $\text{LLINK}(50) = 54$, $\text{LLINK}(54) = 52$, $\text{LLINK}(52) = 50$. Check: $\text{LLINK}(\text{RLINK}(52)) = \text{LLINK}(54) = 52$.

**Example P7.7.43.** The empty list has $\text{RLINK}(50) = \text{LLINK}(50) = 50$, and the law holds for the node $50$.

A program with two links may update one and forget the other, so the four writes of an insertion and the two of a deletion must leave the law true.

**Algorithm P7.7.44 (doubly linked insertion and deletion).** To insert a fresh node $q$ to the right of the node $p$ of the list (the header counts as a node):

```
LLINK(q) <- p
RLINK(q) <- RLINK(p)
LLINK(RLINK(p)) <- q
RLINK(p) <- q
```

To delete a node $x$ of the list ($x$ is not the header):

```
RLINK(LLINK(x)) <- RLINK(x)
LLINK(RLINK(x)) <- LLINK(x)
```

**Theorem P7.7.45 (the double link law is kept).** If the list obeys the double link law and $p$ is a node of it, the insertion gives a list that obeys the law, with $q$ the right neighbour of $p$. If $x$ is a node other than the header, the deletion gives a list that obeys the law and does not contain $x$. Each costs a number of accesses that does not depend on $n$: $4$ writes and at most $2$ reads for the insertion, and $2$ writes and at most $4$ reads for the deletion.

*Proof.* The proof names the neighbours involved and checks the law at each node whose link changed. For the insertion let $s = \text{RLINK}(p)$ before the operation. The first two lines make $\text{LLINK}(q) = p$ and $\text{RLINK}(q) = s$. Line 3 sets $\text{LLINK}(s) = q$, and line 4 sets $\text{RLINK}(p) = q$. Line 3 must come before line 4, since it needs $\text{RLINK}(p) = s$. Now $\text{RLINK}(p) = q$ and $\text{LLINK}(q) = p$, and $\text{RLINK}(q) = s$ and $\text{LLINK}(s) = q$. The other nodes are untouched, and for them the law held and still holds, since neither of their links changed, and the neighbours that they point to point back as before. If $s = p$ (a list of the header only, with $p = h$), the lines 3 and 4 both write to $h$: $\text{LLINK}(h) = q$ and $\text{RLINK}(h) = q$, and the law holds for $h$ and $q$.

For the deletion let $l = \text{LLINK}(x)$ and $r = \text{RLINK}(x)$. By the law, $\text{RLINK}(l) = x$ and $\text{LLINK}(r) = x$. The two lines set $\text{RLINK}(l) = r$ and $\text{LLINK}(r) = l$. Now $l$ and $r$ point to each other. If $l = r$ the node $x$ was the only item, and both are the header with $\text{RLINK}(h) = \text{LLINK}(h) = h$. No node points to $x$ any more. $\square$

**Example P7.7.46.** Take $h = 50$ with the nodes $52, 54$ above and insert $q = 56$ to the right of $p = 52$. Then $\text{LLINK}(56) = 52$, $\text{RLINK}(56) = 54$, $\text{LLINK}(54) = 56$, $\text{RLINK}(52) = 56$. The list is $52, 56, 54$, and from the left, $54 \to 56 \to 52$.

**Example P7.7.47.** Delete $x = 56$ from this list: $\text{RLINK}(\text{LLINK}(56)) = \text{RLINK}(52) \leftarrow \text{RLINK}(56) = 54$ and $\text{LLINK}(54) \leftarrow \text{LLINK}(56) = 52$. The list is $52, 54$ again. Only $x$ was needed, not the list head, so the deletion costs the same for each position.

### Examples

The examples below show two failures that the order of assignments excludes, the cost of the reversal, and a use of the circular list.

**Insertion and the order of lines.** Let $p = 20$ in the list $20, 12, 16$ and apply the insertion with the two lines exchanged: $\text{LINK}(20) \leftarrow q = 24$ first and then $\text{LINK}(24) \leftarrow \text{LINK}(20)$. The second copy reads the new value, so $\text{LINK}(24) = 24$. The node $24$ is a cycle of one, and the nodes $12$ and $16$ are lost, since no pointer reaches them.

**Reversal without the saved link.** If the loop wrote $\text{LINK}(p) \leftarrow r$ before saving the old link in $q$, the first pass on the list $10, 14, 18, 22$ would set $\text{LINK}(10) = \Lambda$, and no pointer would hold $14$ any more: three nodes lost.

**Reversal in place and the cost.** The reversal of $n = 1000$ nodes takes $2000$ accesses and needs no fresh node, because the old link of a node is not needed once the loop has read it.

**A queue on a circular list.** A queue puts items at the back and takes them from the front. With the pointer $t$ to the last node, the back insertion takes $1$ read and $2$ writes, and the front removal (delete after $t$, for $n \ge 2$) takes $2$ reads and $1$ write. Both costs are independent of the length. A queue on a singly linked list with a pointer to the first node only needs a walk of $n$ steps for the back insertion.

### Exercises

Start with the hand runs, Exercises 1, 4, 7, 11 and 18. Exercises 3, 5, 6 and 8 test the proofs for the singly linked and circular lists, Exercises 12 to 14 test the double link law at the empty list and the header, and Exercises 2 and 10 treat the ends. Exercises 9 and 15 compare costs, and Exercises 16 and 17 lead further.

1. [10] Draw the list $20, 24, 12, 16$ after the insertion of the example above, with the addresses.
2. [15] The insertion algorithm runs on an empty list with $\text{head} = \Lambda$. Which lines must change? Write the version that inserts at the front.
3. [M20] Prove that the algorithm that deletes after $p$ leaves the node $r$ with its old link, so that a program that still holds $r$ may read $\text{LINK}(r)$ but the node is in no chain from $\text{head}$.
4. [15] Run the reversal on the list $60, 62, 64$ with the items $1, 2, 3$. Give the table of $p$, $r$, $q$ and the final memory.
5. [M20] Prove that reversing twice gives the original list.
6. [M25] Prove by induction that after $k$ passes of the reversal the nodes $a_{k+2}, \dots, a_n$ have the links that they had at the start, and that the node $a_{k+1}$ has not been written.
7. [15] Give the first node and the last node of the circular list with $t = 34$, nodes $30, 32, 34$, after the front insertion of $q = 36$, and after the back insertion of $q = 36$.
8. [M20] Prove that after a back insertion in a circular list the pointer $t$ is the new last node and the old first node is still $\text{LINK}(t)$.
9. [M20] The splice of two circular lists makes the new list in $3$ steps. How many steps does the same join take for two singly linked lists with only the head pointer?
10. [20] Write the algorithm that removes the first node of a circular list with the last node $t$, in the cases $n = 1$ and $n \ge 2$.
11. [15] In the double list with $h = 50$ and the nodes $52, 54$, insert $q = 56$ to the right of $h$. Give the eight links of the new list.
12. [M25] Prove that the insertion of the double list keeps the law when it runs on $p = h$ in the empty list.
13. [M25] Write the insertion to the left of $p$ with four lines, and prove that it keeps the law. Show that it is the insertion to the right of $\text{LLINK}(p)$.
14. [20] The deletion algorithm runs on the header $x = h$ of a non-empty list. Show what it does to the double link law.
15. [M20] Count the accesses of the double list insertion and deletion, and compare them with those of the singly linked list when the position is given by a node.
16. [M25] Prove that the reversal of a doubly linked circular list needs only the exchange of $\text{LLINK}$ and $\text{RLINK}$ in each node, and give the cost in accesses.
17. [M25] The two links of a node can be stored as one word $\text{LLINK} \oplus \text{RLINK}$ with the exclusive or of the bits. Show that a program that knows the address of one neighbour of a node can find the other, and that a single pointer to a node is not enough to walk.
18. [20] A queue is kept in a circular list with the last pointer $t$. Show the state after the operations put 3, put 4, get, put 5, with the nodes $70, 72, 74$ and the items.

### Lean

The Lean project has no model of linked lists, so nothing in this section is formalised. A model would describe the nodes of a list by a list of addresses and a write to memory by changing a function at one point; Section 4 gives such a memory model on paper.

### Notes and history

The singly linked list with a head pointer is the oldest structure of the family. Keeping a pointer to the last node of a circular list makes both ends cheap. The doubly linked list with a header is the form of the lists in many systems of library code. The exclusive or of two links, stored in one word, saves memory on small machines, at a cost in clarity that the exercise shows.
