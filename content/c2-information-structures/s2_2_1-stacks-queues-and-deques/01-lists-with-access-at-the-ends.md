---
title: Lists with access at the ends
follows: "2.2.1"
nodes: [2.2.1-def-stack, 2.2.1-def-terms, 2.2.1-(1), 2.2.1-(2), 2.2.1-(3), TAD1XYMSA0, TAXG8DB7TE, TAM6K20G58, TARN7HZWJN, TA0DAWW65S, 2.2.1-alg-test, TAENC08N5Q]
sources: [Knu97]
reads_with: []
requires: [C2.1, C1.2.6]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Lists with access at the ends

### Overview

A program may want to do many things to a linear list $x_1, x_2, \ldots, x_n$: reach the $k$th node, insert or delete at place $k$, join two lists, split one, copy one, count the nodes. Section 2.2.1 of TAOCP lists nine such operations, and no one representation makes all of them fast. The way out is to give up some of them. If the work happens at the ends of the list only, storage can be simple and every remaining operation cheap, and the book gives these lists names: stack, queue and deque. It also introduces the notation $A \Leftarrow x$ and $x \Leftarrow A$. The rest of the section turns on a single question, in the form of 14 exercises: if the items $1, 2, \ldots, n$ enter a list in this order, which orders can leave it? For the stack the answer has a count and a characterisation, both proved below; for the deques it is a table. Sections 2.2.2 to 2.2.6 then show how to store such lists in memory, and stacks return whenever an algorithm is recursive, since the calls that are still open form a stack.

### The ideas

The three lists differ only in the ends at which items may enter and leave. Think of a row of items with a left end and a right end.

| Kind | Where items go in | Where items go out | Name of the order |
|---|---|---|---|
| stack | one end, the top | the same end | last in, first out |
| queue | one end, the rear | the other end, the front | first in, first out |
| deque | either end | either end | none |

A deque may be restricted. An input-restricted deque lets items in at one end only and out at both ends, and an output-restricted deque lets items out at one end only and in at both. A stack and a queue are special cases: a stack is an input-restricted deque that always takes items out at the end where they went in, and a queue is one that always takes them out at the other end.

The question about orders is easiest to see for a stack, as a railway yard. Cars come along the input track in the order $1, 2, 3, \ldots$. A car may go into the stack, a short dead end, and a car at the end of the dead end may leave to the output track; no other car in the dead end can move. Write S when a car goes from the input into the stack and X when a car goes from the stack to the output. The word of S and X that the switchman performs is the code of the run. With three cars, $\mathrm{SSXSXX}$ means that car 1 goes in, car 2 goes in, car 2 goes out, car 3 goes in, car 3 goes out and car 1 goes out, so the output order is $2, 3, 1$.

Three questions follow from this picture. Which words are meaningful, in the sense that X never meets an empty stack? Do two different meaningful words ever give the same output? And which output orders occur? The theorems below answer all three for the stack, and then turn to the other lists.

### Definitions, results and proofs

The first definition fixes the three lists by the operations that a program may use on them.

**Definition C2.2.2.1.1 (the three kinds of list, TAOCP Section 2.2.1).** Let $L$ be a linear list with two ends. $L$ is a stack if every insertion and every deletion is made at the same one of its ends. $L$ is a queue if every insertion is made at one end and every deletion at the other end. $L$ is a deque (a double-ended queue) if insertions and deletions may be made at both ends and nowhere else. In each case a program normally reads only an item at an end where deletions are made. A deque is input-restricted if insertions are allowed at one end only, and output-restricted if deletions are allowed at one end only.

Node: 2.2.1-def-stack · Lean: not yet stated

The words describe which operations the program may use, not how the list sits in memory. A stack kept in an array and a stack kept as a chain of nodes are the same stack, as long as the same operations give the same results. The rule on reading is weaker than the rule on changes: a program may look at an end item without removing it, and some programs look further in.

To see the difference between a stack and a queue, let a list hold $5, 8, 2$ from the left. As a stack with its top at the left end, a deletion gives $5$ and leaves $8, 2$; as a queue with its front at the left end, a deletion also gives $5$. If the rear of the queue is at the right end, an insertion of $9$ gives $5, 8, 2, 9$, while the insertion of $9$ on the stack gives $9, 5, 8, 2$. So the two lists differ in the place of an insertion, not in the place of a deletion.

Each list needs words for its ends, and the next definition supplies them.

**Definition C2.2.2.1.2 (the words of position, TAOCP Section 2.2.1).** In a stack the end where items enter and leave is the top, and the other end is the bottom. In a queue items enter at the rear and leave from the front. In a deque the two ends are the left end and the right end.

Node: 2.2.1-def-terms · Lean: not yet stated

These words name the ends of the list, not places in memory. When an item goes onto a stack only the top changes: the items below keep their places and no item is copied. The left and right ends of a deque are labels too, and a program may put either one at the low addresses.

Take the queue $4, 6, 1$ with the front on the left. Item $4$ is at the front and item $1$ at the rear. After one deletion the front is $6$, and after the insertion of $3$ the rear is $3$ and the list is $6, 1, 3$.

Algorithms need a short way to write insertion and deletion, so the book introduces an arrow.

**Definition C2.2.2.1.3 (insertion, TAOCP eq. 2.2.1(1)).** When $A$ is a stack, the statement $A \Leftarrow x$ inserts the value $x$ on the top of $A$. When $A$ is a queue, it inserts $x$ at the rear of $A$.

Node: 2.2.1-(1) · Lean: not yet stated

One symbol serves both lists because an algorithm that uses it need not say where the item goes; the kind of list says where. Let $A$ be an empty stack. After $A \Leftarrow 7$ and $A \Leftarrow 4$ the list from the top is $4, 7$. If $A$ is an empty queue, the same two statements give $7, 4$ from the front to the rear, so the same program text builds two different lists.

**Definition C2.2.2.1.4 (deletion, TAOCP eq. 2.2.1(2)).** The statement $x \Leftarrow A$ sets the variable $x$ to the item at the top of the stack $A$, or at the front of the queue $A$, and deletes that item from $A$. It has no meaning when $A$ is empty.

Node: 2.2.1-(2) · Lean: not yet stated

A deletion from an empty list is an error that the program must prevent, so a test for emptiness comes before the deletion; Section 2.2.2 calls the error underflow. Continue with the two lists above. For the stack $4, 7$, the statement $x \Leftarrow A$ gives $x = 4$ and leaves $7$. For the queue $7, 4$ it gives $x = 7$ and leaves $4$. A second statement on the stack gives $x = 7$ and leaves the empty stack, and a third has no meaning.

**Definition C2.2.2.1.5 (the top, TAOCP eq. 2.2.1(3)).** For a nonempty stack $A$, $\operatorname{top}(A)$ is the item at the top of $A$. It does not change $A$.

Node: 2.2.1-(3) · Lean: not yet stated

The function $\operatorname{top}$ is the one access that the definition of a stack allows without a deletion, and it is undefined for an empty stack. For the stack $4, 7$ from the top, $\operatorname{top}(A) = 4$ and the stack still has two items; after $x \Leftarrow A$ the value $\operatorname{top}(A)$ is $7$.

With the definitions in place, the railway question can be answered. The first step is to say exactly which words of S and X describe a run, and to show that a run is determined by its output.

**Theorem C2.2.2.1.6 (the admissible words, TAOCP exercise 2.2.1-3).** A word of S and X with $n$ letters S and $n$ letters X is the code of a complete run on a stack of $n$ cars if and only if each prefix of the word has at least as many S as X. Two different admissible words give two different output orders.

Node: TAD1XYMSA0 · Lean: not yet stated

A word with the prefix property is called admissible. The first half is the rule "never delete from an empty stack", because after a prefix the stack holds (the number of S) minus (the number of X) cars. The second half says that the output order tells the word back, so counting admissible words counts output orders. The rule also gives a test that needs one pass over the word and one counter.

For $n = 3$ the word $\mathrm{SSXSXX}$ has the prefix differences $S - X$ equal to $1, 2, 1, 2, 1, 0$, never below $0$, so it is admissible. The word $\mathrm{SXXSSX}$ has the differences $1, 0, -1$, and it is not admissible: its third letter deletes from an empty stack. The admissible words $\mathrm{SSXSXX}$ and $\mathrm{SSSXXX}$ give the different orders $2, 3, 1$ and $3, 2, 1$.

*Proof.* The first half is a count of cars in the stack. After a prefix with $s$ letters S and $x$ letters X the stack holds $s - x$ cars. An X needs a car, so $s - x \ge 0$ must hold after each letter. This is the prefix rule, and it is enough, since then each X finds a car. For the second half, the idea is to look at the first place where two words part. Let two admissible words give the same output, and suppose they differ. Let $t + 1$ be the first place where they differ. The first $t$ letters are the same, so both runs have the same stack and the same next input car at this point. One word has X at the place $t + 1$ and the other has S; say the first has X. It outputs the car $c$ at the top of the stack, and this is its $m$th output, for some $m$. In the second word the car $c$ stays in the stack, and the letter S puts a car above it. The $m$th output of the second word is made by the next X after the place $t + 1$, and no X lies between. At that X the top of the stack is a car that lies above $c$, so it is not $c$. So the two outputs differ at the position $m$. $\square$

Admissible words are the ballot sequences, and counting them is a classical problem. The next theorem solves it by a reflection argument.

**Theorem C2.2.2.1.7 (the number of orders of a stack, TAOCP exercise 2.2.1-4).** The number of orders of $1, 2, \ldots, n$ that a stack can make is
$$a_n = \frac{1}{n+1}\binom{2n}{n}.$$

Node: TAXG8DB7TE · Lean: Mathlib `catalan`

By the previous theorem, $a_n$ is the number of admissible words, so the proof counts words. The numbers $1, 1, 2, 5, 14, 42, 132, 429$ for $n = 0, 1, \ldots, 7$ are the Catalan numbers, which Mathlib defines as `catalan n`.

For $n = 3$ the formula gives $\frac{1}{4}\binom{6}{3} = \frac{20}{4} = 5$. The five admissible words are SSSXXX, SSXSXX, SSXXSX, SXSSXX and SXSXSX, and they give the orders $321$, $231$, $213$, $132$ and $123$. The order $312$ is the only order of $1, 2, 3$ that the stack cannot make. For $n = 4$ the formula gives $\frac{70}{5} = 14$ of the $24$ orders.

*Proof.* The idea is to count the words that are not admissible by a reflection. There are $\binom{2n}{n}$ words with $n$ letters S and $n$ letters X. An inadmissible word has a first place where the counter $S - X$ is $-1$. Swap S and X in all letters up to and including that place. The prefix had one more X than S, so the new prefix has one more S than X, and the whole word gets $n + 1$ letters S and $n - 1$ letters X. Conversely, take a word with $n + 1$ letters S and $n - 1$ letters X. Its counter goes from $0$ to $2$ in steps of $1$, so it has a first place where the counter is $+1$. Swap the letters up to that place, and the counter at that place becomes $-1$ for the first time. The two maps undo each other. So the number of inadmissible words is $\binom{2n}{n+1} = \binom{2n}{n} \cdot \frac{n}{n+1}$, and
$$a_n = \binom{2n}{n} - \binom{2n}{n+1} = \binom{2n}{n}\left(1 - \frac{n}{n+1}\right) = \frac{1}{n+1}\binom{2n}{n}. \quad \square$$

Counting says how many orders there are; the next theorem says which they are, by a pattern that the forbidden orders contain.

**Theorem C2.2.2.1.8 (the forbidden pattern, TAOCP exercise 2.2.1-5).** A stack can turn $1\,2 \ldots n$ into $p_1 p_2 \ldots p_n$ if and only if there are no indices $i < j < k$ with $p_j < p_k < p_i$.

Node: TAM6K20G58 · Lean: not yet stated

The three values form the pattern $3\,1\,2$: a large value, then a small one, then a middle one. A stack cannot do this, because when the large car leaves, the small and the middle car have entered already and are still inside, and the stack returns them in the reverse order of their entry. The next algorithm turns the theorem into a test that can be run.

The order $2\,3\,1\,5\,4$ has no triple of this kind, so a stack can make it. The order $2\,5\,4\,1\,3$ has the triple $(p_2, p_4, p_5) = (5, 1, 3)$, and also $(4, 1, 3)$, so a stack cannot. For $n = 4$ the ten orders that contain the pattern are $1423$, $2413$, $3124$, $3142$, $3412$, $4123$, $4132$, $4213$, $4231$ and $4312$, and $24 - 10 = 14$, which agrees with the Catalan count.

*Proof.* The necessity of the condition is a short argument about the order of entry, and the sufficiency follows from the way the test below fails. Suppose that a stack gives the order $p$ and that $i < j < k$ with $p_j < p_k < p_i$ exist. Cars enter in the order $1, 2, \ldots, n$, so when the car $p_i$ leaves, the cars $p_j$ and $p_k$, which are smaller, have entered already. Both are still in the stack, since they leave later. They entered in increasing order, so $p_k$ is above $p_j$, and $p_k$ must leave before $p_j$. This contradicts $j < k$. For the other half, assume that the order has no such triple and run the test of Algorithm 2.2.1-T below. If it fails, it fails at an output $v = p_m$ when the car $v$ is in the stack and a car $t > v$ lies above it. The car $t$ is not yet output, so $t = p_r$ with $r > m$. The car $t$ entered the stack because an earlier output $p_i$ with $i < m$ was larger than $t$ (the test enters cars only up to the wanted one). So $p_i > p_r > p_m$ with $i < m < r$, which is the forbidden pattern. $\square$

A queue is far simpler than a stack, as the next theorem shows.

**Theorem C2.2.2.1.9 (the queue, TAOCP exercise 2.2.1-6).** A queue can give only one order of $1, 2, \ldots, n$, the order $1, 2, \ldots, n$ itself.

Node: TARN7HZWJN · Lean: not yet stated

A queue keeps the order of its items, so it cannot permute them. Put $1, 2, 3$ into a queue with any legal mix of insertions and deletions. Item $1$ is inserted first, so it is at the front and leaves first; then $2$ is at the front, and so on. The output is $1, 2, 3$ for each mix.

*Proof.* Items enter in the order $1, \ldots, n$, and the front item is always the oldest item in the queue. So the item that leaves is the oldest item that has not left, and by induction the $m$th item to leave is $m$. $\square$

The deques lie at the other extreme. A stack is a deque with most of its moves forbidden, so every order that a stack makes is also made by both restricted deques, and every order of a restricted deque by the general deque. The table shows how much the extra moves buy.

**Result (the deques, TAOCP exercises 2.2.1-7 to 2.2.1-9).** Let $b_n$ be the number of orders of $1, \ldots, n$ that an input-restricted deque can make, and $c_n$ the number for an output-restricted deque. Let $g_n$ be the number for a general deque. Then $b_n = c_n$ for all $n$, and the values are in the table. For $n = 4$ the order $4132$ is possible with an input-restricted deque only, the order $4213$ with an output-restricted deque only, and the order $4231$ with neither of the two.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| stack $a_n$ | 1 | 2 | 5 | 14 | 42 | 132 | 429 |
| queue | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| input-restricted $b_n$ | 1 | 2 | 6 | 22 | 90 | 394 | 1806 |
| output-restricted $c_n$ | 1 | 2 | 6 | 22 | 90 | 394 | 1806 |
| deque $g_n$ | 1 | 2 | 6 | 24 | 116 | 634 | 3762 |

Node: TA0DAWW65S · Lean: not yet stated

The equality $b_n = c_n$ has a proof in the solution of exercise 9 in X1: a run on one kind of deque, read backward in time and with the cars renamed, is a run on the other kind. The table itself comes from a search over all states of a run (the deque contents, the next input car and the cars output so far), and a short program can repeat it. A general deque makes all $24$ orders for $n = 4$ but misses $4$ of the $120$ orders for $n = 5$, namely $5\,1\,3\,2\,4$, $5\,1\,3\,4\,2$, $5\,2\,3\,1\,4$ and $5\,2\,3\,4\,1$. No simple closed form for $g_n$ is known, and the question is open (the exercise has rating 48).

The orders $4132$ and $4213$ show that the two restricted deques have different strengths. For $4132$, take an input-restricted deque that takes items in at the right end only: insert $1$, $2$, $3$, $4$ to get $[1, 2, 3, 4]$, delete from the right to output $4$, delete from the left to output $1$, then delete from the right to output $3$ and $2$. The output is $4, 1, 3, 2$. For $4213$, take an output-restricted deque that takes items out at the left end only: insert $1$ to get $[1]$, insert $2$ at the left to get $[2, 1]$, insert $3$ at the right to get $[2, 1, 3]$, insert $4$ at the left to get $[4, 2, 1, 3]$, and delete four times at the left to output $4, 2, 1, 3$.

### Algorithms and programs

The theorem on the forbidden pattern says what the possible orders are; a program has to decide it for a given order without searching for a pattern among $\binom{n}{3}$ triples. The idea is to simulate the stack and make no move that is not forced.

**Algorithm C2.2.2.1.10 (can a stack make this order, TAOCP Section 2.2.1, exercise 2.2.1-5).** The input is an order $p_1 \ldots p_n$ of $1, \ldots, n$. The output is "yes" with the code word of S and X, or "no".

Node: 2.2.1-alg-test · Lean: not yet stated

Read the wanted outputs one at a time. For the wanted car $v$, move input cars into the stack until $v$ is at the top. If $v$ is already in the stack but not at the top, the order is impossible. Otherwise delete $v$.

```text
StackTest(p[1..n]):
  T1: S := empty stack; next := 1; word := ""
  T2: for m := 1 to n:
        v := p[m]
        while (S is empty or top(S) != v) and next <= n and v >= next:
          S <= next; next := next + 1; word := word + "S"
        if S is empty or top(S) != v: return "no"
        x <= S; word := word + "X"
  T3: return "yes", word
```

The loop on $m$ keeps an invariant: at the start of each pass, the stack holds, from the bottom to the top, an increasing list of exactly those cars among $1, \ldots, \text{next} - 1$ that are not yet output, and the cars $\text{next}, \ldots, n$ are still on the input. The inner loop keeps the stack increasing, since each car pushed is larger than every car in the stack.

First a possible order, $p = 2\,3\,1\,5\,4$. Each row is the state after the pass for the wanted car.

| $m$ | $v$ | Moves | Stack, bottom to top | next | word |
|---|---|---|---|---|---|
| start | | | empty | 1 | |
| 1 | 2 | insert 1, insert 2, delete 2 | 1 | 3 | SSX |
| 2 | 3 | insert 3, delete 3 | 1 | 4 | SSXSX |
| 3 | 1 | delete 1 | empty | 4 | SSXSXX |
| 4 | 5 | insert 4, insert 5, delete 5 | 4 | 6 | SSXSXXSSX |
| 5 | 4 | delete 4 | empty | 6 | SSXSXXSSXX |

The answer is "yes" with the word $\mathrm{SSXSXXSSXX}$, which is admissible. Now an impossible order, $p = 2\,5\,4\,1\,3$, to see how a failure points at the forbidden pattern.

| $m$ | $v$ | Moves | Stack, bottom to top | next | Result |
|---|---|---|---|---|---|
| start | | | empty | 1 | |
| 1 | 2 | insert 1, insert 2, delete 2 | 1 | 3 | |
| 2 | 5 | insert 3, 4, 5, delete 5 | 1, 3, 4 | 6 | |
| 3 | 4 | delete 4 | 1, 3 | 6 | |
| 4 | 1 | none | 1, 3 | 6 | top is 3, not 1: "no" |

The car $3$ lies above $1$ in the stack and is not yet output. It entered because an earlier output ($5$ or $4$) was larger than $3$. So the triple $(5, 1, 3)$ has the form of the theorem.

For correctness, note that the test makes only moves that are forced. Cars enter in increasing order, so the car $v$ can leave only when it is at the top. If it is in the stack and not at the top, a car above it must leave first, which the order does not allow. If it is not in the stack, it is on the input and the test moves cars in until it is on the top. The algorithm stops, since each pass of the inner loop moves one car and each outer pass deletes one car.

The test inserts each car at most once and deletes each car at most once, so it does at most $2n$ stack operations, whatever the order. The condition of the inner loop is tested once before each insertion and once more for each wanted car, so at most $2n$ times, and the test after the loop runs at most $n$ times. So the time is $O(n)$. The two runs above use $10$ and $8$ stack operations.

A stack reverses, and two reversals restore the order. That is the idea of the next algorithm, which builds a queue out of two stacks.

**Algorithm C2.2.2.1.11 (a queue from two stacks, TAOCP exercise 2.2.1-14).** The input is a series of insertions $Q \Leftarrow x$ and deletions $x \Leftarrow Q$. The output is the same as for a queue. The program has two stacks, IN and OUT, and both are empty at the start.

Node: TAENC08N5Q · Lean: not yet stated

New items go on IN, and items leave from OUT. When OUT is empty and a deletion comes, all items move from IN to OUT one by one. This reverses their order, so the oldest item is then on the top of OUT.

```text
Insert(x):  IN <= x
Delete():
  D1: if OUT is empty:
        while IN is not empty: y <= IN; OUT <= y
  D2: if OUT is empty: error (the queue is empty)
  D3: x <= OUT; return x
```

The invariant is that the queue, from the front to the rear, is the list OUT read from the top to the bottom, followed by the list IN read from the bottom to the top. Insert changes the end of that list, and a move from IN to OUT does not change the list.

Take the operations insert $a$, insert $b$, delete, insert $c$, delete, delete, insert $d$, delete. Each row is the state after the operation, with IN and OUT shown from the bottom to the top.

| Operation | Result | IN | OUT | Items moved |
|---|---|---|---|---|
| start | | empty | empty | |
| insert $a$ | | $a$ | empty | 0 |
| insert $b$ | | $a, b$ | empty | 0 |
| delete | $a$ | empty | $b$ | 2 |
| insert $c$ | | $c$ | $b$ | 0 |
| delete | $b$ | $c$ | empty | 0 |
| delete | $c$ | empty | empty | 1 |
| insert $d$ | | $d$ | empty | 0 |
| delete | $d$ | empty | empty | 1 |

The outputs are $a, b, c, d$, the order of the insertions, as for a queue. The first deletion shows the reversal at work: $a, b$ on IN become $b, a$ on OUT, and $a$ leaves from the top.

The invariant holds at the start, with both stacks empty. A move of one item from IN to OUT takes the top of IN, the newest item of IN, and puts it on the top of OUT. When all items have moved, OUT holds them with the oldest on the top, and the list in the invariant is the same as before. The deletion takes the top of OUT, which is the front of the queue.

An item is inserted on IN once, moved at most once and deleted from OUT once, so it takes part in at most four stack operations (insert on IN, delete from IN, insert on OUT, delete from OUT). So $m$ queue operations with $n \le m$ insertions cost at most $4n$ stack operations in all, though one deletion alone can cost $2 \cdot$ (the size of IN) $+ 1$ stack operations. The run above has $4$ items and $4$ moves.

### The exercises

Exercises 1 and 6 are quick checks of the definitions, and Exercise 2 sets up the code of S and X on which everything after it depends. Exercises 3, 4 and 5 are the three theorems on stacks above, the admissible words, the Catalan count and the forbidden pattern; they test the proofs best if tried before the proofs are read, and the reflection in Exercise 4 is the idea most worth finding unaided. Exercises 7 and 9 compare the two restricted deques, with the orders $4132$ and $4213$ as the first cases to explain, and Exercise 8 asks whether a general deque misses any order at all; the table answers it, but the point is to find one of the four orders for $n = 5$ by reasoning. Exercises 10 to 12 lead further: they count the orders of an output-restricted deque, first by a code of its own and then by a generating function, and find how fast $a_n$ and $b_n$ grow. Exercise 13, on the general deque, is open. Exercise 14, the queue from two stacks, is the one to do for programming practice, and Algorithm C2.2.2.1.11 is a solution to compare with.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.2.1-1 | 06 | | K2 | not yet stated | X1, Exercise 2.2.1-1 |
| 2.2.1-2 | 15 | ▶ | K2 | not yet stated | X1, Exercise 2.2.1-2 |
| 2.2.1-3 | 25 | | K1 | not yet stated | X1, Exercise 2.2.1-3 |
| 2.2.1-4 | 34 | M | K3 | Mathlib `catalan` | X1, Exercise 2.2.1-4 |
| 2.2.1-5 | 28 | ▶ M | K1 | not yet stated | X1, Exercise 2.2.1-5 |
| 2.2.1-6 | 00 | | K3 | not yet stated | X1, Exercise 2.2.1-6 |
| 2.2.1-7 | 25 | ▶ | K3 | not yet stated | X1, Exercise 2.2.1-7 |
| 2.2.1-8 | 22 | | K2 | not yet stated | X1, Exercise 2.2.1-8 |
| 2.2.1-9 | 20 | M | K1 | not yet stated | X1, Exercise 2.2.1-9 |
| 2.2.1-10 | 25 | M | K1 | not yet stated | X1, Exercise 2.2.1-10 |
| 2.2.1-11 | 40 | ▶ M | K3 | not yet stated | X1, Exercise 2.2.1-11 |
| 2.2.1-12 | 34 | HM | K4 | not yet stated | X1, Exercise 2.2.1-12 |
| 2.2.1-13 | 48 | M | K9 | not yet stated | X1, Exercise 2.2.1-13 |
| 2.2.1-14 | 26 | ▶ | K5 | not yet stated | X1, Exercise 2.2.1-14 |

### Lean

Mathlib defines the Catalan numbers, and Theorem C2.2.2.1.7 would say that the number of orders a stack can make from $n$ cars equals that value. Nothing about stacks, queues or deques is proved in Lean yet. A formal statement needs three objects that the proofs use: a word of S and X, the run of a stack on it, and the output order. Admissibility is then a property of the word, and the theorems become statements about the map from admissible words to orders.

### Notes and history

The railway picture of a stack is due to E. W. Dijkstra. The same lists have many names: the stack is also the push-down list, the cellar or the LIFO list, the queue is the FIFO list, and a deque, short for double-ended queue, is pronounced like "deck". The count $a_n$ is the Catalan number, named for Eugene Catalan; L. Euler found it earlier for the cutting of a polygon into triangles, and Section 2.3.4.4 of the book meets the same numbers for binary trees. The forbidden pattern $3\,1\,2$ is an early example of a class of orders defined by avoiding a pattern, a topic with a literature of its own. Rosenstiehl and Tarjan gave a linear-time algorithm that decides whether a given order is possible for a general deque; the book cites it in exercise 13.
