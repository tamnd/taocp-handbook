---
title: Small sorting networks, delay, lower bounds for merging, and selection networks
follows: "5.3.4"
nodes: [5.3.4-zero-one-output, 5.3.4-lem-delete-line, 5.3.4-(11), 5.3.4-prop-search, 5.3.4-(14), 5.3.4-def-interleaved, 5.3.4-thm-F, 5.3.4-(16), 5.3.4-selection-max, 5.3.4-selection-reversal, 5.3.4-(17), 5.3.4-(18), 5.3.4-thm-A]
sources: [Knu98]
reads_with: []
requires: [P3, P4, C5.5.2.4, C5.5.3.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Small sorting networks, delay, lower bounds for merging, and selection networks

### Overview

Batcher's networks are good, but for small $n$ other networks have fewer comparators, and it is natural to ask how far the improvement can go. This part lists a sorting network for every $n$ from 1 to 16 with the least size known, each checked on all $2^n$ zero-one inputs, and shows how the networks for 14 and 15 lines are cut out of the one for 16. For $n\le7$ it finds the exact least size by a search over sets of zero-one vectors, and for $n\le6$ the exact least delay by the same search over levels.

Lower bounds are harder than constructions, and the part proves two. Floyd's bound for merging networks says that the odd-even merge is within a factor of two of the best possible, for lists that enter on alternate lines. Alekseev's bound $(n-t)\lceil\lg(t+1)\rceil$ limits selection networks, which find the $t$ largest of $n$ values and need far fewer comparators than a full sort. The constructions that go with it, Alekseev's selector for the $t$ largest of $2t$ lines and its chain over $nt$ lines, are proved here too, and the exact sizes for $n\le6$ are tabulated against the bound. The part uses the zero-one principle and the networks of Part 1.

### The ideas

A network can be edited. If a network sorts $n$ lines and the last line holds a value larger than all the others, that line never changes, so the comparators that touch it do nothing and the rest sorts $n-1$ lines. This one observation turns the best known network for 16 lines into networks for 15 and 14 lines of sizes 56 and 51.

To find the best network by search, note that the state of a network after some comparators is the set of outputs it gives on all $2^n$ zero-one inputs. Two networks with the same set behave identically under every later comparator, so only one of them needs to be kept. A breadth-first search over these sets, one comparator at a time, finds the least size; the same search with a whole level of disjoint comparators as the step finds the least delay.

For the lower bound on merging, picture two sorted lists laid on alternate lines. In the sorted output the zeros must all lie in the lower half of the lines, and a comparator can move at most one zero across the middle, so a certain number of comparators must cross it. The comparators inside each half then form merging networks of half the size, and the count adds up.

For selection, the construction to remember is this. To select the $t$ largest of $2t$ values, sort the two halves, then compare the smallest of one half with the largest of the other, the second smallest with the second largest, and so on. The larger entry of each pair is among the $t$ largest, and together they are the $t$ largest. Repeating this over $n$ groups of $t$ lines keeps $t$ winners and drops $t$ values at each step.

### Definitions, results and proofs

The zero-one principle of Part 1 was stated for sorting, but its proof gives more: it applies to any property that says one output line is at most another. Selection networks need exactly this form, so it comes first.

**Theorem C5.5.3.4.12 (zero-one principle for output properties, added by the handbook).** Let $R$ be a set of pairs $(i,j)$ of lines and $K$ a set of vectors closed under nondecreasing maps. A network gives an output with $y_i\le y_j$ for all $(i,j)\in R$ on every input of $K$ if and only if it does so on every zero-one input of $K$.

Node: 5.3.4-zero-one-output · Lean: not yet stated

The proof is that of part (b) of the zero-one principle, with "in order" replaced by the pairs of $R$.

*Proof.* One direction is clear. Suppose the property fails for some input $x$ of $K$, with output $y$ and a pair $(i,j)\in R$ such that $y_i>y_j$. Take $f(u)=1$ if $u\ge y_i$ and $f(u)=0$ otherwise. The vector $f(x)$ is in $K$ and has only zeros and ones. By part (a) of the zero-one principle its output is $f(y)$, which has $f(y_i)=1$ and $f(y_j)=0$. So the property fails on $f(x)$. $\square$

With $R=\{(1,2)\}$ and the network $[1:2]$, the property says that the value on line $1$ is at most the value on line $2$ at the end. It holds on all four zero-one inputs, so it holds on all real inputs. With $R=\{(1,3),(2,3)\}$ and the same network on three lines, the input $(0,1,0)$ gives $(0,1,0)$, and $y_2=1>y_3=0$ violates the property, so the property fails; a single zero-one vector is enough to show it.

The next result is the editing observation of the first idea, made precise.

**Lemma C5.5.3.4.13 (deleting a line, added by the handbook).** Let $N$ be a sorting network on $n\ge2$ lines. Delete line $n$ together with every comparator that touches it. The network that is left sorts $n-1$ lines. Delete line $1$ and every comparator that touches it, and renumber lines $2,\dots,n$ as $1,\dots,n-1$: this also gives a sorting network on $n-1$ lines.

Node: 5.3.4-lem-delete-line · Lean: not yet stated

Give line $n$ a value larger than all the others. A comparator on line $n$ then does nothing, so the rest of the network acts alone, and since the whole network sorts, the rest must sort the other lines.

*Proof.* Let $x_1,\dots,x_{n-1}$ be any numbers and put $x_n=M$ with $M$ larger than all of them. A comparator $[i:n]$ gives $\min(x_i,M)=x_i$ to line $i$ and $\max=M$ to line $n$, so it changes nothing, and line $n$ keeps $M$ at all times. The other comparators act on lines $1,\dots,n-1$ in the same way as in the reduced network. The output of $N$ is in order and its last entry is $M$, so the first $n-1$ entries are in order. These entries are the output of the reduced network on $x_1,\dots,x_{n-1}$. For line $1$ take $x_1=-M$ with $-M$ smaller than all the others, and use the same argument with the minimum. $\square$

The network $[1:2],[2:3],[1:2]$ sorts three lines. Deleting line 3 removes the comparator $[2:3]$ and leaves $[1:2],[1:2]$, which sorts two lines. Deleting line 1 removes both $[1:2]$ comparators, and $[2:3]$ becomes $[1:2]$ on two lines, which again sorts.

**Proposition C5.5.3.4.14 (small sorting networks, TAOCP Section 5.3.4, eq. (11)).** For $n=1,\dots,16$ there is a sorting network on $n$ lines with at most $0,1,3,5,9,12,16,19,25,29,35,39,45,51,56,60$ comparators. The networks of Table 1 have exactly these sizes. For $n\le7$ these numbers are the least possible.

Node: 5.3.4-(11) · Lean: not yet stated

The first claim is a finite check. A program runs each network on all $2^n$ zero-one inputs, and by the zero-one principle that proves each one sorts. The networks for 14 and 15 lines come from the network for 16 by the lemma. The second claim is the content of the next proposition.

*Proof.* Table 2 prints the comparator lists, level by level. Table 1 reports, for each $n$, the size, the number $2^n$ of zero-one inputs tried and the number of inputs that were not sorted, which is $0$ in every row. By part (c) of the zero-one principle each network sorts every input. For $n\le8$ the network is the odd-even merge sorting network of Part 1, whose size $c(n)$ equals the number in the statement. The networks for $n=9,\dots,13$ and $n=16$ are printed in full in Table 2. The network for $n=15$ is the network for $n=16$ without line 16, and the network for $n=14$ is the network for $n=15$ without line 15, as in the lemma. Their sizes are $60-4=56$ and $56-5=51$, the numbers of comparators that stay. The least sizes for $n\le7$ are in the next proposition. $\square$

How good are these numbers? The comparison-tree bound $\lceil\lg n!\rceil$ is a lower bound for networks too, and Table 1 tabulates it for all $n\le16$. For $n=4$ it is $5$ and the network has $5$ comparators, so nothing can be improved. For $n=5$ the bound is $7$ but the least size is $9$, which shows that networks are strictly weaker than trees. The sizes of the statement are known to be least for $n\le12$: for $n\le8$ by R. W. Floyd and D. E. Knuth, for $n=9,10$ by the computer proof of M. Codish, L. Cruz-Filipe, M. Frank and P. Schneider-Kamp (2014), and for $n=11,12$ by the computer proof of J. Harder (2020). For $n=13,\dots,16$ the sizes $45,51,56,60$ are the best upper bounds known.

As a check by hand on the network of Table 2 for $n=9$, run the seven levels in order on the input $(5,1,4,9,7,2,8,3,6)$. The output is $(1,2,3,4,5,6,7,8,9)$, and Table 4 shows the vector after each level.

**Proposition C5.5.3.4.15 (exact sizes by search, added by the handbook).** The least number of comparators of a sorting network is $\hat S(n)=0,1,3,5,9,12,16$ for $n=1,\dots,7$.

Node: 5.3.4-prop-search · Lean: not yet stated

By the zero-one principle a network sorts if and only if its output set on the $2^n$ zero-one inputs lies inside the $n+1$ sorted vectors. A breadth-first search over output sets, by number of comparators, therefore finds the least size. The upper bounds are the networks of Table 1.

*Proof.* Let $S(w)$ be the set of outputs of the comparator word $w$ on all zero-one inputs. For one more comparator $c$ we have $S(wc)=c(S(w))$, which depends only on $S(w)$. So two words with the same set can be replaced by one of them. The search of the algorithm below keeps one word for each set and extends the words by one comparator at a time, so the first level at which a set inside the sorted vectors appears is the least size. The program found the first level that contains a sorted set, with the comparators taken in the order $[1:2],[1:3],\dots,[n-1:n]$: it is $1,3,5,9,12,16$ for $n=2,\dots,7$. Table 3 gives the number of different sets kept on each level. $\square$

The value for $n=8$ is $19$, and TAOCP states that the sizes of eq. (11) are exact up to $n=8$. The search here stops at $n=7$, since the number of sets grows fast, and the value for $n=8$ is quoted, not recomputed.

For $n=2$ the only comparator $[1:2]$ maps the four vectors to the sorted set $\{00,01,11\}$ at level 1, so $\hat S(2)=1$. For $n=3$ the first level has three sets, one for each comparator, and each set has 6 vectors; the worked run of the algorithm below lists the sets of the first two levels.

The same search, with levels in place of single comparators, answers the question about delay.

**Proposition C5.5.3.4.16 (least delay for small $n$, TAOCP Section 5.3.4, eq. (14) and exercise 4).** Let $\hat T(n)$ be the least delay of a sorting network on $n$ lines. Then $\hat T(n)\ge\lceil\lg n\rceil$. The search over levels gives $\hat T(n)=0,1,3,3,5,5$ for $n=1,\dots,6$.

Node: 5.3.4-(14) · Lean: not yet stated

For the lower bound, count the inputs that can influence a line: each level at most doubles the number. For the exact values, run the search of the previous proposition with a level of disjoint comparators as the step.

*Proof.* Let a network have delay $d$. After level $s$ the value on each line is a function of at most $2^s$ inputs: before level $1$ the value on line $k$ is the input $x_k$, and a comparator joins two lines, each of which depends on at most $2^{s-1}$ inputs, so its result depends on at most $2^s$. After $d$ levels the value on line $1$ is the minimum of all inputs when the network sorts, and it depends on all $n$ inputs. So $n\le2^d$ and $d\ge\lceil\lg n\rceil$. The search over levels uses as steps all sets of disjoint comparators, with the same dedup of output sets, and finds the first level with a sorted set. Its results are $0,1,3,3,5,5$ for $n=1,\dots,6$. The matching upper bounds are the networks of Table 5b. $\square$

The lower bound $\lceil\lg n\rceil$ is far from the truth already for small $n$: for $n=3$ and $n=4$ it is $2$, but the search shows that no network of delay 2 sorts three or four lines, so $\hat T(3)=\hat T(4)=3$. For $n=4$ the network $[1:2],[3:4],[1:3],[2:4],[2:3]$ attains delay $3$.

Table 5 gives the delay of each network of Table 1 next to the bound. The networks of Table 1 were chosen for size and not for delay, so their delays can exceed the least delay, and the row $n=6$ shows this: the network of Table 1 has delay 6 and the least delay is 5. TAOCP gives the delays $0,1,3,3,5,5,6,6,7,7,8,8,9,9,9,9$ for $n=1,\dots,16$ in its eq. (14) and states that they are the least delays. The proof for $11\le n\le16$ is the computer search of D. Bundala and J. Závodný (2014). M. Codish, L. Cruz-Filipe, T. Ehlers, M. Müller and P. Schneider-Kamp proved $\hat T(17)=10$ (J. Computer and System Sciences, 2019). The search in this chapter is run only for $n\le6$.

Constructions give upper bounds only. For a lower bound on merging, the objects need a precise form, and the one that fits the proof is the merging network whose two lists enter on alternate lines.

**Definition C5.5.3.4.17 (interleaved merging network).** An interleaved $(n,n)$-merging network is a standard network on $2n$ lines that sorts every input with $z_1\le z_3\le\dots\le z_{2n-1}$ and $z_2\le z_4\le\dots\le z_{2n}$. $\hat M_{\mathrm i}(n)$ is the least size of such a network.

Node: 5.3.4-def-interleaved · Lean: not yet stated

The two lists enter on the odd and the even lines. TAOCP states Floyd's bound as $\hat M(2n,2n)\ge2\hat M(n,n)+n$, where $\hat M(m,n)$ counts the comparators of a network that merges two lists, and its proof also takes the two lists on alternate lines. The handbook puts this placement into the definition, so that the theorem below and its proof speak of one class of networks. The odd-even merge of Part 1, run with the two lists on alternate lines, is a standard network of size $C(n,n)$, so $\hat M_{\mathrm i}(n)\le C(n,n)$ (checked for $n\le8$ by the program behind Table 6).

For $n=1$ the input is an arbitrary pair $(z_1,z_2)$, which $[1:2]$ sorts, so $\hat M_{\mathrm i}(1)=1$. For $n=2$ the network $[1:2],[3:4],[2:3]$ works. After $[1:2]$ and $[3:4]$ the smallest entry is on line $1$ and the largest on line $4$, because $z_1\le z_3$ and $z_2\le z_4$, and $[2:3]$ then orders the middle two, so $\hat M_{\mathrm i}(2)\le3$. The network $[1:3],[2:4],[2:3]$ looks similar but fails: the input $(5,1,6,2)$ is left unchanged by all three comparators and line $1$ holds $5$, not the minimum.

**Theorem C5.5.3.4.18 (Floyd's lower bound for merging networks, interleaved form of TAOCP Theorem F).** For $n\ge1$, $\hat M_{\mathrm i}(2n)\ge2\hat M_{\mathrm i}(n)+n$. So $\hat M_{\mathrm i}(2^m)\ge(m+2)2^{m-1}$.

Node: 5.3.4-thm-F · Lean: not yet stated

The proof sorts the comparators of a network on $4n$ lines by the half of the lines they touch. Two special families of inputs freeze one half and show that the other half contains an interleaved $(n,n)$-merging network, and a third input shows that $n$ comparators must cross between the halves.

*Proof.* Let $N$ be an interleaved $(2n,2n)$ network on $4n$ lines with $\hat M_{\mathrm i}(2n)$ comparators. Call a comparator $[i:j]$ of class A if $j\le2n$, of class B if $i>2n$, and of class C if $i\le2n<j$. Every comparator is in exactly one class, because $i<j$.

Class A. Let $z_1,\dots,z_{2n}$ be any input that is sorted on the odd lines and on the even lines. Extend it by $z_{2n+k}=M+k$ for $k=1,\dots,2n$, with $M$ larger than all of $z_1,\dots,z_{2n}$. The extended input is in the class that $N$ must sort, because $z_{2n+k}$ increases with $k$ and exceeds all earlier entries on both parities. By induction over the comparators, the lines $2n+1,\dots,4n$ keep the values $M+1,\dots,M+2n$ and lines $1,\dots,2n$ hold values at most $M$. A comparator of class B compares two entries $M+k<M+k'$ with $k<k'$, and it changes nothing. A comparator of class C compares a value at most $M$ on line $i$ with a value above $M$ on line $j$, and it changes nothing. So only the comparators of class A act, in their order, and the output of $N$ restricted to lines $1,\dots,2n$ is the output of the class A comparators. Since $N$ sorts, the class A comparators sort every interleaved input on $2n$ lines. So they have at least $\hat M_{\mathrm i}(n)$ comparators.

Class B. Let $z_{2n+1},\dots,z_{4n}$ be any input that is sorted on its odd and on its even lines, and let $m$ be smaller than all of them. Put $z_k=m-2n-1+k$ for $k=1,\dots,2n$, so the first half is increasing and smaller than the second half. The input is in the class that $N$ must sort. A comparator of class A compares two entries of the first half, which are in order, so it changes nothing. A comparator of class C compares an entry of the first half with a larger entry of the second half, so it changes nothing. So only the comparators of class B act. They sort the lines $2n+1,\dots,4n$. Since $2n$ is even, the odd and even lines of this half are the odd and even lines of the whole network, so after the shift by $2n$ the class B comparators form an interleaved merging network on $2n$ lines. So class B has at least $\hat M_{\mathrm i}(n)$ comparators.

Class C. Take the zero-one input with zeros on all odd lines and ones on all even lines. It is sorted on the odd lines and on the even lines. The input has $2n$ zeros and the sorted output has them on the lines $1,\dots,2n$. At the start the lines $1,\dots,2n$ hold $n$ zeros, the ones on the odd lines. A comparator of class A or B moves values only inside a half and leaves the number of zeros in each half unchanged. A comparator of class C exchanges at most one value between the halves, so it raises the number of zeros in the lower half by at most one. So there are at least $n$ comparators of class C.

The three classes are disjoint, so $\hat M_{\mathrm i}(2n)\ge2\hat M_{\mathrm i}(n)+n$. For the second claim let $g(m)=(m+2)2^{m-1}$. Then $g(0)=1=\hat M_{\mathrm i}(1)$, and $2g(m-1)+2^{m-1}=(m+1)2^{m-1}+2^{m-1}=g(m)$. Induction on $m$ gives $\hat M_{\mathrm i}(2^m)\ge g(m)$. $\square$

For $n=2^m$ the bound is $g(m)=\frac12 n\lg n+n$, which has the growth of the odd-even merge $C(n,n)=n\lg n+1$ up to a factor of two, so the odd-even merge is optimal in its leading behaviour up to that factor. Table 6 shows both and the exact values $\hat M_{\mathrm i}(n)$ found by search for $n\le4$. Table 6b splits the odd-even merge on $4n$ lines into the classes A, B and C of the proof for $n\le4$ and checks that the classes A and B are merging networks.

The first case is $n=1$: $\hat M_{\mathrm i}(2)\ge2\cdot1+1=3$, and the network of the last example has $3$ comparators, so $\hat M_{\mathrm i}(2)=3$ and the bound is exact. For $n=2$ it gives $\hat M_{\mathrm i}(4)\ge2\cdot3+2=8$, while the odd-even merge has $C(4,4)=9$ comparators and the search finds that $9$ is the least, so the bound is not tight there.

The rest of the part turns from merging to selection, where the aim is to find the largest few values without sorting the rest.

**Definition C5.5.3.4.19 (selection networks, TAOCP Section 5.3.4).** Let $1\le t<n$. A network on $n$ lines is a $t$-selector if on every input each value on the lines $n-t+1,\dots,n$ is at least every value on the lines $1,\dots,n-t$. It is a $t$-th-largest finder if it is a $t$-selector and also the value on line $n-t+1$ is at most every value on lines $n-t+2,\dots,n$. It is a $t$-ranker if it is a $t$-selector and also the lines $n-t+1,\dots,n$ are in order. The least sizes of these networks are $\hat U_t(n)$, $\hat V_t(n)$ and $\hat W_t(n)$.

Node: 5.3.4-(16) · Lean: not yet stated

Each class contains the next, so $\hat U_t(n)\le\hat V_t(n)\le\hat W_t(n)$, eq. (16) of TAOCP. At the far end, an $(n-1)$-ranker sorts the whole input, because its last $n-1$ lines are in order and none is below line $1$, so $\hat W_{n-1}(n)=\hat S(n)$. The last row of Table 7 for each $n$ shows this.

For $n=3$ and $t=1$ the network $[1:2],[2:3]$ puts the greatest value on line $3$. It is a $1$-selector of size $2$ and also a $1$-ranker. For $n=3$ and $t=2$ the network $[1:2],[1:3]$ puts the least value on line $1$, so lines $2,3$ hold the two largest values: it is a $2$-selector of size $2$.

The case $t=1$, selecting the maximum, is settled completely and needs no computer.

**Theorem C5.5.3.4.20 (the maximum, added by the handbook).** $\hat U_1(n)=\hat V_1(n)=\hat W_1(n)=n-1$.

Node: 5.3.4-selection-max · Lean: not yet stated

The three numbers agree for $t=1$, and a chain $[1:2],[2:3],\dots,[n-1:n]$ gives the upper bound. For the lower bound, join the lines that share a comparator by an edge, and show that the resulting graph must be connected.

*Proof.* For $t=1$ the three definitions are the same. The chain $[1:2],\dots,[n-1:n]$ puts on line $k+1$ the maximum of the first $k+1$ inputs by induction on $k$, and so puts the maximum on line $n$. It has $n-1$ comparators. For the lower bound, draw a graph with the lines as vertices and one edge for each comparator. Suppose it is not connected. Let $C$ be a connected component that does not contain line $n$. Give the largest value to a line of $C$. A comparator between two lines of $C$ keeps the largest value inside $C$. A comparator between two lines outside $C$ does not touch it. So the largest value stays in $C$ and never reaches line $n$. This contradicts the property. So the graph is connected and has at least $n-1$ edges. $\square$

For $n=4$ the chain $[1:2],[2:3],[3:4]$ has size $3$, and the tree $[1:2],[3:4],[2:4]$ also has size $3$ and puts the maximum on line $4$; both are minimal, and the lower bound says that any network that works is connected. The network $[1:2],[3:4]$ has the components $\{1,2\}$ and $\{3,4\}$. The largest value placed on line $1$ stays on lines $1$ and $2$, so line $4$ never receives it.

Selecting the $t$ largest and selecting the $t$ smallest are the same problem seen in a mirror, which halves the number of cases to study.

**Theorem C5.5.3.4.21 (reversal, added by the handbook).** For $1\le t<n$, $\hat U_t(n)=\hat U_{n-t}(n)$.

Node: 5.3.4-selection-reversal · Lean: not yet stated

Reverse the line numbers and negate the values: this exchanges smallest with largest, and turns a $t$-selector into an $(n-t)$-selector of the same size.

*Proof.* Let $N$ be a $t$-selector on $n$ lines. Replace every comparator $[i:j]$ by $[n+1-j:n+1-i]$ to get $N^R$, of the same size. For an input $x$ let $x'$ be the vector with $x'_k=-x_{n+1-k}$. Consider one comparator $[i:j]$ of $N$ acting on $x'$. It puts $\min(x'_i,x'_j)$ on line $i$ and $\max(x'_i,x'_j)$ on line $j$. In the coordinates of $x$, line $i$ of $x'$ is line $n+1-i$ with the sign changed, and negation swaps min and max. So the comparator puts $\max(x_{n+1-i},x_{n+1-j})$ on line $n+1-i$ and $\min$ on line $n+1-j$, and $n+1-j<n+1-i$. This is the action of $[n+1-j:n+1-i]$ on $x$. By induction over the comparators, the vector that $N$ gives on $x'$ is the vector that $N^R$ gives on $x$, reversed and negated. The last $t$ lines of $N(x')$ hold the $t$ largest entries of $x'$ and each is at least every entry on the first $n-t$ lines. In the coordinates of $x$ these are the first $t$ lines of $N^R(x)$, holding the $t$ smallest entries, each at most every entry on the last $n-t$ lines. So $N^R$ is an $(n-t)$-selector, and $\hat U_{n-t}(n)\le\hat U_t(n)$. Applying the same argument to $N^R$ with $n-t$ in place of $t$ gives the other inequality. $\square$

The $1$-selector $[1:2],[2:3]$ becomes the network $[2:3],[1:2]$, which puts the least value on line $1$ and is a $2$-selector on three lines. In general a $3$-selector on $4$ lines is a $1$-selector read backwards, and Table 7 shows $\hat U_1(4)=\hat U_3(4)=3$.

Now for a construction that does better than sorting: select the $t$ largest of $2t$ values.

**Theorem C5.5.3.4.22 (Alekseev's selection of the $t$ largest of $2t$, TAOCP eq. (17)).** Let $A$ be any sorting network on $t$ lines. On $2t$ lines apply $A$ to lines $1,\dots,t$, apply $A$ to lines $t+1,\dots,2t$, and then apply the comparators $[i:2t+1-i]$ for $i=1,\dots,t$. The result is a $t$-selector. Its size is $2\hat S(t)+t$ when $A$ has the least size.

Node: 5.3.4-(17) · Lean: not yet stated

By the zero-one principle for output properties it is enough to treat zero-one inputs. After the sorting, a count of the zeros in the two halves decides everything, because the pair comparators match the $i$th smallest of the first half with the $i$th largest of the second.

*Proof.* The property is "line $i$ at most line $j$" for $i\le t<j$, so the zero-one principle for output properties of this part applies and it is enough to treat zero-one inputs. Let a zero-one input have $\alpha$ zeros on the lines $1,\dots,t$ and $\beta$ zeros on the lines $t+1,\dots,2t$. After the two sorters, line $k\le t$ holds $0$ if and only if $k\le\alpha$, and line $t+k$ holds $0$ if and only if $k\le\beta$. The comparator $[i:2t+1-i]$ joins line $i$ and line $2t+1-i=t+(t+1-i)$, which holds $0$ if and only if $t+1-i\le\beta$. After the comparator, line $i$ holds $1$ if and only if both entries were $1$, that is $i>\alpha$ and $t+1-i>\beta$. Line $2t+1-i$ holds $0$ if and only if both entries were $0$, that is $i\le\alpha$ and $t+1-i\le\beta$. Suppose some lower line $i$ holds $1$ and some upper line $2t+1-j$ holds $0$. The first gives $\alpha<i\le t-\beta$, so $\alpha+\beta\le t-1$. The second gives $t+1-\beta\le j\le\alpha$, so $\alpha+\beta\ge t+1$. This is a contradiction. So whenever a lower line holds $1$, every upper line holds $1$, which is the claim. The size is $2\hat S(t)+t$. $\square$

For $t=2$ the network is $[1:2],[3:4],[1:4],[2:3]$. The input $(7,3,5,9)$ gives $(3,7,5,9)$ after the two sorters, then $(3,7,5,9)$ after $[1:4]$ and $(3,5,7,9)$ after $[2:3]$, so lines $3,4$ hold $7,9$, the two largest values. For $t=3$ with the three-line sorter $[1:2],[1:3],[2:3]$ the network has size $2\cdot3+3=9$. The input $(2,9,4,1,8,6)$ gives $(2,4,9)$ and $(1,6,8)$ after the sorters, and the comparators $[1:6],[2:5],[3:4]$ give $(2,4,1,9,6,8)$: lines $4,5,6$ hold $9,6,8$, the three largest values, and lines $1,2,3$ hold $2,4,1$.

Groups of $t$ lines can be chained, so that the same step handles any number of inputs.

**Theorem C5.5.3.4.23 (chain of groups, TAOCP eq. (18)).** For $n\ge1$ and $t\ge1$, $\hat U_t(nt)\le(n-1)(2\hat S(t)+t)$.

Node: 5.3.4-(18) · Lean: not yet stated

Treat the $nt$ lines as $n$ groups of $t$ lines. Keep the $t$ largest values of the groups seen so far on the current group, and combine them with the next group by the previous theorem.

*Proof.* Let $G_k$ be the lines $(k-1)t+1,\dots,kt$, the $k$th block of $t$ lines. Sort $G_1$. For $k=2,\dots,n$ do step $k$: if $k\ge3$ sort $G_{k-1}$, sort $G_k$, and apply the comparators $[(k-2)t+i:kt+1-i]$ for $i=1,\dots,t$. Step $k$ costs two sorters and $t$ comparators, except that step $2$ sorts $G_1$ once, which the first line of the procedure did. So the total is $(n-1)(2\hat S(t)+t)$ when $A$ has $\hat S(t)$ comparators.

For correctness the claim is that after step $k$ the lines of $G_k$ hold the $t$ largest of the inputs that started on $G_1,\dots,G_k$. For $k=2$ this is the previous theorem, because $G_1$ and $G_2$ are sorted before the pairs. Suppose it holds for step $k-1$. Step $k$ sorts $G_{k-1}$, which holds the $t$ winners of the earlier groups, and sorts $G_k$. By the previous theorem the lines of $G_k$ then hold the $t$ largest of these $2t$ values. Each of the other values of the groups $1,\dots,k-1$ is at most each of the $t$ winners of step $k-1$, so at least $t$ values are above it, and it is not among the $t$ largest of the groups $1,\dots,k$. So the $t$ largest of the groups $1,\dots,k$ are among the $2t$ values, and they are the $t$ largest of the $2t$. After step $n$ the lines of $G_n$, the last $t$ lines, hold the $t$ largest values of all inputs. Comparators only move values, so the other $(n-1)t$ lines hold the other values, and each is at most each value of $G_n$. So the network is a $t$-selector. $\square$

For $t=1$, $\hat S(1)=0$ and the bound is $n-1$, which is the chain of the maximum. For $t=2$ the bound is $4(n-1)$ for $2n$ lines, and Table 8 gives the sizes of these networks and checks each one on all zero-one inputs.

What is the best possible? The next theorem gives a lower bound that matches the constructions for $t=1$ and $t=2$.

**Theorem C5.5.3.4.24 (Alekseev's lower bound, TAOCP Theorem A).** For $1\le t<n$, $\hat U_t(n)\ge(n-t)\lceil\lg(t+1)\rceil$. Hence also $\hat V_t(n)$ and $\hat W_t(n)$ are at least this number.

Node: 5.3.4-thm-A · Lean: not yet stated

The proof works with zero-one inputs. For each line, track the least number of ones that an input needs to put a $1$ on that line after a prefix of the network. A comparator can at most add these numbers on the line that receives the minimum. A counter on each line, whose sum grows by exactly one per comparator, bounds the logarithm of this number. On each of the first $n-t$ lines of a $t$-selector the number is at least $t+1$, and the counters then add up to the claimed size.

*Proof.* Let $N$ be a $t$-selector on $n$ lines with $r$ comparators. For a zero-one input $x$ write $|x|$ for its number of ones. A comparator gives out the same two values that it takes in, so the output of every prefix of $N$ on $x$ also has $|x|$ ones. A comparator is monotone: if $x\le x'$ in every coordinate, the same holds for its outputs, because $\min$ and $\max$ are monotone. So every prefix of $N$ is monotone.

After a prefix $P$ of $N$, let $h_k$ be the least $|x|$ over the zero-one inputs $x$ for which $P(x)$ has $1$ on line $k$. The input with ones everywhere gives $1$ on every line, so $h_k$ exists. For the empty prefix the input with a single $1$ on line $k$ gives $h_k=1$. Let the next comparator be $[i:j]$ with $i<j$, and write $h'$ for the new values. Line $j$ gets the maximum, which is $1$ when line $i$ or line $j$ held $1$, so $h'_j=\min(h_i,h_j)$. Line $i$ gets the minimum, which is $1$ when both lines held $1$. Take an input $x$ with $|x|=h_i$ and $1$ on line $i$, an input $x'$ with $|x'|=h_j$ and $1$ on line $j$, and let $z$ be their coordinatewise maximum. By monotonicity $P(z)$ has $1$ on line $i$ and on line $j$, so the comparator puts $1$ on line $i$, and $|z|\le h_i+h_j$. Hence $h'_i\le h_i+h_j$. The other lines keep their values.

Now give every line a counter $m_k$, equal to $0$ at the start. A comparator $[i:j]$ sets $m'_j=\min(m_i,m_j)$ and $m'_i=\max(m_i,m_j)+1$. Each comparator raises the sum of the counters by exactly one, so at the end the sum is $r$. The claim is that $2^{m_k}\ge h_k$ on every line after every prefix. It holds at the start, since $2^0=1$. After $[i:j]$, $2^{m'_j}=\min(2^{m_i},2^{m_j})\ge\min(h_i,h_j)=h'_j$, and $2^{m'_i}=2\cdot2^{\max(m_i,m_j)}\ge2^{m_i}+2^{m_j}\ge h_i+h_j\ge h'_i$.

At the end, let $k\le n-t$, and suppose an input $x$ with $|x|\le t$ puts $1$ on line $k$. Because $N$ is a $t$-selector, each of the lines $n-t+1,\dots,n$ holds a value at least the value $1$ on line $k$. So the output has at least $t+1$ ones, while it has $|x|\le t$. This is a contradiction, so $h_k\ge t+1$ and $2^{m_k}\ge t+1$, that is $m_k\ge\lceil\lg(t+1)\rceil$. The counters are never negative, so $r\ge\sum_{k\le n-t}m_k\ge(n-t)\lceil\lg(t+1)\rceil$. A $t$-th-largest finder and a $t$-ranker are $t$-selectors, which gives the bound for $\hat V_t(n)$ and $\hat W_t(n)$. $\square$

To watch the counters work, take the network $[1:2],[3:4],[1:4],[2:3]$ of Theorem C5.5.3.4.22 with $t=2$. The counters move from $(0,0,0,0)$ to $(1,0,0,0)$, $(1,0,1,0)$, $(2,0,1,0)$ and $(2,2,0,0)$, and their sum is $4$, the size. The true values $h=(3,3,1,1)$ satisfy $2^{m_k}\ge h_k$, and lines $1,2$ have $m_k=2=\lceil\lg3\rceil$, so the counters add up to $4=(4-2)\lceil\lg3\rceil$, which is the bound of the theorem exactly. A run of 3000 random networks on at most 6 lines found $2^{m_k}\ge h_k$ on every line, with $h_k$ computed from all zero-one inputs.

For $t=1$ the bound gives $\hat U_1(n)\ge n-1$, which the theorem on the maximum proved earlier by a graph argument. The exact values in Table 7 for $n\le6$ obey the bound row by row. TAOCP states that the bound is exact for $t=1$ and for $t=2$ and refers to its exercise 19, and Table 7 agrees for $n\le6$ with the value $2(n-2)$ at $t=2$. For $n=5$ and $t=2$ the bound is $3\cdot2=6$ and Table 7 gives $\hat U_2(5)=6$, so it is met. For $n=6$ and $t=3$ the bound is $3\cdot2=6$ but Table 7 gives $\hat U_3(6)=8$, so the bound is not always tight.

### Algorithms and programs

Three procedures remain: the search that produced the exact sizes, the editing step of the lemma, and the construction of the chain selector.

**Algorithm C5.5.3.4.25 (least sorting network by search over output sets).** Input: the number of lines $n$. Output: the least size of a sorting network on $n$ lines, and one such network.

Node: 5.3.4-prop-search · Lean: not yet stated

A state is the set of outputs of a comparator word on the $2^n$ zero-one inputs. The search keeps one word for each state and extends words by one comparator, level by level.

```text
procedure LeastNetwork(n):
    start <- the set of all 2^n zero-one vectors
    seen <- { start };  level <- [ (start, empty word) ]
    for size <- 1, 2, 3, ...:
        next <- empty list
        for each (S, w) in level:
            for each comparator [i:j], i < j, in the order [1:2], [1:3], ..., [n-1:n]:
                T <- the set S after the comparator [i:j]
                if T = S or T is in seen: skip
                if every vector of T is sorted: return (size, w followed by [i:j])
                add T to seen;  append (T, w followed by [i:j]) to next
        level <- next
```

Take $n=3$ and write a vector with line 1 first. The start set has the 8 vectors $000,\dots,111$ and the sorted vectors are $000,001,011,111$.

Level 1: [1:2] gives {000,001,010,011,110,111}; [1:3] gives {000,001,010,011,101,111}; [2:3] gives {000,001,011,100,101,111}.

Level 2 keeps 2 new sets: [1:2][1:3] gives {000,001,010,011,111}; [1:2][2:3] gives {000,001,011,101,111}.

Level 3: the comparator [2:3] applied to the first set of level 2 gives {000,001,011,111}, which is the set of sorted vectors. The word is [1:2],[1:3],[2:3], so $\hat S(3)=3$.

At the start of iteration `size`, `level` holds one word of length `size - 1` for each set that no shorter word reaches, and `seen` holds all sets reached by words of length at most `size - 1`; this is the invariant, and it is why the first success is a least network. The time is proportional to the number of sets seen times $\binom n2$ times the size of a set. Table 3 gives the number of sets seen before the answer, the start set included, and shows how quickly this number grows: about $1.9$ million for $n=7$.

**Algorithm C5.5.3.4.26 (delete a line from a sorting network).** Input: a comparator list $L$ of a sorting network on $n$ lines. Output: a comparator list of a sorting network on $n-1$ lines.

Node: 5.3.4-lem-delete-line · Lean: not yet stated

A value larger than all others on line $n$ never moves, so the comparators of line $n$ can go.

```text
procedure DeleteLastLine(L, n):
    return the list of the comparators [i:j] of L with j < n, in their order
```

On lines $1,\dots,n-1$ the output list gives, on every input, the same values as $L$ gives on the input extended by a value larger than all others on line $n$; this is the invariant, and the cost is one pass over $L$. For $L=[1:2],[3:4],[1:3],[2:4],[2:3]$ with $n=4$ the comparators with $j=4$ are $[3:4]$ and $[2:4]$. They go, and the list $[1:2],[1:3],[2:3]$ is left, a sorting network on three lines of size $3=5-2$.

**Algorithm C5.5.3.4.27 (build the chain selection network).** Input: the number of groups $n$ and the group size $t$, and a sorting network $A$ on $t$ lines. Output: a comparator list of a $t$-selector on $nt$ lines.

Node: 5.3.4-(18) · Lean: not yet stated

Keep the winners on the current group, sort them, sort the next group, and let the pair comparators decide.

```text
procedure ChainSelect(n, t, A):
    L <- A shifted to lines 1..t        (sorts group 1)
    for k <- 2 to n:
        if k >= 3: append A shifted to the lines of group k-1 to L
        append A shifted to the lines of group k to L
        for i <- 1 to t:
            append [(k-2)t + i : kt + 1 - i] to L
    return L
```

Take $t=2$, $n=3$ and $A=[1:2]$. The procedure builds the list $[1:2],[3:4],[1:4],[2:3],[3:4],[5:6],[3:6],[4:5]$ of size $2\cdot(2\cdot1+2)=8$. The table runs it on the input $(4,9,2,7,8,1)$, and the last two lines hold $8$ and $9$, the two largest values.

| Stage | Comparators | Vector after the stage |
|---|---|---|
| start |  | (4,9,2,7,8,1) |
| sort group 1 | [1:2] | (4,9,2,7,8,1) |
| sort group 2 | [3:4] | (4,9,2,7,8,1) |
| pairs of step 2 | [1:4] [2:3] | (4,2,9,7,8,1) |
| sort group 2 | [3:4] | (4,2,7,9,8,1) |
| sort group 3 | [5:6] | (4,2,7,9,1,8) |
| pairs of step 3 | [3:6] [4:5] | (4,2,7,1,9,8) |

After step $k$ the lines of group $k$ hold the $t$ largest values of groups $1,\dots,k$, and all values on groups $1,\dots,k-1$ are at most each of them; this is the invariant of the correctness proof. The cost is $(n-1)(2\hat S(t)+t)$ comparators when $A$ has $\hat S(t)$ comparators.

### Tables

#### Table 1: the run on all zero-one inputs for the networks of the proposition

The size is the number of comparators. The bound is $\lceil\lg n!\rceil$. The column "inputs" is $2^n$, and "unsorted" is the number of zero-one inputs whose output is not in order. The last column gives the number of unsorted inputs when the last comparator of the list is removed, which shows that the test can fail.

| n | size | bound ceil(lg n!) | inputs 2^n | unsorted | unsorted without the last comparator |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 2 | 0 | - |
| 2 | 1 | 1 | 4 | 0 | 1 |
| 3 | 3 | 3 | 8 | 0 | 2 |
| 4 | 5 | 5 | 16 | 0 | 4 |
| 5 | 9 | 7 | 32 | 0 | 3 |
| 6 | 12 | 10 | 64 | 0 | 9 |
| 7 | 16 | 13 | 128 | 0 | 4 |
| 8 | 19 | 16 | 256 | 0 | 16 |
| 9 | 25 | 19 | 512 | 0 | 20 |
| 10 | 29 | 22 | 1024 | 0 | 29 |
| 11 | 35 | 26 | 2048 | 0 | 72 |
| 12 | 39 | 29 | 4096 | 0 | 119 |
| 13 | 45 | 33 | 8192 | 0 | 216 |
| 14 | 51 | 37 | 16384 | 0 | 140 |
| 15 | 56 | 41 | 32768 | 0 | 392 |
| 16 | 60 | 45 | 65536 | 0 | 896 |

#### Table 2: the comparator lists, level by level

Each cell lists one level. The network for $n=15$ is the one for $n=16$ without line 16, and the one for $n=14$ is the one for $n=15$ without line 15. Lines are numbered from $1$.

| n | levels | comparators of each level, separated by semicolons |
|---|---|---|
| 2 | 1 | [1:2] |
| 3 | 3 | [1:2] ; [1:3] ; [2:3] |
| 4 | 3 | [1:2] [3:4] ; [1:3] [2:4] ; [2:3] |
| 5 | 5 | [1:2] [4:5] ; [1:3] ; [2:3] [1:4] ; [3:4] [2:5] ; [2:3] [4:5] |
| 6 | 6 | [1:2] [4:5] ; [1:3] [4:6] ; [2:3] [5:6] [1:4] ; [3:6] [2:5] ; [3:4] ; [2:3] [4:5] |
| 7 | 6 | [1:2] [3:4] [5:6] ; [1:3] [2:4] [5:7] ; [2:3] [6:7] [1:5] ; [3:7] [2:6] ; [3:5] [4:6] ; [2:3] [4:5] [6:7] |
| 8 | 6 | [1:2] [3:4] [5:6] [7:8] ; [1:3] [2:4] [5:7] [6:8] ; [2:3] [6:7] [1:5] [4:8] ; [3:7] [2:6] ; [3:5] [4:6] ; [2:3] [4:5] [6:7] |
| 9 | 7 | [1:4] [2:8] [3:6] [5:9] ; [1:8] [3:5] [4:9] [6:7] ; [1:3] [2:4] [5:6] [8:9] ; [2:5] [4:7] [6:8] ; [1:2] [3:5] [4:6] [7:9] ; [3:4] [5:6] [7:8] ; [2:3] [4:5] [6:7] |
| 10 | 8 | [1:9] [2:10] [3:8] [4:6] [5:7] ; [1:3] [2:5] [6:9] [8:10] ; [1:4] [3:5] [6:8] [7:10] ; [1:2] [4:7] [9:10] ; [2:6] [3:4] [5:9] [7:8] ; [2:3] [4:6] [5:7] [8:9] ; [3:4] [5:6] [7:8] ; [4:5] [6:7] |
| 11 | 8 | [1:10] [2:7] [3:5] [4:8] [6:9] ; [1:2] [4:6] [5:11] [7:10] [8:9] ; [2:4] [3:6] [5:8] [9:11] ; [1:5] [2:3] [4:8] [6:10] [7:9] ; [1:2] [3:7] [5:6] [8:9] [10:11] ; [3:5] [4:7] [6:8] [9:10] ; [2:3] [4:5] [6:7] [8:9] ; [3:4] [5:6] [7:8] |
| 12 | 9 | [1:9] [2:8] [3:7] [4:12] [5:11] [6:10] ; [1:2] [3:6] [4:5] [7:10] [8:9] [11:12] ; [1:3] [2:7] [6:11] [10:12] ; [1:4] [2:3] [5:7] [6:8] [9:12] [10:11] ; [2:5] [4:6] [7:9] [8:11] ; [2:4] [3:6] [7:10] [9:11] ; [3:4] [5:6] [7:8] [9:10] ; [5:7] [6:8] ; [4:5] [6:7] [8:9] |
| 13 | 10 | [1:13] [2:11] [3:10] [4:8] [6:12] [7:9] ; [2:7] [3:4] [5:12] [8:10] [9:11] ; [1:5] [2:3] [4:7] [8:9] [10:11] [12:13] ; [5:7] [6:10] [9:12] [11:13] ; [1:6] [4:9] [5:8] [7:12] [10:11] ; [1:2] [3:6] [7:10] [8:9] [11:12] ; [2:4] [3:5] [6:7] [10:11] ; [2:3] [4:5] [6:8] [7:9] ; [3:4] [5:6] [7:8] [9:10] ; [4:5] [6:7] |
| 14 | 10 | [1:14] [2:13] [5:9] [6:7] [8:12] [10:11] ; [1:6] [2:8] [3:10] [4:5] [7:14] [12:13] ; [1:2] [3:4] [5:6] [7:9] [8:10] [11:12] [13:14] ; [1:3] [2:4] [5:11] [6:12] [7:8] [9:10] ; [2:3] [4:13] [5:7] [6:8] [9:11] [10:12] ; [2:5] [3:7] [6:9] [8:11] [10:14] ; [3:5] [4:7] [10:13] [12:14] ; [4:6] [7:9] [8:10] [11:13] ; [4:5] [6:7] [8:9] [10:11] [12:13] ; [7:8] [9:10] |
| 15 | 10 | [1:14] [2:13] [4:15] [5:9] [6:7] [8:12] [10:11] ; [1:6] [2:8] [3:10] [4:5] [7:14] [9:15] [12:13] ; [1:2] [3:4] [5:6] [7:9] [8:10] [11:12] [13:14] ; [1:3] [2:4] [5:11] [6:12] [7:8] [9:10] [13:15] ; [2:3] [4:13] [5:7] [6:8] [9:11] [10:12] [14:15] ; [2:5] [3:7] [6:9] [8:11] [10:14] [12:15] ; [3:5] [4:7] [10:13] [12:14] ; [4:6] [7:9] [8:10] [11:13] ; [4:5] [6:7] [8:9] [10:11] [12:13] ; [7:8] [9:10] |
| 16 | 10 | [1:14] [2:13] [3:16] [4:15] [5:9] [6:7] [8:12] [10:11] ; [1:6] [2:8] [3:10] [4:5] [7:14] [9:15] [11:16] [12:13] ; [1:2] [3:4] [5:6] [7:9] [8:10] [11:12] [13:14] [15:16] ; [1:3] [2:4] [5:11] [6:12] [7:8] [9:10] [13:15] [14:16] ; [2:3] [4:13] [5:7] [6:8] [9:11] [10:12] [14:15] ; [2:5] [3:7] [6:9] [8:11] [10:14] [12:15] ; [3:5] [4:7] [10:13] [12:14] ; [4:6] [7:9] [8:10] [11:13] ; [4:5] [6:7] [8:9] [10:11] [12:13] ; [7:8] [9:10] |

#### Table 3: the search over output sets

For each $n$, the table gives the least size $\hat S(n)$, the number of new sets on each level (the first number is level 1), and one network found with the comparators taken in the order of the algorithm.

| n | least size | new sets kept on levels 1 to size-1 | sets seen before the answer | a network found |
|---|---|---|---|---|
| 2 | 1 |  | 1 | [1:2] |
| 3 | 3 | 3, 2 | 6 | [1:2] [1:3] [2:3] |
| 4 | 5 | 6, 11, 15, 8 | 43 | [1:2] [3:4] [1:3] [2:4] [2:3] |
| 5 | 9 | 10, 35, 85, 156, 173, 94, 22, 4 | 580 | [1:2] [1:3] [1:4] [1:5] [2:3] [4:5] [2:4] [3:5] [3:4] |
| 6 | 12 | 15, 85, 320, 1021, 2617, 4825, 5490, 3563, 1203, 177, 14 | 19333 | [1:2] [1:3] [2:3] [4:5] [4:6] [1:4] [5:6] [2:5] [2:4] [3:6] [3:4] [4:5] |
| 7 | 16 | 21, 175, 945, 4361, 17892, 61724, 172313, 370350, 538584, 473805, 234611, 58520, 6856, 410, 24 | 1940592 | [1:2] [1:3] [2:3] [4:5] [1:4] [6:7] [1:6] [4:6] [3:6] [5:7] [2:5] [2:4] [3:4] [6:7] [5:6] [4:5] |

#### Table 4: a run of the network for 9 lines

The input is $(5,1,4,9,7,2,8,3,6)$. The row of each level shows the vector after the level.

| Level | Comparators | Vector after the level |
|---|---|---|
| start |  | (5,1,4,9,7,2,8,3,6) |
| 1 | [1:4] [2:8] [3:6] [5:9] | (5,1,2,9,6,4,8,3,7) |
| 2 | [1:8] [3:5] [4:9] [6:7] | (3,1,2,7,6,4,8,5,9) |
| 3 | [1:3] [2:4] [5:6] [8:9] | (2,1,3,7,4,6,8,5,9) |
| 4 | [2:5] [4:7] [6:8] | (2,1,3,7,4,5,8,6,9) |
| 5 | [1:2] [3:5] [4:6] [7:9] | (1,2,3,5,4,7,8,6,9) |
| 6 | [3:4] [5:6] [7:8] | (1,2,3,5,4,7,6,8,9) |
| 7 | [2:3] [4:5] [6:7] | (1,2,3,4,5,6,7,8,9) |

#### Table 5: delay of the networks

The delay of each network of Table 1 is the number of its levels. The column "bound" is $\lceil\lg n\rceil$. The last column is $\hat T(n)$ found by the search over levels, computed for $n\le6$.

| n | delay of the Table 1 network | bound ceil(lg n) | least delay found by search |
|---|---|---|---|
| 1 | 0 | 0 | 0 |
| 2 | 1 | 1 | 1 |
| 3 | 3 | 2 | 3 |
| 4 | 3 | 2 | 3 |
| 5 | 5 | 3 | 5 |
| 6 | 6 | 3 | 5 |
| 7 | 6 | 3 | not computed |
| 8 | 6 | 3 | not computed |
| 9 | 7 | 4 | not computed |
| 10 | 8 | 4 | not computed |
| 11 | 8 | 4 | not computed |
| 12 | 9 | 4 | not computed |
| 13 | 10 | 4 | not computed |
| 14 | 10 | 4 | not computed |
| 15 | 10 | 4 | not computed |
| 16 | 10 | 4 | not computed |

#### Table 5b: networks with the least delay

Each row is a network found by the search over levels, written level by level. Its size is not the least size.

| n | delay | size | levels of a network with the least delay |
|---|---|---|---|
| 2 | 1 | 1 | [1:2] |
| 3 | 3 | 3 | [2:3] ; [1:2] ; [2:3] |
| 4 | 3 | 5 | [1:2] [3:4] ; [1:3] [2:4] ; [2:3] |
| 5 | 5 | 9 | [4:5] ; [2:4] [3:5] ; [1:3] [4:5] ; [1:2] [3:4] ; [2:3] [4:5] |
| 6 | 5 | 12 | [3:4] [5:6] ; [1:2] [3:5] [4:6] ; [1:3] [2:6] [4:5] ; [2:4] [3:5] ; [2:3] [4:5] |

#### Table 6: lower bound for merging networks

For $n=2^m$ the columns are the bound of Floyd's theorem, $(m+2)2^{m-1}$, and the size $C(n,n)=m2^m+1$ of the odd-even merge. The last column gives the exact $\hat M_{\mathrm i}(n)$ found by search, for $n\le4$.

| n=2^m | bound (m+2)2^(m-1) | size C(n,n) of the odd-even merge | exact least size found |
|---|---|---|---|
| 1 | 1 | 1 | 1 |
| 2 | 3 | 3 | 3 |
| 4 | 8 | 9 | 9 |
| 8 | 20 | 25 | not computed |
| 16 | 48 | 65 | not computed |
| 32 | 112 | 161 | not computed |

The search over sets, in the form of the algorithm of this part with the start set replaced by the inputs that are sorted on the odd lines and on the even lines, gives the exact values $\hat M_{\mathrm i}(n)=1,3,6,9$ for $n=1,\dots,4$. The numbers of sets seen before the answer were 1 for n=1, 12 for n=2, 321 for n=3, 26036 for n=4, with the comparators taken in the order $[1:2],[1:3],\dots$.

#### Table 6b: the three classes of the proof

The odd-even merge on $4n$ lines (two lists of $2n$ on alternate lines) is split into the classes of the proof. The program checks that the class A comparators merge on lines $1,\dots,2n$, that the class B comparators merge on lines $2n+1,\dots,4n$ and that class C has at least $n$ members. The last column is $2\hat M_{\mathrm i}(n)+n$.

| n | size of the merge on 4n lines | class A | class B | class C | 2M(n)+n |
|---|---|---|---|---|---|
| 1 | 3 | 1 | 1 | 1 | 3 |
| 2 | 9 | 3 | 3 | 3 | 8 |
| 3 | 17 | 6 | 6 | 5 | 15 |
| 4 | 25 | 9 | 9 | 7 | 22 |

#### Table 7: exact sizes of selection networks

The rows give $\hat U_t(n)$, $\hat V_t(n)$, $\hat W_t(n)$ for $3\le n\le6$ found by the search over output sets with the output property of the definition as the goal. The last column is the lower bound $(n-t)\lceil\lg(t+1)\rceil$.

| n | t | U_t(n) | V_t(n) | W_t(n) | lower bound (n-t)ceil(lg(t+1)) |
|---|---|---|---|---|---|
| 3 | 1 | 2 | 2 | 2 | 2 |
| 3 | 2 | 2 | 3 | 3 | 2 |
| 4 | 1 | 3 | 3 | 3 | 3 |
| 4 | 2 | 4 | 5 | 5 | 4 |
| 4 | 3 | 3 | 5 | 5 | 2 |
| 5 | 1 | 4 | 4 | 4 | 4 |
| 5 | 2 | 6 | 7 | 7 | 6 |
| 5 | 3 | 6 | 7 | 8 | 4 |
| 5 | 4 | 4 | 7 | 9 | 3 |
| 6 | 1 | 5 | 5 | 5 | 5 |
| 6 | 2 | 8 | 9 | 9 | 8 |
| 6 | 3 | 8 | 10 | 10 | 6 |
| 6 | 4 | 8 | 10 | 12 | 6 |
| 6 | 5 | 5 | 9 | 12 | 3 |

#### Table 8: the chain selection network

For each $t$ and $n$ with $nt\le16$ the program builds the network of the chain theorem with the sorters of Table 1 and runs it on all $2^{nt}$ zero-one inputs, with no failure. The columns are the number of lines $nt$, the size, the bound $(n-1)(2\hat S(t)+t)$ and the lower bound $(nt-t)\lceil\lg(t+1)\rceil$.

| t | n | lines nt | size | (n-1)(2S(t)+t) | lower bound (nt-t)ceil(lg(t+1)) |
|---|---|---|---|---|---|
| 1 | 2 | 2 | 1 | 1 | 1 |
| 1 | 3 | 3 | 2 | 2 | 2 |
| 1 | 4 | 4 | 3 | 3 | 3 |
| 1 | 5 | 5 | 4 | 4 | 4 |
| 1 | 6 | 6 | 5 | 5 | 5 |
| 1 | 7 | 7 | 6 | 6 | 6 |
| 1 | 8 | 8 | 7 | 7 | 7 |
| 2 | 2 | 4 | 4 | 4 | 4 |
| 2 | 3 | 6 | 8 | 8 | 8 |
| 2 | 4 | 8 | 12 | 12 | 12 |
| 2 | 5 | 10 | 16 | 16 | 16 |
| 2 | 6 | 12 | 20 | 20 | 20 |
| 3 | 2 | 6 | 9 | 9 | 6 |
| 3 | 3 | 9 | 18 | 18 | 12 |
| 3 | 4 | 12 | 27 | 27 | 18 |
| 3 | 5 | 15 | 36 | 36 | 24 |
| 4 | 2 | 8 | 14 | 14 | 12 |
| 4 | 3 | 12 | 28 | 28 | 24 |
| 4 | 4 | 16 | 42 | 42 | 36 |

### The exercises

Exercises 17 to 68 of Section 5.3.4 range from routine to research. For this part, start with Exercise 19, which proves that $\hat U_2(n)=2n-4$ and so shows that the bound of Theorem C5.5.3.4.24 is exact for $t=2$, and with Exercise 22, whose monotonicity argument is the one used in that proof. Exercise 21 tests the lemma on deleting a line: it asks what inserting a comparator into a sorting network can do. Exercises 17 to 34 develop the theory of selection, the algebra of formulas and the characterization of the outputs of networks. Exercises 35 to 46 have solutions in X3, and they are the place to see primitive networks, odd-even transposition sort, Van Voorhis's bound $\hat S(n)\ge\hat S(n-1)+\lceil\lg n\rceil$ and Aigner's bound on the delay of merging. The exercises from 47 on lead away from the section: multiset algebra, the hardness of deciding whether a network sorts, periodic networks, multihead sorters, and uniform sorting.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.3.4-17 | 25 | M | The sets U, V and W as sorting classes D_tn | not yet stated | not yet in X3 |
| 5.3.4-18 | 20 | ▶ M | Lower bound for a median network | not yet stated | not yet in X3 |
| 5.3.4-19 | 22 | M | Û_2(n)=2n-4 and V̂_2(n)=2n-3 | not yet stated | not yet in X3 |
| 5.3.4-20 | 28 |  | V̂_3(5)=7 and Û_4(n)<=3n-10 | not yet stated | not yet in X3 |
| 5.3.4-21 | 21 |  | True or false: inserting a comparator into a sorting network | not yet stated | not yet in X3 |
| 5.3.4-22 | 17 | M | Monotonicity of a network (x contained in y, dot product) | not yet stated | not yet in X3 |
| 5.3.4-23 | 18 | M | Permutations obtained from covering 0-1 vectors | not yet stated | not yet in X3 |
| 5.3.4-24 | 21 | ▶ M | Alekseev's range recurrences for l and u | not yet stated | not yet in X3 |
| 5.3.4-25 | 30 | M | All integers between l_k and u_k occur | not yet stated | not yet in X3 |
| 5.3.4-26 | 24 | M | D_nα and P_nα determine each other | not yet stated | not yet in X3 |
| 5.3.4-27 | 20 | ▶ M | Characterization of (xα)_i<=(yα)_i when rows then columns are sorted | not yet stated | not yet in X3 |
| 5.3.4-28 | 20 | ▶ M | Formulas with elementary symmetric functions | not yet stated | not yet in X3 |
| 5.3.4-29 | 20 | M | Merge formulas for the cases 3 and 5 | not yet stated | not yet in X3 |
| 5.3.4-30 | 24 | HM | Canonical form of formulas with and/or | not yet stated | not yet in X3 |
| 5.3.4-31 | 24 | M | Dedekind numbers and δ_4 | not yet stated | not yet in X3 |
| 5.3.4-32 | 28 | M | Green's strings G_i | not yet stated | not yet in X3 |
| 5.3.4-33 | 22 | ▶ M | A function that cannot be the output of a network | not yet stated | not yet in X3 |
| 5.3.4-34 | 23 |  | Whether a given network is a sorting network | not yet stated | not yet in X3 |
| 5.3.4-35 | 20 |  | Adjacent comparators are needed | not yet stated | X3, Exercise 5.3.4-35 |
| 5.3.4-36 | 22 | ▶ | Primitive networks | not yet stated | X3, Exercise 5.3.4-36 |
| 5.3.4-37 | 22 | M | Odd-even transposition sort | not yet stated | X3, Exercise 5.3.4-37 |
| 5.3.4-38 | 43 | ▶ | Young tableaux and primitive sorting networks | not yet stated | X3, Exercise 5.3.4-38 |
| 5.3.4-39 | 25 |  | The middle third of a primitive network | not yet stated | X3, Exercise 5.3.4-39 |
| 5.3.4-40 | 44 | HM | Random primitive comparators until a bubble configuration | not yet stated | X3, Exercise 5.3.4-40 |
| 5.3.4-41 | 47 | M | Random irredundant comparators, expected size | not yet stated | X3, Exercise 5.3.4-41 |
| 5.3.4-42 | 25 | ▶ | Van Voorhis: Ŝ(n)>=Ŝ(n-1)+ceil(lg n) | not yet stated | X3, Exercise 5.3.4-42 |
| 5.3.4-43 | 48 |  | Merging networks with fewer than C(m,n) comparators | not yet stated | X3, Exercise 5.3.4-43 |
| 5.3.4-44 | 50 |  | The exact Ŝ(n) for some n>8 | not yet stated | X3, Exercise 5.3.4-44 |
| 5.3.4-45 | 20 | M | Delay of (1,n)-merging without fanout | not yet stated | X3, Exercise 5.3.4-45 |
| 5.3.4-46 | 30 | ▶ | Aigner: merging needs at least ceil(lg(m+n)) stages | not yet stated | X3, Exercise 5.3.4-46 |
| 5.3.4-47 | 47 |  | Whether T(n)<T̂(n) | not yet stated | not yet in X3 |
| 5.3.4-48 | 26 | ▶ | Multiset interpretation of networks | not yet stated | not yet in X3 |
| 5.3.4-49 | 23 | M | Laws of the multiset operations | not yet stated | not yet in X3 |
| 5.3.4-50 | 46 | HM | Identities of the multiset algebra | not yet stated | not yet in X3 |
| 5.3.4-51 | 25 | ▶ M | Redundant comparators (Graham) | not yet stated | not yet in X3 |
| 5.3.4-52 | 32 | ▶ | Rabin: deciding sorting networks is hard | not yet stated | not yet in X3 |
| 5.3.4-53 | 30 |  | Periodic sorting networks | not yet stated | not yet in X3 |
| 5.3.4-54 | 42 |  | Networks of m-sorter modules | not yet stated | not yet in X3 |
| 5.3.4-55 | 23 |  | A permutation network for five elements with eight modules | not yet stated | not yet in X3 |
| 5.3.4-56 | 25 | ▶ | A standard network that fails on exactly one 0-1 vector | not yet stated | not yet in X3 |
| 5.3.4-57 | 35 | M | Even-odd merge with optimum delay | not yet stated | not yet in X3 |
| 5.3.4-58 | 21 |  | Dugundji's multihead sorter terminates | not yet stated | not yet in X3 |
| 5.3.4-59 | 30 | ▶ | Armstrong and Nelson: the largest n-1 elements by a multihead sorter | not yet stated | not yet in X3 |
| 5.3.4-60 | 26 |  | The first pass places the smallest key iff h[k+1]<=2h[k] | not yet stated | not yet in X3 |
| 5.3.4-61 | 34 |  | Hopcroft's perfect sorter for 23 elements | not yet stated | not yet in X3 |
| 5.3.4-62 | 49 |  | The largest N for m-head perfect sorters | not yet stated | not yet in X3 |
| 5.3.4-63 | 23 |  | Pratt: heads at powers of two, passes for a 0-1 sequence | not yet stated | not yet in X3 |
| 5.3.4-64 | 24 |  | Uniform sorting equals quicksort | not yet stated | not yet in X3 |
| 5.3.4-65 | 38 | M | Average comparisons of restricted uniform sorting | not yet stated | not yet in X3 |
| 5.3.4-66 | 29 | M | Worst case of restricted uniform sorting | not yet stated | not yet in X3 |
| 5.3.4-67 | 48 | M | Beus: is quicksort optimal among uniform algorithms | not yet stated | not yet in X3 |
| 5.3.4-68 | 25 |  | Demuth: bubble sort is optimal for the machine model | not yet stated | not yet in X3 |

### Lean

Nothing in this part is formalized in Lean. The networks, the zero-one principle and the bounds rest on the proofs above and on the exhaustive runs reported in the tables, and the searches for exact sizes and delays are programs whose output is quoted, not Lean proofs. A Lean version would model a network as a list of pairs of indices acting on functions from `Fin n` to a linear order, and the zero-one principle for output properties would then follow from the same induction as in Part 1. The ceiling of the logarithm that appears throughout is `Nat.clog 2 n` in Mathlib.

### Notes and history

TAOCP traces the study of sorting networks to P. N. Armstrong, R. J. Nelson and D. G. O'Connor, about 1954. For the sizes of eq. (11) it credits its own network for 9 lines to R. W. Floyd (1964), its network for 10 lines to A. Waksman (1969), its network for 13 lines to a computer search by H. Juillé (1995), and its networks for 12 and 16 lines to G. Shapiro and M. W. Green; it obtains good networks for 11, 14 and 15 lines by deleting the bottom line of the next larger one. The networks for 9 and 10 lines in Table 2 have delays 7 and 8, so they are not the networks that TAOCP draws for these sizes, and Table 2 makes no claim of authorship; each list is checked by the zero-one run of Table 1. TAOCP credits the selection construction of eq. (17) and Theorem A to V. E. Alekseev, and Theorem F to R. W. Floyd. The exact sizes for $n\le7$, the exact delays for $n\le6$, the table of selection networks and the interleaved form of Floyd's bound with its class check were computed for this handbook.
