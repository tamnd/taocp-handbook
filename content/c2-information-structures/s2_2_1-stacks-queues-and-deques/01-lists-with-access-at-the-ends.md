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

Section 2.2.1 of TAOCP lists nine operations that a program may do on a linear list $x_1, x_2, \ldots, x_n$, such as to reach the $k$th node, to insert or delete a node at place $k$, to join two lists, to split a list, to copy a list and to count its nodes. No one representation makes all nine fast. So the book looks at lists where the work happens at the ends only, and it gives them names: stack, queue and deque. It also gives the notation $A \Leftarrow x$ and $x \Leftarrow A$. The rest of the section is a set of 14 exercises on one question: if the items $1, 2, \ldots, n$ enter a list in this order, which orders can leave it? This chapter shows the answer with proofs and with tables. The sections that follow (2.2.2 to 2.2.6) show how to store these lists in memory. Stacks come back each time an algorithm is recursive, since the calls that are still open form a stack.

### The ideas

**Three lists, three rules.** Think of a row of items with a left end and a right end.

| Kind | Where items go in | Where items go out | Name of the order |
|---|---|---|---|
| stack | one end, the top | the same end | last in, first out |
| queue | one end, the rear | the other end, the front | first in, first out |
| deque | either end | either end | none |

An input-restricted deque lets items in at one end only and out at both ends. An output-restricted deque lets items out at one end only and in at both ends. A stack and a queue are both special cases of a deque. A stack is an input-restricted deque that always takes its items out at the end where they went in. A queue is an input-restricted deque that always takes its items out at the other end.

**A stack as a railway yard.** Cars come on the input track in the order $1, 2, 3, \ldots$. A car can go into the stack, a short dead end, and a car can leave the stack to the output track. Only the car at the end of the dead end can leave. Write S for "a car goes from the input into the stack" and X for "a car goes from the stack to the output". The word of S and X that a switchman does is the code of the run. For example, $\mathrm{SSXSXX}$ with three cars: car 1 goes in, car 2 goes in, car 2 goes out, car 3 goes in, car 3 goes out, car 1 goes out. The output order is $2, 3, 1$.

**Three questions follow.** Which words are meaningful (the stack is never empty when X is done)? Do two different meaningful words give two different output orders? Which output orders are possible? The sections below answer all three, first for the stack and then for the other lists.

### Definitions, results and proofs

**Definition C2.2.2.1.1 (the three kinds of list, TAOCP Section 2.2.1).** Let $L$ be a linear list with two ends. $L$ is a stack if every insertion and every deletion is made at the same one of its ends. $L$ is a queue if every insertion is made at one end and every deletion at the other end. $L$ is a deque (a double-ended queue) if insertions and deletions may be made at both ends and nowhere else. In each case a program normally reads only an item at an end where deletions are made. A deque is input-restricted if insertions are allowed at one end only, and output-restricted if deletions are allowed at one end only.

Node: 2.2.1-def-stack · Lean: not yet stated

*Explanation.* The words say which operations the program may use, not how the list sits in memory. A stack stored in an array and a stack stored as a chain of nodes are the same stack, if the same operations give the same results. The rule on reading is weaker than the rule on changes: a program may look at an end item without removing it, and some programs also look further in.

*Example.* A list holds $5, 8, 2$ in this order from the left. As a stack with its top at the left end, a deletion gives $5$ and leaves $8, 2$. As a queue with its front at the left end, a deletion also gives $5$. If the rear is at the right end, an insertion of $9$ gives $5, 8, 2, 9$. As a stack with the top at the left, the insertion of $9$ gives $9, 5, 8, 2$. So the two lists differ in the place of an insertion, not in the place of a deletion.

**Definition C2.2.2.1.2 (the words of position, TAOCP Section 2.2.1).** In a stack the end where items enter and leave is the top, and the other end is the bottom. In a queue items enter at the rear and leave from the front. In a deque the two ends are the left end and the right end.

Node: 2.2.1-def-terms · Lean: not yet stated

*Explanation.* The words name the ends of the list, not places in memory. When an item goes onto a stack, only the top changes: the items below keep their places, and no item is copied. The left and right ends of a deque are labels too, and a program may put either one at the low addresses.

*Example.* Take the queue $4, 6, 1$ with the front on the left. Item $4$ is at the front and item $1$ is at the rear. After one deletion the front is $6$. After the insertion of $3$ the rear is $3$ and the list is $6, 1, 3$.

**Definition C2.2.2.1.3 (insertion, TAOCP eq. 2.2.1(1)).** When $A$ is a stack, the statement $A \Leftarrow x$ inserts the value $x$ on the top of $A$. When $A$ is a queue, it inserts $x$ at the rear of $A$.

Node: 2.2.1-(1) · Lean: not yet stated

*Explanation.* One symbol serves both lists, since the algorithm that uses it does not need to say where the item goes. The kind of list says where.

*Example.* Let $A$ be an empty stack. After $A \Leftarrow 7$ and $A \Leftarrow 4$ the list from the top is $4, 7$. If $A$ is an empty queue instead, the same two statements give the list $7, 4$ from the front to the rear.

**Definition C2.2.2.1.4 (deletion, TAOCP eq. 2.2.1(2)).** The statement $x \Leftarrow A$ sets the variable $x$ to the item at the top of the stack $A$, or at the front of the queue $A$, and deletes that item from $A$. It has no meaning when $A$ is empty.

Node: 2.2.1-(2) · Lean: not yet stated

*Explanation.* A deletion from an empty list is an error that the program must prevent. In a program the test for an empty list comes before the deletion. Section 2.2.2 calls the error underflow.

*Example.* Take the lists of the previous example. For the stack $4, 7$, the statement $x \Leftarrow A$ gives $x = 4$ and leaves $7$. For the queue $7, 4$, it gives $x = 7$ and leaves $4$. A second statement on the stack gives $x = 7$ and leaves the empty stack. A third has no meaning.

**Definition C2.2.2.1.5 (the top, TAOCP eq. 2.2.1(3)).** For a nonempty stack $A$, $\operatorname{top}(A)$ is the item at the top of $A$. It does not change $A$.

Node: 2.2.1-(3) · Lean: not yet stated

*Explanation.* The function $\operatorname{top}$ is the access that the definition of a stack allows without a deletion. It is not defined for an empty stack.

*Example.* For the stack $4, 7$ from the top, $\operatorname{top}(A) = 4$ and the stack still has two items. After $x \Leftarrow A$ the value $\operatorname{top}(A)$ is $7$.

**Theorem C2.2.2.1.6 (the admissible words, TAOCP exercise 2.2.1-3).** A word of S and X with $n$ letters S and $n$ letters X is the code of a complete run on a stack of $n$ cars if and only if each prefix of the word has at least as many S as X. Two different admissible words give two different output orders.

Node: TAD1XYMSA0 · Lean: not yet stated

*Explanation.* A word with this prefix property is called admissible. The first half is the rule "never delete from an empty stack": the stack holds (the number of S) minus (the number of X) cars after a prefix. The second half says that the output order tells the word back. The rule shows how to check a word by one pass with a counter.

*Example.* For $n = 3$ the word $\mathrm{SSXSXX}$ has the prefix counts $(S - X)$ equal to $1, 2, 1, 2, 1, 0$, never below $0$, so it is admissible. The word $\mathrm{SXXSSX}$ has the counts $1, 0, -1$ and it is not admissible: the third letter deletes from an empty stack. The words $\mathrm{SSXSXX}$ and $\mathrm{SSSXXX}$ are two admissible words, and they give $2, 3, 1$ and $3, 2, 1$.

*Proof.* After a prefix with $s$ letters S and $x$ letters X the stack holds $s - x$ cars. An X needs a car, so $s - x \ge 0$ must hold after each letter. This is the prefix rule, and it is enough, since then each X finds a car. Now let two admissible words give the same output, and suppose they differ. Let $t + 1$ be the first place where they differ. The first $t$ letters are the same, so both runs have the same stack and the same next input car at this point. One word has X at the place $t + 1$ and the other has S. Say the first word has X. It outputs the car $c$ at the top of the stack, and this is its $m$th output, for some $m$. In the second word the car $c$ stays in the stack, and the letter S puts a car above it. The $m$th output of the second word is made by the next X after the place $t + 1$, and no X lies between. At that X the top of the stack is a car that lies above $c$, so it is not $c$. So the two outputs differ at the position $m$. $\square$

**Theorem C2.2.2.1.7 (the number of orders of a stack, TAOCP exercise 2.2.1-4).** The number of orders of $1, 2, \ldots, n$ that a stack can make is
$$a_n = \frac{1}{n+1}\binom{2n}{n}.$$

Node: TAXG8DB7TE · Lean: Mathlib `catalan`

*Explanation.* By the previous theorem, $a_n$ is the number of admissible words, so the proof counts the words. The numbers $1, 1, 2, 5, 14, 42, 132, 429$ for $n = 0, 1, \ldots, 7$ are the Catalan numbers. Mathlib defines them as `catalan n`. This chapter does not name a lemma that links the two forms.

*Example.* For $n = 3$ the formula gives $\frac{1}{4}\binom{6}{3} = \frac{20}{4} = 5$. The five admissible words are SSSXXX, SSXSXX, SSXXSX, SXSSXX and SXSXSX, and they give the orders $321$, $231$, $213$, $132$ and $123$. The order $312$ is the only order of $1, 2, 3$ that the stack cannot make. For $n = 4$ the formula gives $\frac{70}{5} = 14$ of the $24$ orders.

*Proof.* There are $\binom{2n}{n}$ words with $n$ letters S and $n$ letters X. Count the words that are not admissible. Such a word has a first place where the counter $S - X$ is $-1$. Swap S and X in all letters up to and including that place. The prefix had one more X than S, so the new prefix has one more S than X, and the whole word gets $n + 1$ letters S and $n - 1$ letters X. Conversely, take a word with $n + 1$ letters S and $n - 1$ letters X. Its counter goes from $0$ to $2$ in steps of $1$, so it has a first place where the counter is $+1$. Swap the letters up to that place, and the counter at that place becomes $-1$ for the first time. The two maps undo each other. So the number of inadmissible words is $\binom{2n}{n+1} = \binom{2n}{n} \cdot \frac{n}{n+1}$, and
$$a_n = \binom{2n}{n} - \binom{2n}{n+1} = \binom{2n}{n}\left(1 - \frac{n}{n+1}\right) = \frac{1}{n+1}\binom{2n}{n}. \quad \square$$

**Theorem C2.2.2.1.8 (the forbidden pattern, TAOCP exercise 2.2.1-5).** A stack can turn $1\,2 \ldots n$ into $p_1 p_2 \ldots p_n$ if and only if there are no indices $i < j < k$ with $p_j < p_k < p_i$.

Node: TAM6K20G58 · Lean: not yet stated

*Explanation.* The three values form the pattern $3\,1\,2$: a large value, then a small one, then a middle one. A stack can never output a large car, then a small car, then a middle car, since the small and the middle car are both under the large car or before it, and the stack returns them in the reverse order of their input. The theorem makes the test for a given order easy to think about, and the next algorithm makes it easy to run.

*Example.* The order $2\,3\,1\,5\,4$ has no triple of this kind. The order $2\,5\,4\,1\,3$ has the triple $(p_2, p_4, p_5) = (5, 1, 3)$, and also $(4, 1, 3)$. So the first order is possible and the second is not. For $n = 4$ the ten orders with the pattern are $1423$, $2413$, $3124$, $3142$, $3412$, $4123$, $4132$, $4213$, $4231$ and $4312$, and $24 - 10 = 14$.

*Proof.* Suppose that a stack gives the order $p$ and that $i < j < k$ with $p_j < p_k < p_i$ exist. Cars enter in the order $1, 2, \ldots, n$, so when the car $p_i$ leaves, the cars $p_j$ and $p_k$, which are smaller, have entered already. Both are still in the stack, since they leave later. They entered in increasing order, so $p_k$ is above $p_j$, and $p_k$ must leave before $p_j$. This contradicts $j < k$. For the other half, assume that the order has no such triple and run the test of Algorithm 2.2.1-T below. If it fails, it fails at an output $v = p_m$ when the car $v$ is in the stack and a car $t > v$ lies above it. The car $t$ is not yet output, so $t = p_r$ with $r > m$. The car $t$ entered the stack because an earlier output $p_i$ with $i < m$ was larger than $t$ (the test enters cars only up to the wanted one). So $p_i > p_r > p_m$ with $i < m < r$, which is the forbidden pattern. $\square$

**Theorem C2.2.2.1.9 (the queue, TAOCP exercise 2.2.1-6).** A queue can give only one order of $1, 2, \ldots, n$, the order $1, 2, \ldots, n$ itself.

Node: TARN7HZWJN · Lean: not yet stated

*Explanation.* A queue keeps the order of its items. So it cannot permute. The exercise has rating 00 for this reason.

*Example.* Put $1, 2, 3$ into a queue with any mix of insertions and deletions that is legal. Item $1$ is inserted first, so it is at the front, and it is the first to leave. Then $2$ is the front, and so on. The output is $1, 2, 3$ for each mix.

*Proof.* Items enter in the order $1, \ldots, n$, and the front item is always the oldest item in the queue. So the item that leaves is the oldest item that has not left. By induction the $m$th item to leave is $m$. $\square$

**Result (the deques, TAOCP exercises 2.2.1-7 to 2.2.1-9).** Let $b_n$ be the number of orders of $1, \ldots, n$ that an input-restricted deque can make, and $c_n$ the number for an output-restricted deque. Let $g_n$ be the number for a general deque. Then $b_n = c_n$ for all $n$, and the values are in the table. For $n = 4$ the order $4132$ is possible with an input-restricted deque only, the order $4213$ with an output-restricted deque only, and the order $4231$ with neither of the two.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| stack $a_n$ | 1 | 2 | 5 | 14 | 42 | 132 | 429 |
| queue | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| input-restricted $b_n$ | 1 | 2 | 6 | 22 | 90 | 394 | 1806 |
| output-restricted $c_n$ | 1 | 2 | 6 | 22 | 90 | 394 | 1806 |
| deque $g_n$ | 1 | 2 | 6 | 24 | 116 | 634 | 3762 |

Node: TA0DAWW65S · Lean: not yet stated

*Explanation.* The values come from a search over all states of the run (the deque content, the next input car and the cars output so far), done by python for this chapter. The proof of $b_n = c_n$ is in the X1 solution of exercise 9: a run on one kind of deque, read backward in time and with the cars renamed, is a run on the other kind. The general deque makes all $24$ orders for $n = 4$, and it misses $4$ of the $120$ orders for $n = 5$. These are $5\,1\,3\,2\,4$, $5\,1\,3\,4\,2$, $5\,2\,3\,1\,4$ and $5\,2\,3\,4\,1$. No simple closed form for $g_n$ is known, and the question is open (the exercise has rating 48).

*Example.* The order $4132$ with an input-restricted deque that takes items in at the right end only: insert $1$, $2$, $3$, $4$ to get $[1, 2, 3, 4]$. Delete from the right to output $4$. Delete from the left to output $1$. Delete from the right to output $3$, and then $2$. The output is $4, 1, 3, 2$. The order $4213$ with an output-restricted deque that takes items out at the left end only: insert $1$ to get $[1]$; insert $2$ at the left to get $[2, 1]$; insert $3$ at the right to get $[2, 1, 3]$; insert $4$ at the left to get $[4, 2, 1, 3]$. Delete four times at the left to output $4, 2, 1, 3$.

### Algorithms and programs

**Algorithm C2.2.2.1.10 (can a stack make this order, TAOCP Section 2.2.1, exercise 2.2.1-5).** The input is an order $p_1 \ldots p_n$ of $1, \ldots, n$. The output is "yes" with the code word of S and X, or "no".

Node: 2.2.1-alg-test · Lean: not yet stated

*The idea.* Read the wanted outputs one at a time. For the wanted car $v$, move input cars into the stack until $v$ is at the top. If $v$ is already in the stack but not at the top, the order is not possible. Else delete $v$.

*The steps.*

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

*Invariant.* At the start of each pass of the loop on $m$, the stack holds, from the bottom to the top, an increasing list of cars from $1, \ldots, \text{next} - 1$ that are not yet output, and it holds all of them. The cars $\text{next}, \ldots, n$ are still on the input. The loop on `next` keeps the stack increasing, since each car pushed is larger than all cars in the stack.

*A worked run, a possible order.* The order is $p = 2\,3\,1\,5\,4$. Each row is the state after the pass for the wanted car.

| $m$ | $v$ | Moves | Stack, bottom to top | next | word |
|---|---|---|---|---|---|
| start | | | empty | 1 | |
| 1 | 2 | insert 1, insert 2, delete 2 | 1 | 3 | SSX |
| 2 | 3 | insert 3, delete 3 | 1 | 4 | SSXSX |
| 3 | 1 | delete 1 | empty | 4 | SSXSXX |
| 4 | 5 | insert 4, insert 5, delete 5 | 4 | 6 | SSXSXXSSX |
| 5 | 4 | delete 4 | empty | 6 | SSXSXXSSXX |

The answer is "yes" with the word $\mathrm{SSXSXXSSXX}$, which is admissible.

*A worked run, an impossible order.* The order is $p = 2\,5\,4\,1\,3$.

| $m$ | $v$ | Moves | Stack, bottom to top | next | Result |
|---|---|---|---|---|---|
| start | | | empty | 1 | |
| 1 | 2 | insert 1, insert 2, delete 2 | 1 | 3 | |
| 2 | 5 | insert 3, 4, 5, delete 5 | 1, 3, 4 | 6 | |
| 3 | 4 | delete 4 | 1, 3 | 6 | |
| 4 | 1 | none | 1, 3 | 6 | top is 3, not 1: "no" |

The failure shows the pattern. The car $3$ is above $1$ in the stack, and $3$ is not yet output. The car $3$ entered because an earlier output ($5$ or $4$) was larger than $3$. So the triple $(5, 1, 3)$ is of the form of the theorem.

*Correctness.* The test makes the only moves that can lead to the wanted car. Cars enter in increasing order, so the car $v$ can leave only when it is at the top. If it is in the stack and not at the top, a car above it must leave first, which is not what the order asks. If it is not in the stack, it is on the input and the test moves cars in until it is on the top. The loop ends, since each pass of the inner loop moves one car and each outer pass deletes one car.

*Cost.* The test inserts each car at most once and deletes each car at most once, so it does at most $2n$ stack operations, whatever the order. The condition of the inner loop is tested once before each insertion and once more for each wanted car, so at most $2n$ times, and the test after the loop runs at most $n$ times. So the time is $O(n)$. The two runs above use $10$ and $8$ stack operations.

**Algorithm C2.2.2.1.11 (a queue from two stacks, TAOCP exercise 2.2.1-14).** The input is a series of insertions $Q \Leftarrow x$ and deletions $x \Leftarrow Q$. The output is the same as for a queue. The program has two stacks, IN and OUT, and both are empty at the start.

Node: TAENC08N5Q · Lean: not yet stated

*The idea.* New items go on IN. Items leave from OUT. When OUT is empty and a deletion comes, move all items from IN to OUT one by one. This reverses their order, so the oldest item is then on the top of OUT.

*The steps.*

```text
Insert(x):  IN <= x
Delete():
  D1: if OUT is empty:
        while IN is not empty: y <= IN; OUT <= y
  D2: if OUT is empty: error (the queue is empty)
  D3: x <= OUT; return x
```

*Invariant.* The queue, from the front to the rear, is the list OUT read from the top to the bottom, followed by the list IN read from the bottom to the top. Insert changes the end of that list, and a move from IN to OUT does not change the list.

*A worked run.* The operations are: insert $a$, insert $b$, delete, insert $c$, delete, delete, insert $d$, delete. Each row is the state after the operation. IN and OUT are shown from the bottom to the top.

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

The outputs are $a, b, c, d$, the order of the insertions, as for a queue.

*Correctness.* The invariant holds at the start, with both stacks empty. A move of one item from IN to OUT takes the top of IN, which is the newest item of IN, and puts it on the top of OUT. When all items have moved, OUT holds them with the oldest on the top, and then the list in the invariant is the same as before. The deletion takes the top of OUT, which is the front of the queue.

*Cost.* An item is inserted on IN once, moved at most once and deleted from OUT once, so it takes part in at most four stack operations (insert on IN, delete from IN, insert on OUT, delete from OUT). So $m$ queue operations with $n \le m$ insertions cost at most $4n$ stack operations in all, though one deletion alone can cost $2 \cdot$ (the size of IN) $+ 1$ stack operations. The run above has $4$ items and $4$ moves.

### The exercises

The table has the 14 exercises of Section 2.2.1. The Markers column has the symbols of the book (▶ for a recommended exercise, M for mathematics, HM for higher mathematics).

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

Exercises 1 and 6 are quick checks of the definitions. Exercises 2 and 3 introduce the code of S and X, and this chapter proves the answer of exercise 3. Exercises 4 and 5 are the two theorems above. Exercises 7 to 9 compare the restricted deques, and the table above shows the counts. Exercise 8 asks if a general deque can make all orders. For $n \le 4$ it can, and for $n = 5$ it misses the four orders listed. Exercises 10 and 11 count the orders of an output-restricted deque by a code of its own and by a generating function. Exercise 12 asks for the growth of $a_n$ and $b_n$. Exercise 13 is open: the number $g_n$ of orders of a general deque has no known closed form, and the table above gives the first seven values. Exercise 14 is the queue from two stacks.

### Lean

The repository tamnd/taocp-lean has no declaration for Chapter 2 yet, so nothing here is stated in Lean. Mathlib defines the Catalan numbers as `catalan n`, and the theorem above would say that the number of stack orders of $n$ cars equals `catalan n`. A formal model needs the three objects of the proofs: a word of S and X, the run of a stack on it, and the output order. Then "admissible" is a property of the word, and the theorems are statements about the map from admissible words to orders. The statements are not stated yet.

### Notes and history

The railway picture of a stack is due to E. W. Dijkstra. Many names exist for the same lists. The stack is also the push-down list, the cellar and the LIFO list, and the queue is also the FIFO list. A deque is a "double ended queue", and it is pronounced like "deck". The count $a_n$ is the Catalan number named for Eugene Catalan. L. Euler found them for the problem of the cuts of a polygon into triangles, and Section 2.3.4.4 of the book meets the same numbers for binary trees. The forbidden pattern $3\,1\,2$ is an early example of a "pattern avoiding" class of orders, a topic that has its own literature today. The $O(n)$ algorithm of Rosenstiehl and Tarjan, which the book quotes in exercise 13, decides in linear time if a given order is possible for a general deque.
