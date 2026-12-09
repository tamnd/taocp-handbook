---
title: The model of a heap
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
## The model of a heap

### Statement

Sections 1 to 3 argued about lists with pictures and with chains of pointers. A picture cannot say what it means that a memory *contains* a list, and it cannot say when an operation on one list leaves another list alone. The second question is the *frame* property, which every proof about a program with pointers has to answer. This section gives a model in which both questions become statements about a function.

The model needs a memory in which a node is either present or absent, so that an operation can be said to add or remove one, and in which a list is a statement about the nodes present.

**Definition P7.7.65 (heap).** A *heap* is a finite partial map $h$ from addresses to nodes. A node is a pair $(x, l)$ of an item $x$ and a pointer $l$. The *domain* $\text{dom}(h)$ is the finite set of the addresses at which $h$ is defined, and it never contains $\Lambda$. For $a \in \text{dom}(h)$ write $\text{INFO}_h(a) = x$ and $\text{LINK}_h(a) = l$ if $h(a) = (x, l)$. Two updates are used. The *link update* $h[a.\text{link} := q]$ is the heap that is equal to $h$ except that $\text{LINK}(a) = q$, and it needs $a \in \text{dom}(h)$. The *extension* $h[q \mapsto (x, l)]$ is the heap with one more node at $q$, and it needs $q \notin \text{dom}(h)$.

**Example P7.7.66.** Let $h$ have the domain $\{20, 12, 16, 40, 44\}$ with $h(20) = (7, 12)$, $h(12) = (3, 16)$, $h(16) = (9, 0)$, $h(40) = (1, 44)$, $h(44) = (2, 0)$. Then $\text{INFO}_h(12) = 3$ and $\text{LINK}_h(12) = 16$. The link update $h[12.\text{link} := 24]$ is defined, and it changes $h(12)$ to $(3, 24)$.

**Example P7.7.67.** The memory $M$ with the node addresses $D$ gives the heap $h_M$ with $\text{dom}(h_M) = D$ and $h_M(a) = (M[a], M[a+1])$. The six rows of the memory table of Section 1 give a heap with six addresses. A write to a word $M[a+1]$ is a link update of $h_M$, and a write to $M[a]$ changes the item.

With a heap in hand, the statement that a pointer heads a list of given items can be written as a formula, and the formula records which nodes the list uses.

**Definition P7.7.68 (list in a heap).** Let $p$ be a pointer, $x_1, \dots, x_n$ items ($n \ge 0$) and $h$ a heap. The statement $\text{list}(p, [x_1, \dots, x_n], h)$ holds if there are *distinct* addresses $a_1, \dots, a_n$ in $\text{dom}(h)$ such that $p = a_1$ (and $p = \Lambda$ if $n = 0$), $\text{INFO}_h(a_i) = x_i$, $\text{LINK}_h(a_i) = a_{i+1}$ for $i < n$ and $\text{LINK}_h(a_n) = \Lambda$. The set $F = \{a_1, \dots, a_n\}$ is the *footprint* of the list.

**Example P7.7.69.** In the heap above, $\text{list}(20, [7, 3, 9], h)$ holds with the footprint $\{20, 12, 16\}$. Also $\text{list}(40, [1, 2], h)$ holds with the footprint $\{40, 44\}$. And $\text{list}(\Lambda, [\,], h)$ holds with the empty footprint.

**Example P7.7.70.** The statement $\text{list}(20, [7, 3], h)$ does not hold, since the chain does not stop at $\Lambda$ after $12$. The statement $\text{list}(12, [3, 9], h)$ holds, with the footprint $\{12, 16\}$: a list may be a tail of a longer one.

Before anything is proved about operations, the formula must say the same thing each time it is read, and it does.

**Theorem P7.7.71 (a pointer determines its list).** If $\text{list}(p, xs, h)$ and $\text{list}(p, ys, h)$ hold, then $xs = ys$ and the two footprints are equal.

*Proof.* The idea is that the links of $h$ leave no choice, so an induction on the length of $xs$ can compare the two lists node by node. If $xs$ is empty, then $p = \Lambda$, and $ys$ is empty too, since $p = a_1$ would be an address for a nonempty list. If $xs$ is not empty, then $p = a_1 \ne \Lambda$, so $ys$ is not empty and $p = b_1$ for the addresses $b_i$ of the second statement. The item $x_1 = \text{INFO}_h(p) = y_1$. The rest of the list is $\text{list}(\text{LINK}_h(p), [x_2, \dots], h)$ and $\text{list}(\text{LINK}_h(p), [y_2, \dots], h)$, with the footprints without $a_1 = b_1 = p$. By the hypothesis of the induction the two rests are equal, with the same footprints. $\square$

**Example P7.7.72.** The statement $\text{list}(20, [7, 3, 9], h)$ holds, and no other list of items $ys$ satisfies $\text{list}(20, ys, h)$. If a program reads the list from the head $20$, the answer is the same each time.

A program changes the heap as it runs, so the next question is which changes a list survives. The answer is every change outside its footprint.

**Theorem P7.7.73 (frame property of a list).** If $\text{list}(p, xs, h)$ holds with the footprint $F$ and $h'$ is a heap with $F \subseteq \text{dom}(h')$ and $h'(a) = h(a)$ for each $a \in F$, then $\text{list}(p, xs, h')$ holds with the same footprint.

*Proof.* The idea is that a statement about a list reads the heap only on its footprint. The definition of $\text{list}$ mentions $h$ only through $\text{INFO}_h(a_i)$ and $\text{LINK}_h(a_i)$ for the $a_i$ in $F$ and through $a_i \in \text{dom}(h)$. All of these are the same in $h'$. $\square$

**Example P7.7.74.** Let $h'$ be $h$ with the node $44$ changed to $(2, 16)$ and the node $12$ left as it was. The footprint of the list at $20$ is $\{20, 12, 16\}$ and $h'$ agrees with $h$ there. So $\text{list}(20, [7, 3, 9], h')$ holds. The list at $40$ has the footprint $\{40, 44\}$ and $h'$ changed the node $44$, so the list at $40$ is $\text{list}(40, [1, 2], h')$ no longer: its chain goes on to $16$.

By the frame property, two lists on disjoint sets of nodes can be changed independently. The definition below gives that situation a name, and the examples after it show what happens when it fails.

**Definition P7.7.75 (separation).** Two lists $\text{list}(p, xs, h)$ and $\text{list}(r, ys, h)$ with the footprints $F$ and $G$ are *separated* if $F \cap G = \emptyset$.

**Example P7.7.76.** The lists at $20$ and $40$ in $h$ are separated: $\{20, 12, 16\} \cap \{40, 44\} = \emptyset$.

**Example P7.7.77.** The lists at $20$ and at $12$ are not separated, since the footprints $\{20, 12, 16\}$ and $\{12, 16\}$ share $12$ and $16$. They share a tail.

**Theorem P7.7.78 (shared nodes mean a shared tail).** If $\text{list}(p, xs, h)$ and $\text{list}(r, ys, h)$ have a common node $a$ in their footprints, then the chains from $p$ and from $r$ both pass through $a$ and are the same from $a$ on, so the two lists end in the same tail.

*Proof.* The idea is again that the links of $h$ leave no choice. The chain of a list from $a$ is given by the links of $h$ only: $a, \text{LINK}_h(a), \dots$ up to $\Lambda$. Both chains contain $a$, and from $a$ on each is this one chain. So the tails are the same, and so are their items. $\square$

**Example P7.7.79.** The lists at $20$ and $40$ of the second example of Section 1 share the nodes $12$ and $16$. In the heap this is $h(40) = (1, 12)$ with the chains $40, 12, 16$ and $20, 12, 16$. The common tail is $12, 16$ with the items $3, 9$.

The insertion of Section 2 can now be proved in the model, together with what it leaves untouched.

**Theorem P7.7.80 (insertion is correct in the heap).** Let $\text{list}(p, [x_1, \dots, x_n], h)$ hold with the addresses $a_1, \dots, a_n$ and the footprint $F$. Let $1 \le i \le n$, let $q \notin \text{dom}(h)$, $q \ne \Lambda$, and let $x$ be an item. Let $l = \text{LINK}_h(a_i)$ and

$$h' = \bigl(h[q \mapsto (x, l)]\bigr)[a_i.\text{link} := q].$$

Then (a) $\text{list}(p, [x_1, \dots, x_i, x, x_{i+1}, \dots, x_n], h')$ holds with the footprint $F \cup \{q\}$. (b) If $\text{list}(r, ys, h)$ is a list with a footprint $G$ with $G \cap F = \emptyset$, then $\text{list}(r, ys, h')$ holds. (c) The heaps $h$ and $h'$ differ only at the two addresses $q$ and $a_i$.

*Proof.* The three parts are proved in the order (c), (a), (b): part (c) is immediate, part (a) checks the definition of $\text{list}$ address by address, and part (b) follows from (c) and the frame property.

(c) The extension changes the heap at $q$ only, and the link update changes it at $a_i$ only, which is in $\text{dom}(h)$.

(a) Take the sequence $a_1, \dots, a_i, q, a_{i+1}, \dots, a_n$. Its addresses are distinct, since the $a_j$ are distinct and $q \notin \text{dom}(h)$, while each $a_j \in \text{dom}(h)$. All are in $\text{dom}(h')$. The links in $h'$: for $j \ne i$ the node $a_j$ is not changed, so $\text{LINK}_{h'}(a_j) = a_{j+1}$ (or $\Lambda$ for $j = n$). For $j = i$ the link is $q$, which is the next address in the new sequence. For $q$ the link is $l$, which is $a_{i+1}$ if $i < n$ and $\Lambda$ if $i = n$, which is the next address in the new sequence. The items: $\text{INFO}_{h'}(q) = x$ and the others are unchanged. So the definition is met.

(b) The heap $h'$ differs from $h$ only at $q$ and $a_i$. Neither is in $G$: $q \notin \text{dom}(h) \supseteq G$ and $a_i \in F$ with $F \cap G = \emptyset$. So $h'$ agrees with $h$ on $G$, and the frame property gives the claim. $\square$

**Example P7.7.81.** Take the heap $h$ above, $p = 20$, $i = 2$ (the node $a_2 = 12$), $q = 24$ and $x = 5$. Then $l = 16$ and $h'$ has $h'(24) = (5, 16)$ and $h'(12) = (3, 24)$. The list at $20$ is $20, 12, 24, 16$ with the items $[7, 3, 5, 9]$ and the footprint $\{20, 12, 24, 16\}$. The list at $40$ is unchanged, as the heap has the same nodes $40$ and $44$.

**Example P7.7.82.** Take $i = n = 3$, $a_3 = 16$, $q = 26$, $x = 8$. Then $l = \Lambda$, $h'(26) = (8, 0)$ and $h'(16) = (9, 26)$. The list is $[7, 3, 9, 8]$ on the nodes $20, 12, 16, 26$.

Deletion is proved in the same way, with one link update and no extension.

**Theorem P7.7.83 (deletion is correct in the heap).** Let $\text{list}(p, [x_1, \dots, x_n], h)$ hold with the addresses $a_1, \dots, a_n$, and let $1 \le i < n$. Let $h' = h[a_i.\text{link} := \text{LINK}_h(a_{i+1})]$. Then $\text{list}(p, [x_1, \dots, x_i, x_{i+2}, \dots, x_n], h')$ holds with the footprint $F \setminus \{a_{i+1}\}$, and a list that is separated from the first one is not changed.

*Proof.* The idea is that one link update lets $a_i$ skip $a_{i+1}$ and touches nothing else. The sequence $a_1, \dots, a_i, a_{i+2}, \dots, a_n$ has distinct addresses in $\text{dom}(h')$. In $h'$ the link of $a_i$ is $\text{LINK}_h(a_{i+1}) = a_{i+2}$ (or $\Lambda$), and the other links and items are the same. So the definition is met. The heap $h'$ differs from $h$ only at $a_i \in F$, so the frame property gives the second claim. $\square$

**Example P7.7.84.** In the heap $h'$ of the last insertion, delete after $a_2 = 12$, whose successor is $24$. Then $\text{LINK}_{h'}(24) = 16$, and the new link of $12$ is $16$. The list at $20$ is $[7, 3, 9]$ again, with the footprint $\{20, 12, 16\}$. The node $24$ is still in $\text{dom}(h')$ with its old content, and a program that frees it removes $24$ from the domain.

**Example P7.7.85.** The hypotheses of the theorem on insertion are needed. An insertion in which the new node $q$ is already on the list breaks (a). Let $q = 16 \in \text{dom}(h)$ and insert after $a_1 = 20$: $h'(16) = (x, \text{LINK}(20)) = (x, 12)$ and $h'(20) = (7, 16)$. The chain is $20, 16, 12, 16, \dots$, a cycle. The condition $q \notin \text{dom}(h)$ cannot be dropped.

### Examples

**A specification in two lines.** The insertion of this section is the pair of a *precondition* and a *postcondition*. The precondition is $\text{list}(p, xs, h)$, $q \notin \text{dom}(h)$, and $a_i$ is the $i$-th address. The postcondition is $\text{list}(p, xs', h')$, where $xs'$ is $xs$ with $x$ inserted after the $i$-th item, and $h'$ is the heap of the theorem. Chapter 9 reads such a pair as a Hoare triple.

**Two lists, one operation.** Let $h$ be the heap above, with the lists at $20$ and $40$. A program inserts in the list at $20$ and then deletes in the list at $40$. By (b) of the theorem on insertion, the list at $40$ is the same in $h'$. By the theorem on deletion, applied to the list at $40$, the list at $20$ is the same, since the two are separated. Both statements hold in the final heap, with no further argument.

**A heap from a memory.** The table of Section 1 as a heap has the six pairs $12 \mapsto (3, 16)$, $16 \mapsto (9, 0)$, $20 \mapsto (7, 12)$, $30 \mapsto (1, 32)$, $32 \mapsto (2, 34)$ and $34 \mapsto (3, 32)$. The statement $\text{list}(30, xs, h)$ is false for every $xs$, since the chain from $30$ never reaches $\Lambda$, and the footprint of such a chain is not defined.

### Exercises

Start with the hand computations, Exercises 1, 2, 6 and 9. Exercises 3 to 5, 7, 8 and 10 test the definitions and proofs, and Exercise 15 asks why separation must mean disjoint footprints. Exercises 11 to 14 and 16 lead further, each to a theorem of the same kind for another operation.

1. [10] In the heap of the first example give $\text{list}(p, xs, h)$ for each pointer $p \in \{20, 12, 16, 40, 44, 0\}$.
2. [15] Give a heap with five addresses in which $\text{list}(10, xs, h)$ holds for no $xs$.
3. [M15] Prove that if $\text{list}(p, xs, h)$ holds with $p \ne \Lambda$, then $p \in \text{dom}(h)$, and $xs$ is not empty.
4. [M20] Prove that the footprint of $\text{list}(p, xs, h)$ has exactly $|xs|$ elements.
5. [M20] Prove that if $\text{list}(p, xs, h)$ holds and $p \ne \Lambda$, then $\text{list}(\text{LINK}_h(p), \text{tl}(xs), h)$ holds, where $\text{tl}$ drops the first item, and the footprint loses $p$.
6. [15] Show that the lists at $20$ and $12$ in the example are not separated, and give their common tail.
7. [M20] Prove that two separated lists in a heap never share a node, and that a list separated from itself has the empty footprint, which means that $xs$ is empty.
8. [M20] Prove that if $\text{list}(p, xs, h)$ and $\text{list}(r, ys, h)$ have the same footprint, then $p = r$ and $xs = ys$.
9. [20] Apply the theorem on insertion with $i = 1$ to the list $[7, 3, 9]$, $q = 24$, $x = 5$ in the heap above. Give $h'$ at the addresses where it differs from $h$.
10. [M20] Prove part (c) of the theorem on insertion in full, and say what the part (c) gives to a program that wants to know which words of the memory it has written.
11. [M25] Write the insertion at the front of a list as an operation on the heap (a new head $q$ with the link $p$) and state and prove the theorem that it keeps the list and the other lists.
12. [M25] State and prove the theorem on the deletion of the first node of a list ($p$ is the head and the new head is $\text{LINK}_h(p)$), including the effect on $\text{dom}$ when the node is freed.
13. [M25] Prove that the in place reversal, as an operation on a heap, maps $\text{list}(p, [x_1, \dots, x_n], h)$ to $\text{list}(p', [x_n, \dots, x_1], h')$ for a new head $p'$, with the same footprint, and that $h'$ agrees with $h$ outside the footprint.
14. [M25] The conservation theorem of Section 3, in the heap: let the pool be a set $P$ of addresses and the available list be $\text{list}(\text{AVAIL}, fs, h)$ with the footprint $A \subseteq P$. Define the set $U$ of the nodes in use as $P \setminus A$. Show that the allocation moves one address from $A$ to $U$ and the free moves one from $U$ to $A$, and that $A \cap U = \emptyset$ after each.
15. [20] Why does part (b) of the theorem on insertion fail if the condition $G \cap F = \emptyset$ on the second list is replaced by $G \ne F$? Give a heap as a counter example.
16. [M25] Let $h'$ be $h$ with one link update $h[a.\text{link} := q]$. Prove that a list of $h$ whose footprint does not contain $a$ is still a list of $h'$, with the same items. Give an example in which a list that contains $a$ changes.

### Lean

The Lean project has no heap of nodes, so nothing in this section is formalised. A model would take the natural numbers for the addresses, a partial map to pairs of an integer and an address for the heap, and a recursive predicate on the list of items for $\text{list}$; the frame property and the correctness of the insertion would then follow by induction on that list. Chapter 11 shows the method on the while language, and Chapter 12 shows it for a MIX program.

### Notes and history

A memory modelled as a partial map from addresses to values is the basis of the logics of programs with pointers. The rule of the frame, which says that an operation that writes the set $W$ leaves each structure outside $W$ as it was, is the idea behind the separation logic of the years around 2000. Here it is stated for lists only, in the language of sets and maps.
