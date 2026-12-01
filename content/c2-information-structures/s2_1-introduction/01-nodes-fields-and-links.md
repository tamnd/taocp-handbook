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

Section 2.1 of TAOCP says what Chapter 2 is about: the tables of information that a program keeps, and the relations between the items of a table. A table can be a plain list, a grid, a tree or a net of many links. The chapter studies how to store such a table in the memory of a machine, and how to build, change and read it with few operations. The section gives the vocabulary (node, field, link, null link, link variable) and the notation for fields. It uses MIX, the machine of Section 1.3.1, and its assembly language of Section 1.3.2, both explained in C1. The MIX programs are short, and their main use is to show the exact layout of each node in memory and the cost of each access.

### The ideas

**A table is a set of nodes.** A node is a group of consecutive words of memory. It is cut into named parts, the fields. In the simplest case a node is one word with one field. In the example of the section, a node stands for one playing card and takes two words. The first word holds the fields NEXT, TAG, SUIT and RANK. The second word holds a five-character name, TITLE. This chapter uses a layout of its own for the first word, so that the reader does not mix it with another one. The field NEXT takes the sign and the first two bytes, the field TAG takes byte 3, the field SUIT takes byte 4 and the field RANK takes byte 5.

| Word | Sign and byte 1, 2 | Byte 3 | Byte 4 | Byte 5 |
|---|---|---|---|---|
| first word | NEXT, field (0:2) | TAG, field (3:3) | SUIT, field (4:4) | RANK, field (5:5) |
| second word | TITLE, field (1:5) | | | |

**The address of a node is the address of its first word.** The address is also called a link, a pointer or a reference. A link can be stored in a field of another node. This is the main idea of the chapter: a node does not need to lie next to the node that follows it, since it can hold the address of that node. The special value $\Lambda$, the null link, means "no node". In MIX it is the number $0$, because no node is ever placed at address $0$.

**A pile of cards shows the idea.** Let a pile of three cards be stored at addresses 1204, 905 and 2100. The card at 1204 is the top of the pile. Each card holds the address of the card below it. Here TAG $=1$ means face down and TAG $=0$ means face up. SUIT is 1, 2, 3 or 4 for clubs, diamonds, hearts or spades. RANK is 1 to 13 for ace to king.

| Address | NEXT | TAG | SUIT | RANK | TITLE | The card |
|---|---|---|---|---|---|---|
| 1204 | 905 | 1 | 3 | 7 | ` 7 H` | seven of hearts, face down, the top |
| 905 | 2100 | 0 | 4 | 12 | `12 S` | queen of spades, face up |
| 2100 | 0 | 0 | 1 | 2 | ` 2 C` | two of clubs, face up, the bottom |

The variable TOP holds $1204$. The number $0$ in the last row is $\Lambda$. The same pile as a picture of arrows, where the memory addresses disappear because the algorithms do not need them:

```text
TOP --> [ 7 H | face down ] --> [ 12 S | face up ] --> [ 2 C | face up ] --> Λ
          at 1204                at 905                 at 2100
```

**A field is read through a link.** The notation $\mathrm{F}(L)$ means the field F of the node at address $L$. With the pile above, $\mathrm{RANK}(905) = 12$, $\mathrm{SUIT}(\mathrm{TOP}) = 3$, $\mathrm{NEXT}(\mathrm{TOP}) = 905$ and $\mathrm{RANK}(\mathrm{NEXT}(\mathrm{TOP})) = 12$. The expression $\mathrm{F}(L)$ is a variable only when $L \ne \Lambda$. The name F alone has no value.

**Two meanings of one name.** In an algorithm the name TOP means the value of the variable, the address of the top card. In MIX assembly language the name TOP means the address of the word that holds that value. So the instruction `LDA TOP` brings the address of the top card into register A. The instruction `LDA TOP(NEXT)` brings a field of the word named TOP, which is not a node at all. To read $\mathrm{NEXT}(\mathrm{TOP})$ the program first loads TOP into an index register and then uses the register as the address: `LD1 TOP` and `LDA 0,1(NEXT)`. This is the most common error of a beginner with linked memory.

### Definitions, results and proofs

**Definition C2.2.1.1 (node, field, address, link; TAOCP eq. 2.1(1)).** A node is a block of $c \ge 1$ consecutive words of memory. It is cut into named fields. A field is a part of a word, given by a pair of bytes $(l\!:\!r)$ of MIX, or a whole word. The address of the node is the address of its first word. A value that is an address of a node is a link. The link $\Lambda$ is a value that is not the address of any node.

Node: 2.1-(1) · Lean: not yet stated

*Explanation.* The definition says what a program may assume about a node. A field is an exact part of a word, so a program can load, store and compare it with one instruction of MIX. A link is a number, so it is stored in a field like any other number. The only property that the null link needs is that it differs from every address of a node. A program keeps this true by not putting a node at address $0$.

*Example.* The card at 905 has NEXT $= 2100$. In base 64, $2100 = 32 \cdot 64 + 52$, so the bytes 1 and 2 of its first word are 32 and 52. With TAG $= 0$, SUIT $= 4$ and RANK $= 12$, the first word is $+\;32\;52\;0\;4\;12$. The second word holds the five characters of TITLE, padded with blanks. The card is the queen of spades.

**Definition C2.2.1.2 (a field through a link, TAOCP eq. 2.1(4)).** Let F be a field name and $L \ne \Lambda$ a link. Then $\mathrm{F}(L)$ is the field F of the node at address $L$, and it is a variable: it can be read and it can be set. When $L = \Lambda$, $\mathrm{F}(L)$ is not defined. A link variable is a variable whose value is a link. All references to nodes go through link variables, or through link fields of nodes.

Node: 2.1-(4) · Lean: not yet stated

*Explanation.* The notation hides the address arithmetic. Inside the machine, $\mathrm{F}(L)$ is the part F of the words at $L, L+1, \ldots$. The notation also fixes what the algorithms may do: they can set $\mathrm{NEXT}(P) \leftarrow Q$, and this changes the pile. They cannot talk about NEXT alone.

*Example.* Take the pile of the table above. $\mathrm{SUIT}(\mathrm{NEXT}(\mathrm{TOP})) = \mathrm{SUIT}(905) = 4$, spades. $\mathrm{NEXT}(\mathrm{NEXT}(\mathrm{NEXT}(\mathrm{TOP}))) = \mathrm{NEXT}(\mathrm{NEXT}(905)) = \mathrm{NEXT}(2100) = \Lambda$. The expression $\mathrm{NEXT}(\mathrm{NEXT}(\mathrm{NEXT}(\mathrm{NEXT}(\mathrm{TOP}))))$ is not defined: it asks for a field of $\Lambda$.

**Definition C2.2.1.3 (a variable that holds a whole node, TAOCP eq. 2.1(6)).** Let NODE be a field specification that covers a whole node. The assignment $\mathrm{CARD} \leftarrow \mathrm{NODE}(L)$ sets the variable CARD to the whole contents of the node at $L$. Then $\mathrm{SUIT}(\mathrm{CARD})$ is the suit field of the copy, and CARD is not a link.

Node: 2.1-(6) · Lean: not yet stated

*Explanation.* A variable that holds a whole node is a convenience for algorithms. Its fields are read with the same notation as the fields of a node in memory, but its own address is irrelevant. It is a copy, so a later change to the card in the pile does not change CARD.

*Example.* After $\mathrm{CARD} \leftarrow \mathrm{NODE}(905)$ with the pile above, $\mathrm{RANK}(\mathrm{CARD}) = 12$ and $\mathrm{NEXT}(\mathrm{CARD}) = 2100$. Now set $\mathrm{RANK}(905) \leftarrow 11$. Then $\mathrm{RANK}(905) = 11$ and $\mathrm{RANK}(\mathrm{CARD}) = 12$ still.

**Definition C2.2.1.4 (the whole-node copy as word copies, TAOCP eq. 2.1(7)).** If a node has $c$ words, the assignment $\mathrm{CARD} \leftarrow \mathrm{NODE}(L)$ means the $c$ assignments $\mathrm{CONTENTS}(\mathrm{LOC}(\mathrm{CARD}) + j) \leftarrow \mathrm{CONTENTS}(L + j)$ for $0 \le j < c$. Here $\mathrm{CONTENTS}(A)$ is the full word at address $A$, and $\mathrm{LOC}(V)$ is the address of the cell that holds the variable $V$.

Node: 2.1-(7) · Lean: not yet stated

*Explanation.* This ties the notation to the machine. For a variable $V$ in one full word, $\mathrm{CONTENTS}(\mathrm{LOC}(V)) = V$. The reverse equation $\mathrm{LOC}(\mathrm{CONTENTS}(V)) = V$ does not hold in general. Exercise 2.1-2 asks when it holds.

*Example.* A node of $c = 2$ words is at address $905$. The copy sets two words, $\mathrm{CONTENTS}(\mathrm{LOC}(\mathrm{CARD}))$ from $\mathrm{CONTENTS}(905)$, and $\mathrm{CONTENTS}(\mathrm{LOC}(\mathrm{CARD}) + 1)$ from $\mathrm{CONTENTS}(906)$. If CARD is stored at addresses $3500$ and $3501$, the two MIX word moves are from $905$ to $3500$ and from $906$ to $3501$.

### Algorithms and programs

**Algorithm C2.2.1.5 (put a card face up on the pile, TAOCP Algorithm 2.1A).** The input is a pile with the link variable TOP and a new card node whose address is NEWCARD. The output is the pile with the new card on top and face up. The pile may be empty, with $\mathrm{TOP} = \Lambda$.

Node: Algorithm 2.1A · Lean: not yet stated

*The idea.* The new card must point to the old top, and TOP must point to the new card. The order matters. If TOP is changed first, the address of the old top is lost.

*The steps.*

```text
PutOnTop(NEWCARD):
  NEXT(NEWCARD) := TOP        -- A1: the new card points to the old top
  TOP := NEWCARD              -- A2: the pile starts at the new card
  TAG(TOP) := 0               -- A3: face up
```

*A worked run.* The pile is the three cards of the table. The new card is the ace of diamonds, stored at address 3000 with the old garbage $\mathrm{NEXT}(3000) = 777$ and $\mathrm{TAG}(3000) = 1$. Each row shows the state after the step.

| Step | TOP | NEXT(3000) | TAG(3000) | The pile from TOP |
|---|---|---|---|---|
| start | 1204 | 777 | 1 | 1204, 905, 2100 |
| A1 | 1204 | 1204 | 1 | 1204, 905, 2100 |
| A2 | 3000 | 1204 | 1 | 3000, 1204, 905, 2100 |
| A3 | 3000 | 1204 | 0 | 3000, 1204, 905, 2100 |

Between A1 and A2 the pile is still the old one, and the new card is outside it. After A2 the new card is the top. The garbage value $777$ is gone after A1.

*Correctness.* The invariant after step A1 is: the chain from NEWCARD by NEXT is NEWCARD followed by the chain from TOP. After A2 the chain from TOP is NEWCARD followed by the old pile, which is the claim of the algorithm. Step A3 changes only the field TAG of the new top. If TOP is $\Lambda$ at the start, A1 sets $\mathrm{NEXT}(\mathrm{NEWCARD}) = \Lambda$ and the pile has one card, so the empty pile needs no special case. The algorithm has three steps and no loop, so it stops.

*Cost.* The algorithm does three assignments, whatever the size of the pile.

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

The register I1 holds the link to the new card and the register I2 holds the old top. Each of the five instructions loads or stores one word, and each of these takes 2 units of time in MIX. The total time is $5 \cdot 2 = 10u$. The instruction `ST2 0,1(NEXT)` stores the sign and the two bytes of rI2 into the field $(0\!:\!2)$ of the word at address $\mathrm{rI1} + 0$, and `STZ 0,1(TAG)` stores zero into byte 3 of the same word. The word TOP holds an address in its bytes 4 and 5 with the sign $+$, so `LD2 TOP` gives rI2 the link, and the stored value is the correct link. An index register is used for the old top instead of rA, so rA is free for the caller.

*A run of the program.* Take the same pile and the new card at 3000. The columns show the registers and the words after each instruction.

| After | rI1 | rI2 | NEXT(3000) | TOP | TAG(3000) |
|---|---|---|---|---|---|
| start | ? | ? | 777 | 1204 | 1 |
| `LD1 NEWCARD` | 3000 | ? | 777 | 1204 | 1 |
| `LD2 TOP` | 3000 | 1204 | 777 | 1204 | 1 |
| `ST2 0,1(NEXT)` | 3000 | 1204 | 1204 | 1204 | 1 |
| `ST1 TOP` | 3000 | 1204 | 1204 | 3000 | 1 |
| `STZ 0,1(TAG)` | 3000 | 1204 | 1204 | 3000 | 0 |

**Algorithm C2.2.1.7 (count the cards of the pile, TAOCP Algorithm 2.1B).** The input is the link variable TOP. The output is the integer $N$, the number of cards of the pile.

Node: Algorithm 2.1B · Lean: not yet stated

*The idea.* Walk down the pile by NEXT, and add one to a counter for each card, until the link is $\Lambda$.

*The steps.*

```text
CountCards():
  N := 0; X := TOP            -- B1
  while X != Λ:               -- B2: stop when the link is null
    N := N + 1; X := NEXT(X)  -- B3: count a card, go down one card
  return N
```

*A worked run.* Use the pile of three cards, before the new card is put on it. Each row is the state after the step.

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

*Correctness.* The invariant at step B2 is: $N$ cards have been passed, and $X$ is the link to the card after them, so the pile has $N$ plus the length of the chain from $X$ cards. At B1 it holds with $N = 0$ and $X = \mathrm{TOP}$. Step B3 adds one to $N$ and moves $X$ by one card, so the invariant holds again. When $X = \Lambda$ the chain from $X$ is empty, so $N$ is the number of cards. The algorithm stops if the pile is finite and has no loop, since $X$ moves down one card in each pass.

*Cost.* For a pile of $k$ cards, B1 runs once, B2 runs $k+1$ times and B3 runs $k$ times. The run above has $k = 3$: one B1, four B2 and three B3.

*A program in MIX.* The counter $N$ is in rI3 and the link $X$ is in rI1. The names TOP and NEXT are as in Program 2.1A.

```text
      ENT3 0            B1: N <- 0
      LD1  TOP              X <- TOP
      J1Z  DONE         B2: if X = Λ, stop
LOOP  INC3 1            B3: N <- N + 1
      LD1  0,1(NEXT)        X <- NEXT(X)
      J1NZ LOOP         B2: if X != Λ, repeat
DONE  ...               rI3 = number of cards
```

The times are 1, 2 and 1 units for the first three instructions, which run once. The loop has $1 + 2 + 1 = 4$ units. For $k$ cards the total is $4 + 4k$ units. For the pile of three cards the time is $16u$, and for the pile of four cards (after the new card is put on top) it is $20u$. The same formula gives $4u$ for an empty pile, since `J1Z DONE` jumps at once.

### The exercises

The table has the nine exercises of Section 2.1. The kind is the `exkind` of the solution file in X1.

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

Exercise 1 reads two values from the picture of a pile. Exercise 2 asks when $\mathrm{LOC}(\mathrm{CONTENTS}(V)) = V$. Exercise 6 asks which notation gives the suit after the whole-node copy. Exercise 7 is the point of the section about the two meanings of a name: it compares `LDA TOP(NEXT)` with `LD1 TOP` followed by `LDA 0,1(NEXT)`. Exercise 3 removes the top card, the undo of Algorithm 2.1A. Exercise 4 puts a card face down at the bottom of a pile that may be empty. Exercise 5 removes the bottom card, and it needs a walk down the pile with a trailing link, as in Algorithm 2.2.4A. Exercise 8 asks for a MIX program for Algorithm 2.1B, and the program of this chapter is a model for it. Exercise 9 asks for a program that prints the card names, with parentheses around face down cards.

### Lean

The repository tamnd/taocp-lean has a model of MIX in its folder `TAOCP/MIX`, and no declaration for Chapter 2 yet. The items of this section are definitions of notation and two three-step algorithms, so no theorem of the section needs a Lean statement. A formal model of linked memory would be a finite map from addresses to nodes, with $0$ not in its domain. The statements "the chain from TOP after Algorithm A is NEWCARD followed by the old chain" and "Algorithm B returns the length of the chain" would then be statements about that map. The statements are not stated yet, and this chapter claims no Lean result.

### Notes and history

The idea of the link goes back to the work of A. Newell, J. C. Shaw and H. A. Simon on information processing languages in the middle of the 1950s, where it was used for the lists of the logic theory program. The programming language LISP of J. McCarthy made the idea common. The section of the book says that a programmer does not need a system of Lists to use linked memory, and that the techniques of this chapter apply directly in assembly language or in any language that has addresses or references. The null link is written $\Lambda$ in the book. In a language with references it is `null`, `nil` or a zero pointer. In MIX it is the number $0$.

One remark on the layout of the cards in this chapter. The book puts the link NEXT in bytes 4 and 5 and the tag, suit and rank in bytes 1 to 3. This chapter puts NEXT in the sign and bytes 1 and 2 instead, so that a reader who compares the two layouts sees that only the access pattern matters: a field is a pair $(l\!:\!r)$, and its name in a program is a matter of an `EQU`.
