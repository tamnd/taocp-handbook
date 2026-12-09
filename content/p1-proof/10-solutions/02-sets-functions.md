---
title: Solutions to Chapter 2
sources: [Vel19, LLM18]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Solutions to Chapter 2: Sets, functions and finite counting

### Section 2.1: Sets and their operations

**Exercise 2.1-1.** The first set is $\{-2, -1, 0, 1, 2\}$. The power set $\mathcal{P}(\{1, 2\})$ is $\{\emptyset, \{1\}, \{2\}, \{1, 2\}\}$. The product is $\{(1, a), (1, b), (2, a), (2, b)\}$.

**Exercise 2.1-2.** (a) True: $\emptyset$ is the one element of $\{\emptyset\}$. (b) True: the empty set is a subset of every set. (c) False: the elements of $\{1, 2\}$ are $1$ and $2$, and $\{1\}$ is neither. (d) True: $1 \in \{1, 2\}$. (e) True: $\{1, 2\} \subseteq \{1, 2\}$, so it is an element of the power set.

**Exercise 2.1-3.** Follow one element through the definitions. For any $x$ in the universe: $x \in \overline{A \cap B}$ iff $\neg (x \in A \wedge x \in B)$ iff $x \notin A \vee x \notin B$ (first law of De Morgan) iff $x \in \overline{A} \vee x \in \overline{B}$ iff $x \in \overline{A} \cup \overline{B}$.

**Exercise 2.1-4.** $x \in A \cup (B \cap C)$ iff $x \in A \vee (x \in B \wedge x \in C)$. The second distributive law of logic turns this into $(x \in A \vee x \in B) \wedge (x \in A \vee x \in C)$, which says $x \in (A \cup B) \cap (A \cup C)$.

**Exercise 2.1-5.** A cycle of three implications proves that three statements are equivalent. Show $(1) \Rightarrow (2) \Rightarrow (3) \Rightarrow (1)$. Suppose $A \subseteq B$. Always $B \subseteq A \cup B$. Also $A \cup B \subseteq B$, since an element of $A$ is in $B$ and an element of $B$ is in $B$. So $A \cup B = B$. Suppose $A \cup B = B$. Then $A \cap B = A$: always $A \cap B \subseteq A$, and if $x \in A$ then $x \in A \cup B = B$, so $x \in A \cap B$. Suppose $A \cap B = A$. Then each $x \in A$ is in $A \cap B$, so $x \in B$, and $A \subseteq B$.

**Exercise 2.1-6.** Let $S \in \mathcal{P}(A) \cup \mathcal{P}(B)$. Then $S \subseteq A$ or $S \subseteq B$. In both cases $S \subseteq A \cup B$. The inclusion is proper for $A = \{1\}$ and $B = \{2\}$: the set $\{1, 2\}$ is a subset of $A \cup B$, and it is a subset of neither $A$ nor $B$.

**Exercise 2.1-7.** The first claim is a restatement in terms of differences, and the second is an element chase in two cases, according as $x \in A$ or not. $A \triangle B = \emptyset$ iff $A \setminus B = \emptyset$ and $B \setminus A = \emptyset$ iff $A \subseteq B$ and $B \subseteq A$ iff $A = B$. For the second claim take $x$. If $x \in A$, then $x \in A \triangle (A \triangle B)$ iff $x \notin A \triangle B$ iff $x \in B$, since $x \in A$ and $x \in A \triangle B$ means $x \notin B$. If $x \notin A$, then $x \in A \triangle (A \triangle B)$ iff $x \in A \triangle B$ iff $x \in B$. In both cases the condition is $x \in B$.

**Exercise 2.1-8.** Pairs are compared coordinate by coordinate, and that is the whole proof of the first claim. The point $(a, b)$ lies in $(A \times B) \cap (C \times D)$ iff $a \in A$, $b \in B$, $a \in C$ and $b \in D$. This holds iff $a \in A \cap C$ and $b \in B \cap D$, which says $(a, b) \in (A \cap C) \times (B \cap D)$. For the union, take $A = B = \{1\}$ and $C = D = \{2\}$. The left side is $\{(1, 1), (2, 2)\}$ and the right side is $\{1, 2\} \times \{1, 2\}$, with four elements, because the right side also contains the mixed pairs $(1, 2)$ and $(2, 1)$.

**Exercise 2.1-9.** Ask whether $R$ belongs to itself. Suppose $R = \{x : x \notin x\}$ is a set. Then $R \in R$ iff $R \notin R$, by the definition of $R$ applied to $x = R$. A statement is never equivalent to its own denial, so no such set exists.

### Section 2.2: Functions

**Exercise 2.2-1.** $x \mapsto x + 3$ is injective and surjective: its inverse is $y \mapsto y - 3$. $x \mapsto x^2$ is neither: $f(-1) = f(1)$ and $2$ is not a square. $x \mapsto 2x$ is injective and not surjective, since odd numbers are not values. $x \mapsto \lfloor x / 2 \rfloor$ is surjective, since $\lfloor 2m / 2 \rfloor = m$, and not injective, since $0$ and $1$ both give $0$.

**Exercise 2.2-2.** $f(\{3, 8, 13\}) = \{3\}$, since all three numbers have remainder $3$. $f^{-1}(\{0\}) = \{0, 5, 10, 15\}$.

**Exercise 2.2-3.** $(g \circ f)(n) = g(2n) = 2n + 3$ and $(f \circ g)(n) = f(n + 3) = 2n + 6$. For $n = 0$ they are $3$ and $6$, so the functions differ.

**Exercise 2.2-4.** Chase a value back in two steps. Let $f$ and $g$ be surjective, and $c \in C$. There is $b$ with $g(b) = c$ and $a$ with $f(a) = b$, so $g(f(a)) = c$. The composition of two bijections is injective (the theorem of Section 2.2, rule 1) and surjective, so it is bijective. The function $f^{-1} \circ g^{-1}$ is a two-sided inverse of $g \circ f$: $(g \circ f) \circ (f^{-1} \circ g^{-1}) = g \circ (f \circ f^{-1}) \circ g^{-1} = g \circ g^{-1} = \mathrm{id}$, and in the other order the same. By the uniqueness of the inverse, it is $(g \circ f)^{-1}$.

**Exercise 2.2-5.** Let $f(a) = f(a')$. Then $g(f(a)) = g(f(a'))$, so $a = a'$ since $g \circ f$ is injective. For an example with $g$ not injective, take $A = \{1\}$, $B = \{1, 2\}$, $C = \{1\}$, $f(1) = 1$, $g(1) = g(2) = 1$.

**Exercise 2.2-6.** Two points with one image give two disjoint sets whose images meet. Suppose $f$ is not injective. There are $a \ne a'$ with $f(a) = f(a')$. Take $S = \{a\}$ and $S' = \{a'\}$. Then $S \cap S' = \emptyset$, so $f(S \cap S') = \emptyset$, but $f(S) \cap f(S') = \{f(a)\} \ne \emptyset$. So equality for all $S$ and $S'$ fails. By contraposition, equality for all pairs implies that $f$ is injective.

**Exercise 2.2-7.** For $a \in A$: $a \in f^{-1}(\overline{T})$ iff $f(a) \in B \setminus T$ iff $f(a) \notin T$ iff $a \notin f^{-1}(T)$ iff $a \in \overline{f^{-1}(T)}$.

**Exercise 2.2-8.** Solving for $x$ needs a division by $a$ modulo $7$, which exists exactly when $a \ne 0$. From $y = 5x + 1$ get $5x = y - 1$. Since $5 \cdot 3 = 15 \equiv 1 \pmod 7$, multiplication by $3$ undoes multiplication by $5$, so $x = 3(y - 1) \bmod 7$. The inverse is $g(y) = 3(y - 1) \bmod 7$. Check: $f(2) = 11 \bmod 7 = 4$ and $g(4) = 9 \bmod 7 = 2$. For general $a$: if $a = 0$ the function is constant $1$ and is not injective. If $a \in \{1, \dots, 6\}$, then $a$ has an inverse $a'$ modulo $7$: the pairs are $1 \cdot 1$, $2 \cdot 4$, $3 \cdot 5$, $4 \cdot 2$, $5 \cdot 3$, $6 \cdot 6$, with the product $\equiv 1$ in each case. Then $x = a'(y - 1) \bmod 7$ is an inverse function, so $f$ is bijective. The list is $a \in \{1, 2, 3, 4, 5, 6\}$.

**Exercise 2.2-9.** The set $D$ is built as $R$ was in Exercise 2.1-9. Let $D = \{a \in A : a \notin f(a)\}$, a subset of $A$. Suppose $D = f(d)$ for some $d \in A$. Then $d \in D$ iff $d \notin f(d)$ by the definition of $D$, and $f(d) = D$, so $d \in D$ iff $d \notin D$. This is a contradiction. So $D$ is not a value of $f$, and $f$ is not surjective.

### Section 2.3: Finite sets and counting

**Exercise 2.3-1.** There are $2^8 = 256$ subsets. The subsets with at most one element are the empty set and the $8$ singletons, so $9$. Subsets correspond to bit strings by a bijection, so $9$ bit strings of length $8$ have at most one $1$.

**Exercise 2.3-2.** There are $\lfloor 200 / 3 \rfloor = 66$ multiples of $3$, $28$ multiples of $7$ and $9$ multiples of $21$. By inclusion and exclusion $66 + 28 - 9 = 85$ are multiples of $3$ or $7$. The other $200 - 85 = 115$ are multiples of neither.

**Exercise 2.3-3.** The letters must be different, so each choice removes one possibility from the next. There are $26 \cdot 25 \cdot 24 = 15600$ ways to choose three different letters in order, and $10^3$ choices of digits. The product rule gives $15{,}600{,}000$.

**Exercise 2.3-4.** The sets $A \setminus B$ and $A \cap B$ are disjoint and their union is $A$. By the sum rule $|A| = |A \setminus B| + |A \cap B|$.

**Exercise 2.3-5.** The union has $40 + 35 + 30 - 15 - 12 - 10 + 5 = 73$ students. So $80 - 73 = 7$ take none of the three.

**Exercise 2.3-6.** Use the four boxes $\{1, 8\}$, $\{2, 7\}$, $\{3, 6\}$ and $\{4, 5\}$. Five chosen numbers are mapped to four boxes. Two of them are in one box, and they are different numbers, so they are the two numbers of the box, with sum $9$.

**Exercise 2.3-7.** Map each integer to its remainder modulo $n$. There are $n + 1$ integers and $n$ remainders, so two integers have the same remainder, and their difference is a multiple of $n$. For the second claim, form six classes of remainders modulo $10$: $\{0\}$, $\{1, 9\}$, $\{2, 8\}$, $\{3, 7\}$, $\{4, 6\}$ and $\{5\}$. Seven integers go to six classes, so two share a class. If their remainders are equal, the difference is a multiple of $10$. If they are $r$ and $10 - r$, the sum is a multiple of $10$.

**Exercise 2.3-8.** Cut the square into nine unit squares. Ten points go to nine squares, so two points lie in the same unit square. Two points of a closed unit square are at distance at most its diagonal, $\sqrt 2$.

**Exercise 2.3-9.** Count the functions that miss given elements, and correct by inclusion and exclusion. A function onto a $2$-set $\{u, v\}$ is a function that is not constant. There are $2^n$ functions and $2$ constant ones, so $2^n - 2$ surjections (for $n \ge 1$). For a $3$-set, the functions that miss a given element number $2^n$, those that miss two given elements number $1$, and those that miss all three number $0$ for $n \ge 1$. Inclusion and exclusion gives $3^n - 3 \cdot 2^n + 3 \cdot 1 - 0$. For $n = 3$ this is $27 - 24 + 3 = 6$, which is $3!$, the number of bijections from a $3$-set onto a $3$-set. Every surjection between sets of equal size is a bijection by Exercise 10.

**Exercise 2.3-10.** On a finite set, counting leaves no room for a gap. Let $|A| = n$. If $f$ is injective, then $f$ is a bijection from $A$ onto $f(A)$, so $|f(A)| = n$. The sets $f(A)$ and $A \setminus f(A)$ are disjoint with union $A$, so $|A \setminus f(A)| = 0$ and $f(A) = A$. Conversely let $f$ be surjective and suppose $f(a) = f(a')$ with $a \ne a'$. Then $f$ still maps $A' = A \setminus \{a'\}$ onto $A$, since the value $f(a')$ is also the value $f(a)$. Choose for each $b \in A$ one element $g(b) \in A'$ with $f(g(b)) = b$. The function $g$ is injective, since $f \circ g$ is the identity. But $|A'| = n - 1 < n$, which contradicts the pigeonhole principle. On $\mathbb{N}$, the function $n \mapsto n + 1$ is injective and not surjective, and $n \mapsto \lfloor n / 2 \rfloor$ is surjective and not injective.
