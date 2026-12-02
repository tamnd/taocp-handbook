---
title: Nodes, fields and links
follows: "2.1"
nodes: [2.1-(1), 2.1-(4), 2.1-(6), 2.1-(7), Algorithm 2.1A, Algorithm 2.1B, Program 2.1A]
sources: [Knu97]
reads_with: []
requires: [C1.1.3.1, C1.1.3.2, P7]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Nodes, fields and links

### Overview

Chapter 2 is about the tables of information that a program keeps: a plain list, a grid, a tree, a net of many connections. Two questions come up at once. How should such a table sit in the memory of a machine, and how can a program build it, change it and read it with few operations? Section 2.1 does not answer them yet; it supplies the words in which every later answer is given (node, field, link, null link, link variable) and a notation for fields, and it tries them out on a pile of playing cards. Its programs are written in MIX, the machine of Section 1.3.1 with the assembly language of Section 1.3.2, both covered in C1, and they are short on purpose: their job is to show the exact layout of a node in memory and what each access costs.

### The ideas

Start with the smallest useful table, a pile of playing cards. A card needs a few facts (its suit, its rank, whether it lies face up), a name for printing, and some way to say which card lies beneath it. So memory is cut into nodes, a node being a group of consecutive words, and each node is cut into named parts called fields. In the example of the section a card takes two words. The first word holds the fields NEXT, TAG, SUIT and RANK, and the second holds a five-character name, TITLE. The layout of the first word below is chosen for this chapter: NEXT takes the sign and bytes 1 and 2, TAG takes byte 3, SUIT byte 4 and RANK byte 5.

| Word | Sign and byte 1, 2 | Byte 3 | Byte 4 | Byte 5 |
|---|---|---|---|---|
| first word | NEXT, field (0:2) | TAG, field (3:3) | SUIT, field (4:4) | RANK, field (5:5) |
| second word | TITLE, field (1:5) | | | |

The field NEXT is what makes the table more than a heap of cards. The address of a node is the address of its first word, and this address, also called a link, a pointer or a reference, can itself be stored in a field of another node. So a node need not lie beside its successor; it only has to know where the successor is. That is the main idea of the whole chapter. One more value is needed for the end of a chain: the null link $\Lambda$, which means "no node". In MIX it is the number $0$, because no node is ever placed at address $0$.

Here is a pile of three cards at addresses 1204, 905 and 2100, with the card at 1204 on top and each card holding the address of the card below it. TAG $=1$ means face down and TAG $=0$ face up, SUIT is 1, 2, 3 or 4 for clubs, diamonds, hearts or spades, and RANK runs from 1 for the ace to 13 for the king.

| Address | NEXT | TAG | SUIT | RANK | TITLE | The card |
|---|---|---|---|---|---|---|
| 1204 | 905 | 1 | 3 | 7 | ` 7 H` | seven of hearts, face down, the top |
| 905 | 2100 | 0 | 4 | 12 | `12 S` | queen of spades, face up |
| 2100 | 0 | 0 | 1 | 2 | ` 2 C` | two of clubs, face up, the bottom |

The variable TOP holds $1204$, and the $0$ in the last row is $\Lambda$. Algorithms never need the addresses themselves, so the same pile is better drawn as arrows:

```text
TOP --> [ 7 H | face down ] --> [ 12 S | face up ] --> [ 2 C | face up ] --> Λ
          at 1204                at 905                 at 2100
```

To reach a field the program goes through a link. The notation $\mathrm{F}(L)$ means the field F of the node at address $L$, so for the pile above $\mathrm{RANK}(905) = 12$, $\mathrm{SUIT}(\mathrm{TOP}) = 3$, $\mathrm{NEXT}(\mathrm{TOP}) = 905$ and $\mathrm{RANK}(\mathrm{NEXT}(\mathrm{TOP})) = 12$. The expression $\mathrm{F}(L)$ is a variable only when $L \ne \Lambda$, and the bare name F has no value at all.

The notation also hides a trap. In an algorithm, TOP means the value of the variable, the address of the top card. In MIX assembly language, TOP means the address of the word that holds that value. So `LDA TOP` brings the address of the top card into register A, while `LDA TOP(NEXT)` takes a field of the word named TOP, which is not a node at all. To read $\mathrm{NEXT}(\mathrm{TOP})$ the program must first load TOP into an index register and then use the register as the address: `LD1 TOP` and `LDA 0,1(NEXT)`. Confusing the two readings is the commonest mistake of a beginner with linked memory.

### Definitions, results and proofs

Each word of the vocabulary is a promise about memory, and later algorithms rely on exactly these promises and on nothing else. The first definition says what a program may assume about a node.

**Definition C2.2.1.1 (node, field, address, link; TAOCP eq. 2.1(1)).** A node is a block of $c \ge 1$ consecutive words of memory. It is cut into named fields. A field is a part of a word, given by a pair of bytes $(l\!:\!r)$ of MIX, or a whole word. The address of the node is the address of its first word. A value that is an address of a node is a link. The link $\Lambda$ is a value that is not the address of any node.

Node: 2.1-(1) · Lean: not yet stated

Because a field is an exact part of a word, one MIX instruction can load, store or compare it. Because a link is a number, it fits in a field like any other number. The null link needs only one property, that it differs from every address of a node, and a program keeps this true by never placing a node at address $0$.

As an example, take the card at 905, which has NEXT $= 2100$. In base 64, $2100 = 32 \cdot 64 + 52$, so bytes 1 and 2 of its first word are 32 and 52. With TAG $= 0$, SUIT $= 4$ and RANK $= 12$, the first word is $+\;32\;52\;0\;4\;12$. The second word holds the five characters of TITLE, padded with blanks, and the card is the queen of spades.

A field name such as RANK says which part of a word is meant, but not which card. An algorithm has to say both, and the next definition gives it a way.

**Definition C2.2.1.2 (a field through a link, TAOCP eq. 2.1(4)).** Let F be a field name and $L \ne \Lambda$ a link. Then $\mathrm{F}(L)$ is the field F of the node at address $L$, and it is a variable: it can be read and it can be set. When $L = \Lambda$, $\mathrm{F}(L)$ is not defined. A link variable is a variable whose value is a link. All references to nodes go through link variables, or through link fields of nodes.

Node: 2.1-(4) · Lean: not yet stated

Inside the machine, $\mathrm{F}(L)$ is the part F of the words at $L, L+1, \ldots$, so the notation hides the address arithmetic. It also limits what an algorithm may say: it can set $\mathrm{NEXT}(P) \leftarrow Q$, which changes the pile, but it cannot talk about NEXT alone.

On the pile of the table, $\mathrm{SUIT}(\mathrm{NEXT}(\mathrm{TOP})) = \mathrm{SUIT}(905) = 4$, spades, and $\mathrm{NEXT}(\mathrm{NEXT}(\mathrm{NEXT}(\mathrm{TOP}))) = \mathrm{NEXT}(\mathrm{NEXT}(905)) = \mathrm{NEXT}(2100) = \Lambda$. One more application of NEXT would be undefined: $\mathrm{NEXT}(\mathrm{NEXT}(\mathrm{NEXT}(\mathrm{NEXT}(\mathrm{TOP}))))$ asks for a field of $\Lambda$, which is exactly the situation that a program must test for before it walks down a chain.

Sometimes an algorithm wants to hold a whole card in a variable, to look at it while the pile changes. The next definition allows this.

**Definition C2.2.1.3 (a variable that holds a whole node, TAOCP eq. 2.1(6)).** Let NODE be a field specification that covers a whole node. The assignment $\mathrm{CARD} \leftarrow \mathrm{NODE}(L)$ sets the variable CARD to the whole contents of the node at $L$. Then $\mathrm{SUIT}(\mathrm{CARD})$ is the suit field of the copy, and CARD is not a link.

Node: 2.1-(6) · Lean: not yet stated

The fields of such a variable are read with the same notation as the fields of a node in memory, but its own address does not matter. It is a copy, so a later change to the card in the pile leaves CARD alone.

One change to the pile shows the difference between a copy and a link. After $\mathrm{CARD} \leftarrow \mathrm{NODE}(905)$ on the pile above, $\mathrm{RANK}(\mathrm{CARD}) = 12$ and $\mathrm{NEXT}(\mathrm{CARD}) = 2100$. Now set $\mathrm{RANK}(905) \leftarrow 11$. Then $\mathrm{RANK}(905) = 11$, but $\mathrm{RANK}(\mathrm{CARD}) = 12$ still.

The copy needs a meaning in terms of words, and the last definition of the section gives one.

**Definition C2.2.1.4 (the whole-node copy as word copies, TAOCP eq. 2.1(7)).** If a node has $c$ words, the assignment $\mathrm{CARD} \leftarrow \mathrm{NODE}(L)$ means the $c$ assignments $\mathrm{CONTENTS}(\mathrm{LOC}(\mathrm{CARD}) + j) \leftarrow \mathrm{CONTENTS}(L + j)$ for $0 \le j < c$. Here $\mathrm{CONTENTS}(A)$ is the full word at address $A$, and $\mathrm{LOC}(V)$ is the address of the cell that holds the variable $V$.

Node: 2.1-(7) · Lean: not yet stated

This ties the notation to the machine. For a variable $V$ in one full word, $\mathrm{CONTENTS}(\mathrm{LOC}(V)) = V$, but the reverse equation $\mathrm{LOC}(\mathrm{CONTENTS}(V)) = V$ does not hold in general; Exercise 2.1-2 asks when it does.

For a node of $c = 2$ words at address $905$, the copy sets two words, $\mathrm{CONTENTS}(\mathrm{LOC}(\mathrm{CARD}))$ from $\mathrm{CONTENTS}(905)$ and $\mathrm{CONTENTS}(\mathrm{LOC}(\mathrm{CARD}) + 1)$ from $\mathrm{CONTENTS}(906)$. If CARD is stored at addresses $3500$ and $3501$, the two MIX word moves go from $905$ to $3500$ and from $906$ to $3501$.

### Algorithms and programs

With the notation in place, the simplest thing to do with the pile is to add a card on top. The order of the two assignments matters, and the algorithm is a good place to see why.

**Algorithm C2.2.1.5 (put a card face up on the pile, TAOCP Algorithm 2.1A).** The input is a pile with the link variable TOP and a new card node whose address is NEWCARD. The output is the pile with the new card on top and face up. The pile may be empty, with $\mathrm{TOP} = \Lambda$.

Node: Algorithm 2.1A · Lean: not yet stated

The new card must point to the old top, and TOP must point to the new card. If TOP were changed first, the address of the old top would be lost, so the pointer from the new card is set first.

```text
PutOnTop(NEWCARD):
  NEXT(NEWCARD) := TOP        -- A1: the new card points to the old top
  TOP := NEWCARD              -- A2: the pile starts at the new card
  TAG(TOP) := 0               -- A3: face up
```

Let the pile be the three cards of the table, and let the new card be the ace of diamonds, stored at address 3000 with leftover contents $\mathrm{NEXT}(3000) = 777$ and $\mathrm{TAG}(3000) = 1$. Each row shows the state after the step.

| Step | TOP | NEXT(3000) | TAG(3000) | The pile from TOP |
|---|---|---|---|---|
| start | 1204 | 777 | 1 | 1204, 905, 2100 |
| A1 | 1204 | 1204 | 1 | 1204, 905, 2100 |
| A2 | 3000 | 1204 | 1 | 3000, 1204, 905, 2100 |
| A3 | 3000 | 1204 | 0 | 3000, 1204, 905, 2100 |

Between A1 and A2 the pile is still the old one and the new card hangs outside it. A2 is the step that makes the new card the top, and the leftover value $777$ is overwritten at A1, so it does no harm.

The correctness proof uses one invariant. After A1, the chain from NEWCARD by NEXT is NEWCARD followed by the chain from TOP. After A2 the chain from TOP is NEWCARD followed by the old pile, which is what the algorithm promises. Step A3 changes only the field TAG of the new top. If TOP is $\Lambda$ at the start, A1 sets $\mathrm{NEXT}(\mathrm{NEWCARD}) = \Lambda$ and the pile has one card, so the empty pile needs no special case. The algorithm has three steps and no loop, so it stops, and it does three assignments whatever the size of the pile.

In MIX the three assignments become five instructions.

**Program C2.2.1.6 (put a card face up on the pile, TAOCP Program 2.1A).** The program uses the fields as defined above. It has no test and its time does not depend on the pile.

Node: Program 2.1A · Lean: not yet stated

```text
NEXT  EQU  0:2
TAG   EQU  3:3
      LD1  NEWCARD      the new card, held in rI1
      LD2  TOP          the old top, held in rI2
      ST2  0,1(NEXT)    the new card points to the old top
      ST1  TOP          the new card is the top
      STZ  0,1(TAG)     face up
```

Register I1 holds the link to the new card and register I2 the old top. The old top goes into an index register rather than rA, so that rA stays free for the caller. Each of the five instructions loads or stores one word, and each takes 2 units of time in MIX, so the total is $5 \cdot 2 = 10u$. The instruction `ST2 0,1(NEXT)` stores the sign and the two low bytes of rI2 into the field $(0\!:\!2)$ of the word at address $\mathrm{rI1} + 0$, and `STZ 0,1(TAG)` stores zero into byte 3 of the same word. The word TOP holds an address in its bytes 4 and 5 with the sign $+$, so `LD2 TOP` gives rI2 the link, and the value stored is the correct one.

The columns of the next table show the registers and the words after each instruction, for the same pile and the new card at 3000.

| After | rI1 | rI2 | NEXT(3000) | TOP | TAG(3000) |
|---|---|---|---|---|---|
| start | ? | ? | 777 | 1204 | 1 |
| `LD1 NEWCARD` | 3000 | ? | 777 | 1204 | 1 |
| `LD2 TOP` | 3000 | 1204 | 777 | 1204 | 1 |
| `ST2 0,1(NEXT)` | 3000 | 1204 | 1204 | 1204 | 1 |
| `ST1 TOP` | 3000 | 1204 | 1204 | 3000 | 1 |
| `STZ 0,1(TAG)` | 3000 | 1204 | 1204 | 3000 | 0 |

The second algorithm walks down the pile instead of changing it, and so it shows what a loop over a chain looks like.

**Algorithm C2.2.1.7 (count the cards of the pile, TAOCP Algorithm 2.1B).** The input is the link variable TOP. The output is the integer $N$, the number of cards of the pile.

Node: Algorithm 2.1B · Lean: not yet stated

Walk down the pile by NEXT, adding one to a counter for each card, until the link is $\Lambda$.

```text
CountCards():
  N := 0; X := TOP            -- B1
  while X != Λ:               -- B2: stop when the link is null
    N := N + 1; X := NEXT(X)  -- B3: count a card, go down one card
  return N
```

Run it on the pile of three cards, before the new card is put on. Each row is the state after the step.

| Step | N | X | Next step |
|---|---|---|---|
| B1 | 0 | 1204 | B2 |
| B2 (X is not $\Lambda$) | 0 | 1204 | B3 |
| B3 | 1 | 905 | B2 |
| B2 | 1 | 905 | B3 |
| B3 | 2 | 2100 | B2 |
| B2 | 2 | 2100 | B3 |
| B3 | 3 | $\Lambda$ | B2 |
| B2 ($X = \Lambda$) | 3 | $\Lambda$ | stop |

The invariant at step B2 is that $N$ cards have been passed and $X$ is the link to the card after them, so the pile has $N$ plus the length of the chain from $X$ cards. At B1 it holds with $N = 0$ and $X = \mathrm{TOP}$. Step B3 adds one to $N$ and moves $X$ down by one card, so the invariant holds again. When $X = \Lambda$ the chain from $X$ is empty, so $N$ is the number of cards. For a finite pile with no loop the algorithm stops, since $X$ moves down one card in each pass.

For a pile of $k$ cards, B1 runs once, B2 runs $k+1$ times and B3 runs $k$ times. The run above has $k = 3$: one B1, four B2 and three B3.

In MIX the counter $N$ lives in rI3 and the link $X$ in rI1, with the names TOP and NEXT as in Program 2.1A.

```text
      ENT3 0            B1: N <- 0
      LD1  TOP              X <- TOP
      J1Z  DONE         B2: if X = Λ, stop
LOOP  INC3 1            B3: N <- N + 1
      LD1  0,1(NEXT)        X <- NEXT(X)
      J1NZ LOOP         B2: if X != Λ, repeat
DONE  ...               rI3 = number of cards
```

The first three instructions run once and take 1, 2 and 1 units. The loop body takes $1 + 2 + 1 = 4$ units each time, so for $k$ cards the total is $4 + 4k$ units. The pile of three cards takes $16u$, the pile of four cards (after the new card is put on top) takes $20u$, and an empty pile takes $4u$, because `J1Z DONE` jumps at once.

### The exercises

Exercises 1, 6 and 7 test the notation and take a minute each, but Exercise 7 deserves more than a minute: it is the trap of the two meanings of a name in its plainest form, `LDA TOP(NEXT)` against `LD1 TOP` and `LDA 0,1(NEXT)`, so do it before writing any MIX with links. Exercise 2 settles when the reverse equation $\mathrm{LOC}(\mathrm{CONTENTS}(V)) = V$ holds, the question left open after Definition C2.2.1.4. Exercises 3 to 5 vary Algorithm 2.1A, and they grow harder in a way that teaches: removing the top card simply undoes the algorithm, putting a card face down at the bottom of a pile that may be empty brings back the special case that Algorithm 2.1A avoided, and removing the bottom card needs a walk down the pile with a trailing link, as in Algorithm 2.2.4A. Exercises 8 and 9 are programs; the MIX code for Algorithm 2.1B above is most of Exercise 8, and Exercise 9, which prints the card names with parentheses around the face down cards, joins that walk to the field access of Program 2.1A.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.1-1 | 04 | | K3 | not yet stated | X1, Exercise 2.1-1 |
| 2.1-2 | 10 | | K3 | not yet stated | X1, Exercise 2.1-2 |
| 2.1-3 | 11 | | K5 | not yet stated | X1, Exercise 2.1-3 |
| 2.1-4 | 18 | | K5 | not yet stated | X1, Exercise 2.1-4 |
| 2.1-5 | 21 | ▶ | K5 | not yet stated | X1, Exercise 2.1-5 |
| 2.1-6 | 06 | | K2 | not yet stated | X1, Exercise 2.1-6 |
| 2.1-7 | 04 | ▶ | K2 | not yet stated | X1, Exercise 2.1-7 |
| 2.1-8 | 18 | ▶ | K6 | not yet stated | X1, Exercise 2.1-8 |
| 2.1-9 | 23 | | K6 | not yet stated | X1, Exercise 2.1-9 |

### Lean

The Lean development has a model of MIX, but nothing yet about the linked structures of Chapter 2, so none of the results of this section is stated formally. The section is mostly notation and two algorithms of three steps, so little would be lost: the only statements worth proving are that Algorithm 2.1A leaves the chain NEWCARD followed by the old chain, and that Algorithm 2.1B returns the length of the chain. A model for them would treat memory as a finite map from addresses to nodes, with $0$ outside its domain, and state both claims about that map.

### Notes and history

The idea of the link goes back to A. Newell, J. C. Shaw and H. A. Simon, who used it in the middle of the 1950s for the lists of their information processing languages and the logic theory program. J. McCarthy's language LISP made it common. The book stresses that a programmer needs no system of Lists to use linked memory: the techniques of this chapter apply in assembly language, or in any language with addresses or references. The null link is written $\Lambda$ in the book, and it appears as `null`, `nil` or a zero pointer in a language with references and as the number $0$ in MIX.

The layout of the cards in this chapter differs from the one in the book, which puts the link NEXT in bytes 4 and 5 and the tag, suit and rank in bytes 1 to 3. Here NEXT takes the sign and bytes 1 and 2. Comparing the two shows that only the access pattern matters: a field is a pair $(l\!:\!r)$, and its name in a program is a matter of an `EQU`.
