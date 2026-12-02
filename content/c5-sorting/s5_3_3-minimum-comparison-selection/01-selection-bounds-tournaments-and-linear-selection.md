---
title: Selection bounds, the runner-up tournament, replacement selection and linear selection
follows: "5.3.3"
nodes: [5.3.3-def-selection, 5.3.3-(1), Theorem 5.3.3S, 5.3.3-(6), 5.3.3-(11), 5.3.3-(12), Theorem 5.3.3L]
sources: [Knu98]
reads_with: []
requires: [P3, P4, C5.5.2.3, C5.5.3.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Selection bounds, the runner-up tournament, replacement selection and linear selection

### Overview

Sorting finds the $t$th largest of $n$ keys in about $n\lg n$ comparisons, and the largest alone needs only $n-1$. Section 5.3.3 asks how the least cost grows between these two extremes. The answer for $t=2$ is exact, and a knock-out tournament reaches it. For larger $t$ the section proves a lower bound by counting the leaves of the comparison tree, gets upper bounds from tournaments that keep a reserve of keys, and ends with a method whose cost is linear in $n$ for every $t$. It builds on the comparison trees and merge insertion of Section 5.3.1 and on the notion of a partial order from Section 5.2.3.

### The ideas

Every key except the largest must lose a comparison, because a key that never lost could still be the largest. One comparison has one loser, so naming the largest of $n$ keys takes at least $n-1$ comparisons, and the knock-out tournament uses exactly that many. This is the first sign of the method used throughout: count what each key must have suffered before the answer can be known.

A method that has found the $t$th largest key $x$ knows more than $x$. Any key that is not related to $x$ by the comparisons made could be placed on either side of $x$ in some input, and then $x$ would not have a fixed rank. So at a leaf of the tree every other key is known to be above $x$ or known to be below it, and the leaf determines a set $T$ of $t-1$ keys, the keys above the answer.

That gives a way to count leaves. For a fixed set $T$, the inputs with top set $T$ force at least $n-t$ real comparisons among the other keys, because the largest of $n-t+1$ keys needs $n-t$ losers; hence at least $2^{n-t}$ leaves belong to $T$. There are $\binom{n}{t-1}$ sets $T$ and the leaves of different sets are different, so the tree has many leaves and therefore great height.

For upper bounds, the second largest key lost to the champion of a knock-out tournament, so it is the best of the keys the champion beat, and there are at most $\lceil\lg n\rceil$ of those. For larger $t$, keep a tournament on only $n-t+2$ keys. Its winner is above $n-t+1$ others, so it cannot be the $t$th largest; replace it by a reserve key, replay one path of the tree, and repeat. This is replacement selection.

Replacement selection costs about $t\lg n$ and is poor for the median. A better idea is to throw away a fixed fraction of the keys at each stage. Split the keys into groups of seven, sort each group, and find the median $x$ of the group medians. Then at least $4q+3$ keys lie above $x$ and as many below, out of $14q+7$, so $x$ cuts the problem to at most $10q+3$ keys. Finding $x$ is a selection on about $n/7$ keys and the cut leaves at most about $5n/7$, so the cost obeys a recurrence of the form $T(n)\le T(n/7)+T(5n/7)+cn$. Since $\frac17+\frac57<1$, its solution is linear.

### Definitions, results and proofs

The first task is to say what is being minimised. Selecting one rank and ranking the top $t$ keys are different problems, and the section needs both.

**Definition C5.5.3.3.1 (selection numbers V and W, TAOCP Section 5.3.3).** Let $1\le t\le n$. A selection algorithm for $(n,t)$ is a comparison tree for $n$ different keys such that every leaf names one key as the $t$th largest key of every input that reaches it. $V_t(n)$ is the least height of such a tree. A ranking algorithm for $(n,t)$ is a tree such that every leaf names the largest, the second largest, up to the $t$th largest key of every input that reaches it, in this order. $W_t(n)$ is the least height of such a tree.

Node: 5.3.3-def-selection · Lean: not yet stated

The trees are those of Section 5.3.1. Ranking asks for the top $t$ keys in order, which is more information than selection asks for, so one expects $V_t(n)\le W_t(n)$. A comparison whose answer already follows from the answers on the path is never needed, and a tree of least height can be taken without such comparisons.

For $n=3$ and $t=2$ the median of $a,b,c$ is wanted. Test $a:b$, then the larger of the two against $c$, and, when $c$ is below the larger one, the smaller of the two against $c$; this tree has height 3, so $V_2(3)\le3$. The counting theorem below gives $V_2(3)\ge3-2+\lceil\lg3\rceil=3$, so $V_2(3)=3$ and no tree of height 2 exists. For $n=4$ and $t=1$ the tournament $a:b$, $c:d$, and then the two winners makes 3 comparisons on every path and names the largest key, so $V_1(4)\le3$; every other key must lose a comparison, so $V_1(4)\ge3$ by part (c) of the next theorem, and $V_1(4)=W_1(4)=3$.

**Theorem C5.5.3.3.2 (first facts, TAOCP eqs. 5.3.3(1) to (5)).** For $1\le t\le n$ the following hold. (a) $V_t(n)=V_{n+1-t}(n)$. (b) $V_t(n)\le W_t(n)$. (c) $V_1(n)=W_1(n)=n-1$. (d) $W_{n-1}(n)=W_n(n)=S(n)$, where $S(n)$ is the least number of comparisons that sort $n$ keys.

Node: 5.3.3-(1) · Lean: not yet stated

Each part is a one-line observation. Part (a) says that turning a tree upside down turns the largest into the smallest, part (b) that a ranking contains the answer, part (c) is the count of losers, and part (d) says that once the top $n-1$ keys are ranked the last one is known.

*Proof.* (a) Read every comparison $x_i:x_j$ of a selection tree for $(n,t)$ with its answer reversed. The tree then finds the $t$th smallest key, which is the $(n+1-t)$th largest, and its height is unchanged.

(b) A tree that ranks the top $t$ keys in order names the $t$th largest key at each leaf, so it is a selection tree.

(c) Every key except the largest must lose at least one comparison on every path, or it could be the largest in another input. One comparison has one loser, so a path has at least $n-1$ comparisons. The knock-out tournament, which compares keys in pairs and pairs the winners again until one is left, uses $n-1$ comparisons and also names the largest key. So $V_1(n)=n-1$, and the same tournament shows $W_1(n)\le n-1$, which with (b) gives $W_1(n)=n-1$.

(d) By definition $W_n(n)=S(n)$. A tree that sorts all $n$ keys ranks the top $n-1$ keys, so $W_{n-1}(n)\le W_n(n)$. A tree that ranks the top $n-1$ keys in order leaves one key, which must be the smallest, so it also sorts all $n$ keys, and $W_{n-1}(n)\ge W_n(n)$. Hence $W_{n-1}(n)=W_n(n)=S(n)$. $\square$

The exact tables below show the facts at work: $V_1(6)=5$, $V_2(5)=V_4(5)=6$ and $W_6(6)=W_5(6)=S(6)=10$.

To bound $V_t(n)$ from below one needs to know what a leaf of a selection tree has learned. It has learned a good deal more than the answer.

**Lemma C5.5.3.3.3 (the answer fixes a partition, added by the handbook; it is the claim of Exercise 5.3.3-2).** Let a comparison tree find the $t$th largest key at a leaf. Then at this leaf every key other than the answer $x$ is known to be above $x$ or known to be below $x$. Exactly $t-1$ keys are known to be above $x$.

Node: none · Lean: not yet stated

*Proof.* The idea is that a key left unrelated to $x$ gives two inputs that reach the same leaf and put $x$ at different ranks. The answers on the path define a partial order $P$ on the keys, and the inputs that reach the leaf are the linear extensions of $P$. Let $U=\{u:u>x\text{ in }P\}$, $D=\{d:d<x\text{ in }P\}$ and $N$ the set of the keys other than $x$ that are in neither set. Three facts follow from transitivity. No key of $N$ lies below a key of $D\cup\{x\}$, because it would then be below $x$. No key of $N$ lies above a key of $U\cup\{x\}$, because it would then be above $x$. And no key of $U\cup\{x\}$ lies below a key of $D$.

Make a list of all keys in two ways, from the smallest key to the largest. In the first list put $D\cup N$ first, then $x$, then $U$, each block in an order that extends $P$. In the second list put $D$ first, then $x$, then $N\cup U$ in an order that extends $P$. A relation $a<b$ of $P$ that goes against a list would need $a$ in a later block than $b$. By the facts above no such relation exists, so both lists are linear extensions of $P$, that is, both are inputs that reach the leaf. In the first input $x$ has rank $|U|+1$ from the top, and in the second input it has rank $|U|+|N|+1$. The leaf names $x$ as the $t$th largest for both inputs, so $|U|+1=t=|U|+|N|+1$. So $N$ is empty and $|U|=t-1$. $\square$

The lemma is what makes counting possible: each leaf carries a set $T$ of $t-1$ keys, and the sets can be counted.

**Theorem C5.5.3.3.4 (a lower bound by counting leaves, added by the handbook; Exercise 5.3.3-4 states the same bound for $W_t(n)$, after F. Fussenegger and H. N. Gabow).** For $1\le t\le n$,
$$V_t(n)\ \ge\ n-t+\Big\lceil\lg\binom{n}{t-1}\Big\rceil .$$

Node: none · Lean: not yet stated

For $t=2$ the bound is $n-2+\lceil\lg n\rceil$, and for $t=1$ it is $n-1$. For $n=7$ and $t=3$ it is $4+\lceil\lg21\rceil=9$, while the exact value is $V_3(7)=10$, so the bound is not always sharp. Table 2 lists it for all $n\le8$.

*Proof.* The leaves are grouped by the set $T$ of keys above the answer, and each group is shown to be large; a tree of height $h$ has at most $2^h$ leaves, which then bounds $h$. Take a selection tree for $(n,t)$ of least height $h$. Remove every comparison whose answer is already fixed by the answers above it on the path. This does not raise the height, so after it each node has two non-empty subtrees: both answers occur for some input.

By the Lemma each leaf determines the set $T$ of the $t-1$ keys above the answer. Let $\Lambda_T$ be the set of leaves with the set $T$. The sets $\Lambda_T$ are disjoint.

Fix $T$, and let $I_T$ be the set of inputs in which the keys of $T$ are the $t-1$ largest. All leaves reached by $I_T$ belong to $\Lambda_T$. Follow a path reached by some input of $I_T$. Every comparison between a key of $T$ and a key outside $T$ has the answer "the key of $T$ is larger" on this path. Let $R$ be the tree of paths reached by $I_T$, where a node with only one reachable subtree is contracted.

Consider a node of $R$ at which two keys $a,b$ outside $T$ are compared. The answers above it on the path say that $T$ is above the rest. A chain of known relations that leads from $a$ to $b$ cannot pass through a key of $T$, because no known relation puts a key of $T$ below a key outside $T$. So if the answer were fixed by the path, it would be fixed by relations among the keys outside $T$ alone, and this is excluded by the removal of such comparisons. Hence both answers occur for inputs of $I_T$, and the node has two subtrees in $R$.

Now follow a path of $R$ to a leaf with answer $x$. All $n-t$ keys outside $T$ other than $x$ are known to be below $x$. A chain from such a key $y$ up to $x$ cannot pass through $T$ either, so $y$ has lost a comparison to a key outside $T$ on this path. These $n-t$ losers are different keys, and each loss comes from a different comparison. So the path contains at least $n-t$ nodes at which two keys outside $T$ are compared, and each of them has two subtrees in $R$. A binary tree in which every path has at least $k$ such nodes has at least $2^k$ leaves. So $|\Lambda_T|\ge2^{n-t}$.

There are $\binom{n}{t-1}$ sets $T$ and the leaves are different, so the tree has at least $\binom{n}{t-1}2^{n-t}$ leaves. A tree of height $h$ has at most $2^h$ leaves. So $h\ge n-t+\lg\binom{n}{t-1}$, and $h$ is an integer. $\square$

Since $V_t(n)\le W_t(n)$, the theorem also proves the bound of Exercise 5.3.3-4 for $W_t(n)$.

The bound is sharp for the second largest key, and a tournament proves it. The runner-up algorithm below supplies the matching upper bound.

**Theorem C5.5.3.3.5 (second largest key, TAOCP Theorem 5.3.3S, Schreier and Kislitsyn).** For $n\ge2$,
$$V_2(n)=W_2(n)=n-2+\lceil\lg n\rceil .$$

Node: Theorem 5.3.3S · Lean: not yet stated

The lower bound is the case $t=2$ of the counting theorem, and the upper bound comes from the tournament, which ranks the top two keys. The exhaustive search gives $V_2(n)=3,4,6,7,8,9$ for $n=3,\ldots,8$, the values of $n-2+\lceil\lg n\rceil$, and Table 5 lists the formula up to $n=16$.

*Proof.* By the counting theorem with $t=2$, $V_2(n)\ge n-2+\lceil\lg n\rceil$. By the first facts (b), $V_2(n)\le W_2(n)$. The algorithm RunnerUp below ranks the two largest keys with at most $n-2+\lceil\lg n\rceil$ comparisons, so $W_2(n)\le n-2+\lceil\lg n\rceil$. $\square$

For larger $t$ no formula this clean is known, but a tournament that is replayed after each removal gives an upper bound for the ranking problem.

**Theorem C5.5.3.3.6 (tree selection, TAOCP eq. 5.3.3(6), Kislitsyn).** For $1\le t\le n$,
$$W_t(n)\le n-t+\sum_{n+1-t<j\le n}\lceil\lg j\rceil .$$

Node: 5.3.3-(6) · Lean: not yet stated

The bound is the cost of the first $t$ stages of tree selection sorting on a complete binary tree with $n$ leaves, with the comparisons against $-\infty$ left out. Its proof follows the multiset $\mu(\alpha)$ of path lengths of the tree, the multiset of the depths of the internal nodes, and shows that the worst case over all inputs is dominated by it; the argument is in the section text, in the passage after (6), and is not reproduced here. Table 3 checks the bound against the exact values of $W_t(n)$ for $n\le7$. For $t=1$ and $t=2$ equality holds.

When only one rank is wanted, a cheaper tournament is possible, because the keys that are removed need not be ranked.

**Theorem C5.5.3.3.7 (replacement selection, TAOCP eq. 5.3.3(11), Hadian and Sobel).** For $2\le t\le n$,
$$V_t(n)\le n-t+(t-1)\lceil\lg(n+2-t)\rceil .$$

Node: 5.3.3-(11) · Lean: not yet stated

Hold a knock-out tournament on $s=n-t+2$ keys and keep the other $t-2$ keys in reserve. The winner is above $s-1=n-t+1$ keys, so it is above too many keys to be the $t$th largest. Replace it, replay, and repeat. For $n=9$ and $t=4$ the bound is $5+3\cdot3=14$, and the hand run below costs 13. Table 4 gives the worst case over all inputs for $n\le7$, and it equals the bound for all these $n$ and $t\ge2$.

*Proof.* The proof has two parts, which show that the algorithm ReplaceSelect below is correct and then count its comparisons. For correctness, call the keys in the tree the live keys. The algorithm removes $t-1$ keys in all, the $t-2$ winners that are replaced by reserve keys and the winner that is replaced by $-\infty$. When a winner $w$ is removed, the tree holds $s=n-t+2$ live keys, and $w$ is larger than the other $n-t+1$ of them. So at most $t-1$ keys of the whole input are at least as large as $w$, and the rank of $w$ is at most $t-1$. The removed keys are different, there are $t-1$ of them, and each has rank at most $t-1$, so they are exactly the $t-1$ largest keys. After the last removal the tree holds the other $n-t+1$ keys, and its winner is the largest of them, which is the $t$th largest key of the input.

For the cost, the first tournament on $s=n-t+2$ keys costs $s-1=n-t+1$ comparisons. Each of the $t-2$ replacements changes one leaf, and the replay compares along one path of the tree, of at most $\lceil\lg s\rceil$ comparisons. The final removal puts $-\infty$ at the leaf of the winner and replays one path, where the comparison at the first level is against $-\infty$ and is free. This costs at most $\lceil\lg s\rceil-1$ comparisons. The total is at most $(n-t+1)+(t-2)\lceil\lg s\rceil+\lceil\lg s\rceil-1=n-t+(t-1)\lceil\lg(n+2-t)\rceil$. $\square$

Replacement selection is good for small $t$ and for $t$ near $n$, and it is poor for the median. A linear bound needs a different idea, and the next theorem is the central result of the section.

**Theorem C5.5.3.3.8 (linear selection, TAOCP Theorem 5.3.3L, Rivest and Tarjan after Blum).** If $n>32$ and $1\le t\le n$, then $V_t(n)\le15n-163$.

Node: Theorem 5.3.3L · Lean: not yet stated

The proof is an induction on $n$ that adds the costs of four steps. Small $n$ is handled by sorting. For large $n$, pad the keys with $-\infty$ to a size $7(2q+1)$, sort the groups of seven, take the median $x$ of the group medians by the same theorem on a smaller size, and cut the problem at $x$ with $4q$ more comparisons. The new problem has at most $10q+3$ keys. The constants $15$ and $163$ are chosen so that the four costs add up exactly to a bound of the same form, as the last line of the proof shows.

*Proof.* Let $F(n)=\sum_{k=1}^n\lceil\lg(3k/4)\rceil$ be the worst case of merge insertion (Section 5.3.1). Then $V_t(n)\le F(n)$, because sorting gives every rank. A computation over $33\le n\le1024$ gives $F(n)\le10n-204$, so $V_t(n)\le10n\le15n-163$ when $n\ge33$. The claim holds for $33\le n\le1024$. Now let $n>1024$ and assume the claim for all sizes from 33 to $n-1$.

Choose the least $q$ with $7(2q+1)\ge n$, and set $N=7(2q+1)$. Then $N<n+14$, so $n\ge14q-6$, and $14q+7\ge n>1024$ gives $q\ge73$. Add $N-n$ keys $-\infty$ that are below all real keys and in a fixed order. A comparison that involves such a key has a known answer and costs nothing. The $t$th largest of the $N$ keys is the $t$th largest of the $n$ real keys, because $t\le n$.

Step 1. Split the $N$ keys in $2q+1$ groups of seven and sort every group. Merge insertion sorts seven keys with $F(7)=13$ comparisons, so this costs at most $13(2q+1)$.

Step 2. Let $x$ be the median of the $2q+1$ medians of the groups, that is, the $(q+1)$th largest of them. Since $2q+1>32$, the induction gives $V_{q+1}(2q+1)\le15(2q+1)-163=30q-148$.

Step 3. In $q$ groups the median is above $x$. Each of these groups has its median and the three keys above it above $x$, which is $4$ keys. The same holds below $x$ for the other $q$ groups. The group of $x$ has three keys above $x$ and three below. So $4q+3$ keys are known to be above $x$, and $4q+3$ are known to be below. The $6q$ remaining keys are the three smaller keys of each group with a median above $x$ and the three larger keys of each group with a median below $x$. For a group with median above $x$ and smaller keys $g_1<g_2<g_3$, compare $g_2:x$. If $g_2<x$ then $g_1<x$ too, and one more comparison $g_3:x$ finishes the group. If $g_2>x$ then $g_3>x$ too, and the comparison $g_1:x$ finishes it. The other groups are treated in the same way. This costs two comparisons per group, and at most $4q$ in all.

Step 4. Now $r$ keys are known above $x$ and $N-1-r$ below it. Each of the numbers $r$ and $N-1-r$ is at least $4q+3$ and at most $(4q+3)+6q=10q+3$. If $t=r+1$ then $x$ is the answer. If $t\le r$ the answer is the $t$th largest of the $r$ upper keys. Otherwise it is the $(t-1-r)$th largest of the $N-1-r$ lower keys. In both cases the new size lies between $4q+3\ge295$ and $10q+3<n$, so the induction gives at most $15(10q+3)-163$ comparisons, since $15m-163$ grows with $m$.

Sum. The total is at most $13(2q+1)+(30q-148)+4q+15(10q+3)-163=210q-253$. Also $15(14q-6)-163=210q-253$, and $n\ge14q-6$ gives $210q-253\le15n-163$. $\square$

Table 7 lists the four terms for $q=73,100,200$ and shows that each sum equals $210q-253$.

The upper bounds leave open how much of the gap to the counting bound is real. The last result is a lower bound that is stronger than counting leaves for small $t$.

**Theorem C5.5.3.3.9 (a lower bound of Kirkpatrick, TAOCP eq. 5.3.3(12)).** For $2\le t\le(n+1)/2$,
$$V_t(n)\ge n+t-3+\sum_{j=0}^{t-2}\Big\lceil\lg\frac{n-t+2}{t+j}\Big\rceil .$$

Node: 5.3.3-(12) · Lean: not yet stated

The proof is in D. G. Kirkpatrick, J. ACM 28 (1981), 150 to 165, and is not reproduced here. Table 2 checks the bound against the exact values of $V_t(n)$ for $n\le8$. For $t=2$ it is $n-2+\lceil\lg n\rceil$, which is Theorem S, and for $n=7$ and $t=3$ it gives 9, the same as the counting bound, while the exact value is 10.

### Algorithms and programs

The bounds above are matched by three algorithms. The first is the tournament that finds the two largest keys.

**Algorithm C5.5.3.3.10 (runner-up tournament).** Input: a list $X[1..n]$ of different keys, $n\ge2$. Output: the two largest keys, in order.

Node: Theorem 5.3.3S · Lean: not yet stated

Play a knock-out tournament and write down, for every key, the list of keys it has beaten directly. The champion is the largest key. The second largest lost to the champion, so it is the best among the keys the champion beat, and this list is short.

```text
procedure RunnerUp(X[1..n]):
    round <- the list X[1], ..., X[n]
    beat[k] <- empty list for every key k
    while round has more than one key:
        next <- empty list
        for each adjacent pair (a, b) in round, in order:
            compare a : b;  let w be the larger and l the smaller
            append l to beat[w];  append w to next
        if round has an odd number of keys: append its last key to next
        round <- next
    champion <- the only key of round
    best <- the first key of beat[champion]
    for each other key k in beat[champion]:
        compare best : k;  best <- the larger
    return (champion, best)
```

The input $X=12,7,19,4,15,9$ with $n=6$ has an odd number of keys in the second round, which shows how the unpaired key waits.

| Round | Comparisons | Winners kept | Lists changed |
|---|---|---|---|
| 1 | $12:7$, $19:4$, $15:9$ | 12, 19, 15 | `beat[12]`=7, `beat[19]`=4, `beat[15]`=9 |
| 2 | $12:19$, and 15 has no partner | 19, 15 | `beat[19]`=4, 12 |
| 3 | $19:15$ | 19 | `beat[19]`=4, 12, 15 |

The champion is 19 after $3+1+1=5$ comparisons. The list `beat[19]` is $4,12,15$. The second loop compares $4:12$, which keeps 12, and $12:15$, which keeps 15. The result is $(19,15)$ with $5+2=7$ comparisons, which equals the bound $6-2+\lceil\lg6\rceil=7$, so Table 1 is right that $V_2(6)=7$.

The invariant is that at the start of each round every key of the list `round` is unbeaten, and every key that is not in the list has lost at least one comparison. Every key $k$ that lost is in the list `beat[w]` of the key $w$ that beat it first. The second largest key is beaten only by the largest, so it is in `beat[champion]`. The loops stop because each round shortens the list.

Each comparison of the first loop removes one key from the list `round`, and the loop ends with one key, so it makes $n-1$ comparisons. The list has $\lceil m/2\rceil$ keys after a round on $m$ keys, so there are $\lceil\lg n\rceil$ rounds. The champion plays at most once per round, so `beat[champion]` has at most $\lceil\lg n\rceil$ keys, and the second loop makes at most $\lceil\lg n\rceil-1$ comparisons. The total is at most $n-2+\lceil\lg n\rceil$.

For $t>2$ the same idea, a tournament kept alive by replacing its winner, gives the second algorithm.

**Algorithm C5.5.3.3.11 (replacement selection of Hadian and Sobel).** Input: a list $X[1..n]$ of different keys and a rank $t$ with $2\le t\le n$. Output: the $t$th largest key.

Node: 5.3.3-(11) · Lean: not yet stated

A knock-out tournament on the first $s=n-t+2$ keys is kept in a binary tree with $s$ leaves, and the other $t-2$ keys wait in reserve. The winner is above $n-t+1$ other keys, so it is removed. A reserve key takes its leaf, and one path is replayed.

```text
procedure ReplaceSelect(X[1..n], t):
    s <- n - t + 2
    build a balanced knock-out tree on X[1..s]            # s - 1 comparisons
    for i <- s + 1 to n:                                  # t - 2 replacements
        leaf <- the leaf that holds the winner of the tree
        put X[i] at leaf;  replay the path from leaf to the root
    leaf <- the leaf that holds the winner of the tree
    put -infinity at leaf;  replay the path from leaf to the root
    return the winner of the tree
```

Take $X=14,3,22,8,17,5,29,11,20$ with $n=9$ and $t=4$, so $s=7$ and the reserve is $11,20$. The balanced tree on 7 leaves joins the pairs $(14,3)$ and $(22,8)$, then these two pairs, and on the right the pair $(17,5)$ and then the single key $29$.

| Stage | Comparisons | Winner | Cost |
|---|---|---|---|
| Build the tree | $14:3$, $22:8$, $14:22$, $17:5$, $17:29$, $22:29$ | 29 | 6 |
| Replace 29 by 11 | $17:11$ on the right, $22:17$ at the root | 22 | 2 |
| Replace 22 by 20 | $20:8$, $14:20$, $20:17$ | 20 | 3 |
| Remove 20 | $14:8$ on the left, $14:17$ at the root | 17 | 2 |

The answer is 17, and the sorted keys $3,5,8,11,14,17,20,22,29$ show that 17 is the fourth largest. The cost is $6+2+3+2=13$, one below the bound of 14 in the theorem, so this input is cheaper than the worst case.

The invariant is that after every replay each internal node holds the larger of the keys at its two children, where a comparison with $-\infty$ is not counted, and that every removed key is above at least $n-t+1$ keys, as the proof of the theorem shows. The cost is at most $n-t+1$ for the first tree, at most $\lceil\lg s\rceil$ for each of the $t-2$ replays, and at most $\lceil\lg s\rceil-1$ for the last replay, in all at most $n-t+(t-1)\lceil\lg(n+2-t)\rceil$.

The third algorithm is the recursion behind Theorem L. It is written with a size limit $b$ below which the keys are simply sorted.

**Algorithm C5.5.3.3.12 (linear selection by groups of seven).** Input: a list $X$ of different keys, a rank $t$ with $1\le t\le|X|$, and a size limit $b$. Output: the $t$th largest key.

Node: Theorem 5.3.3L · Lean: not yet stated

If the list has at most $b$ keys, sort it by merge insertion. Otherwise cut the list at the median of the group medians and recurse into the part that contains the answer.

```text
procedure LinearSelect(X, t, b):
    n <- the length of X
    if n <= b:  sort X by merge insertion;  return the t-th largest
    q <- the least integer with 7 * (2q + 1) >= n
    pad X with 7 * (2q + 1) - n keys that are below every real key
    sort each of the 2q + 1 groups of seven by merge insertion
    M <- the list of the 2q + 1 group medians
    x <- LinearSelect(M, q + 1, b)
    for each group other than the group of x:
        classify its three unknown keys against x, using two comparisons
    above <- the keys known to be above x;  below <- the keys known to be below x
    r <- the length of above
    if t = r + 1:  return x
    if t <= r:     return LinearSelect(above, t, b)
    return LinearSelect(below, t - 1 - r, b)
```

The input $X=3,17,9,21,5,12,14,1,19,7,15,10,20,4,18,6,13,2,11,8,16$ with $n=21$, $t=6$ and $b=10$ is far too small for the theorem, since $21=7\cdot3$ gives $q=1$ and the theorem needs $q\ge73$, but it shows each step. The comparison counts come from a program that counts every comparison between real keys.

| Step | Result | Cost |
|---|---|---|
| Sort three groups | $3,5,9,12,14,17,21$ and $1,4,7,10,15,19,20$ and $2,6,8,11,13,16,18$ | 13, 12, 13 |
| Medians and $x$ | the medians are $12,10,11$, and the median of them is $x=11$ | 3 |
| Classify | above: $12,\ldots,21$ with 10 keys, below: $1,\ldots,10$ with 10 keys | 4 |
| Recurse | $t=6\le r=10$, so take the 6th largest of the 10 upper keys, sorted by merge insertion | 22 |

The answer is 16, the sixth largest, as the sorted keys show. The total is $38+3+4+22=67$ comparisons, against $F(21)=66$ for sorting all keys by merge insertion in the worst case. At this size the method gains nothing, which is no surprise, since the constant $15$ is paid for with a large saving only when $n$ is large; Table 9 shows the cost on large inputs.

The invariant is that the $t$th largest of the current list is the answer. After the classification, `above` and `below` hold every key except $x$, with every key of `above` larger than $x$ and every key of `below` smaller, so the rank is $t-r-1$ in `below` when $t>r+1$, and the rank is unchanged in `above`. The invariant does not depend on $b$, so the program is correct for every $b\ge1$, and each recursive call is on a shorter list, so it stops. The proof of the cost bound uses $b=1024$ and then gives at most $15n-163$ comparisons for $n>32$.

### Tables

The values below are computed by python3. The exact values come from an exhaustive search over all comparison trees, with the states stored as partial orders up to relabelling; the search for $V_t(n)$ ran for $n\le8$ and for $W_t(n)$ for $n\le7$.

#### Table 1: exact values of V_t(n)

| $n$ | $V_1(n)$ | $V_2(n)$ | $V_3(n)$ | $V_4(n)$ | $V_5(n)$ | $V_6(n)$ | $V_7(n)$ | $V_8(n)$ |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 |  |  |  |  |  |  |  |
| 2 | 1 | 1 |  |  |  |  |  |  |
| 3 | 2 | 3 | 2 |  |  |  |  |  |
| 4 | 3 | 4 | 4 | 3 |  |  |  |  |
| 5 | 4 | 6 | 6 | 6 | 4 |  |  |  |
| 6 | 5 | 7 | 8 | 8 | 7 | 5 |  |  |
| 7 | 6 | 8 | 10 | 10 | 10 | 8 | 6 |  |
| 8 | 7 | 9 | 11 | 12 | 12 | 11 | 9 | 7 |

The rows are symmetric by part (a) of the first facts. The first column is $n-1$ and the second column is $n-2+\lceil\lg n\rceil$.

#### Table 2: lower and upper bounds for V_t(n)

| $n$ | $t$ | counting | Kirkpatrick (12) | exact $V_t(n)$ | Hadian-Sobel (11) |
|---|---|---|---|---|---|
| 3 | 2 | 3 | 3 | 3 | 3 |
| 4 | 2 | 4 | 4 | 4 | 4 |
| 5 | 2 | 6 | 6 | 6 | 6 |
| 5 | 3 | 6 | 6 | 6 | 6 |
| 6 | 2 | 7 | 7 | 7 | 7 |
| 6 | 3 | 7 | 8 | 8 | 8 |
| 7 | 2 | 8 | 8 | 8 | 8 |
| 7 | 3 | 9 | 9 | 10 | 10 |
| 7 | 4 | 9 | 9 | 10 | 12 |
| 8 | 2 | 9 | 9 | 9 | 9 |
| 8 | 3 | 10 | 11 | 11 | 11 |
| 8 | 4 | 10 | 11 | 12 | 13 |

The column "counting" is the theorem on counting leaves, "Kirkpatrick" is (12), and "Hadian-Sobel" is (11) with the better of $t$ and $n+1-t$. In every row counting $\le$ exact $\le$ Hadian-Sobel and Kirkpatrick $\le$ exact. The Hadian-Sobel bound equals the exact value in all rows with $n\le6$ and for $t\le3$ at $n=7,8$, and it is above the exact value for $t=4$ at $n=7,8$.

#### Table 3: the exact W_t(n) and the bound of Kislitsyn

| $n$ | $t$ | exact $W_t(n)$ | bound (6) |
|---|---|---|---|
| 3 | 1 | 2 | 2 |
| 3 | 2 | 3 | 3 |
| 3 | 3 | 3 | 3 |
| 4 | 1 | 3 | 3 |
| 4 | 2 | 4 | 4 |
| 4 | 3 | 5 | 5 |
| 4 | 4 | 5 | 5 |
| 5 | 1 | 4 | 4 |
| 5 | 2 | 6 | 6 |
| 5 | 3 | 7 | 7 |
| 5 | 4 | 7 | 8 |
| 5 | 5 | 7 | 8 |
| 6 | 1 | 5 | 5 |
| 6 | 2 | 7 | 7 |
| 6 | 3 | 9 | 9 |
| 6 | 4 | 10 | 10 |
| 6 | 5 | 10 | 11 |
| 6 | 6 | 10 | 11 |
| 7 | 1 | 6 | 6 |
| 7 | 2 | 8 | 8 |
| 7 | 3 | 10 | 10 |
| 7 | 4 | 11 | 12 |
| 7 | 5 | 13 | 13 |
| 7 | 6 | 13 | 14 |
| 7 | 7 | 13 | 14 |

The bound (6) holds in every row. It is exact for $t\le3$ in every row shown, and the exact value is below it for some larger $t$.

#### Table 4: the worst case of replacement selection

| $n$ | $t$ | worst case over all inputs | bound (11) |
|---|---|---|---|
| 2 | 2 | 1 | 1 |
| 3 | 2 | 3 | 3 |
| 3 | 3 | 2 | 2 |
| 4 | 2 | 4 | 4 |
| 4 | 3 | 5 | 5 |
| 4 | 4 | 3 | 3 |
| 5 | 2 | 6 | 6 |
| 5 | 3 | 6 | 6 |
| 5 | 4 | 7 | 7 |
| 5 | 5 | 4 | 4 |
| 6 | 2 | 7 | 7 |
| 6 | 3 | 9 | 9 |
| 6 | 4 | 8 | 8 |
| 6 | 5 | 9 | 9 |
| 6 | 6 | 5 | 5 |
| 7 | 2 | 8 | 8 |
| 7 | 3 | 10 | 10 |
| 7 | 4 | 12 | 12 |
| 7 | 5 | 10 | 10 |
| 7 | 6 | 11 | 11 |
| 7 | 7 | 6 | 6 |

Each entry is the largest number of comparisons of ReplaceSelect over all $n!$ inputs, found by running the algorithm on all permutations, next to the bound of the theorem. The two columns are equal in every row. The table runs the algorithm for the rank $t$ as given, and for $t>(n+1)/2$ the run for the symmetric rank $n+1-t$ can cost less: for $n=6$ and $t=5$ the table gives 9, the run for $t=2$ costs 7, and $V_5(6)=7$ by Table 1. For $n=6$ and $t=4$ the worst case 8 equals $V_4(6)$.

#### Table 5: the formula of Theorem S

| $n$ | $n-2+\lceil\lg n\rceil$ | exact $V_2(n)$ by search |
|---|---|---|
| 2 | 1 | 1 |
| 3 | 3 | 3 |
| 4 | 4 | 4 |
| 5 | 6 | 6 |
| 6 | 7 | 7 |
| 7 | 8 | 8 |
| 8 | 9 | 9 |
| 9 | 11 |  |
| 10 | 12 |  |
| 11 | 13 |  |
| 12 | 14 |  |
| 13 | 15 |  |
| 14 | 16 |  |
| 15 | 17 |  |
| 16 | 18 |  |

#### Table 6: the least average cost of selection

| $n$ | $\bar V_1(n)$ | $\bar V_2(n)$ | $\bar V_3(n)$ | $\bar V_4(n)$ |
|---|---|---|---|---|
| 2 | 1 |  |  |  |
| 3 | 2 | 8/3 (2.667) |  |  |
| 4 | 3 | 4 |  |  |
| 5 | 4 | 79/15 (5.267) | 88/15 (5.867) |  |
| 6 | 5 | 13/2 (6.500) | 133/18 (7.389) |  |
| 7 | 6 | 1619/210 (7.710) | 5549/630 (8.808) | 977/105 (9.305) |

$\bar V_t(n)$ is the least average number of comparisons over all comparison trees, when all $n!$ orders are equally likely. The values come from dynamic programming over partial orders, with the number of linear extensions as the weight, for $t\le(n+1)/2$. They are not larger than the worst case $V_t(n)$ of Table 1, and for $t=1$ they equal $n-1$.

#### Table 7: the arithmetic of the proof of Theorem L

| $q$ | $n=7(2q+1)$ | sorting groups $13(2q+1)$ | median of medians $30q-148$ | classify $4q$ | recursion $15(10q+3)-163$ | sum | $210q-253$ | $15(14q-6)-163$ |
|---|---|---|---|---|---|---|---|---|
| 73 | 1029 | 1911 | 2042 | 292 | 10832 | 15077 | 15077 | 15077 |
| 100 | 1407 | 2613 | 2852 | 400 | 14882 | 20747 | 20747 | 20747 |
| 200 | 2807 | 5213 | 5852 | 800 | 29882 | 41747 | 41747 | 41747 |

#### Table 8: the median for large n

| $n$ | $t$ | counting bound | approx | Hadian-Sobel (11) | $15n-163$ |
|---|---|---|---|---|---|
| 101 | 51 | 148 | 147.3 | 350 | 1352 |
| 1001 | 501 | 1496 | 1495.7 | 5000 | 14852 |
| 10001 | 5001 | 14995 | 14994.0 | 70000 | 149852 |
| 100001 | 50001 | 149993 | 149992.4 | 850000 | 1499852 |

The column "counting bound" is the exact value of $n-t+\lceil\lg\binom{n}{t-1}\rceil$ at $t=(n+1)/2$. The column "approx" is $\tfrac32n-\tfrac12-\tfrac12\lg(\pi n/2)$, which comes from Stirling's formula in the step below, and the exact value lies between it and it plus one. The column "Hadian-Sobel" is the bound (11) at the same $t$. The last column is the bound of Theorem L. For the median the counting bound is about $1.5n$, replacement selection costs about five times as much already at $n=10001$, and the guarantee $15n-163$ of Theorem L is the larger of the last two columns only because its constant is so big; it is the growth of the other column, like $n\lg n$, that eventually overtakes it.

#### Table 9: the cost of LinearSelect on random inputs

| $n$ | largest cost over 6 runs | $15n-163$ |
|---|---|---|
| 1029 | 5396 | 15272 |
| 2000 | 11156 | 29837 |
| 4000 | 22063 | 59837 |

Each row shows the largest cost of LinearSelect with $b=60$ over six random permutations with random $t$ (seed 5, python3), so it is a typical cost and not a worst case. Every output was checked against the sorted input. The costs lie far below the bound of Theorem L, which is a worst-case guarantee proved with generous constants.

The counting bound for the median can be read off asymptotically. The exact value is $n-t+\lceil\lg\binom{n}{t-1}\rceil$. For $n=2m+1$ and $t=m+1$ this is $m+\lceil\lg\binom{2m+1}{m}\rceil$. Stirling's formula gives $\lg\binom{2m}{m}=2m-\tfrac12\lg(\pi m)+O(1/m)$, and $\binom{2m+1}{m}=\binom{2m}{m}\frac{2m+1}{m+1}$ adds $\lg\frac{2m+1}{m+1}=1+O(1/m)$. With $n=2m+1$ this gives $V_{m+1}(n)\ge\tfrac32n-\tfrac12\lg n+O(1)$. So the median needs at least $\tfrac32n-\tfrac12\lg n+O(1)$ comparisons, and Theorem L shows $15n$ suffice, so $V_{\lceil n/2\rceil}(n)=\Theta(n)$ and the constant lies between $1.5$ and $15$. Replacement selection (11) gives about $\tfrac12n\lg n$, which is larger than $15n$ once $n$ exceeds about $2^{31}$.

### The exercises

Exercise 2 is the lemma that the answer fixes a partition, and Exercises 4 and 3 extend the counting argument of Theorem C5.5.3.3.4; they are the best test of the proof. Exercises 5, 9 and 12 are short exercises on small cases and on replacement selection, and Exercises 10 and 11 find the medians of seven and nine keys with few comparisons by hand. Exercises 6 to 8 refine the tournaments, 16 and 17 select the largest and smallest keys together, and 13, 21 to 27 lead to the research on averages, on the exact values and on randomized adversaries.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.3.3-1 | 15 |  | Why one player of Carroll's tournament was out after winning in Round 3 | not yet stated | not yet in X3 |
| 5.3.3-2 | 25 | ▶ M | Finding the t-th largest also finds the partition into larger and smaller keys | not yet stated | not yet in X3 |
| 5.3.3-3 | 20 |  | The inequalities V_t(n) > V_t(n-1) and the same for W_t(n) | not yet stated | not yet in X3 |
| 5.3.3-4 | 25 | ▶ M | A lower bound for W_t(n) by Fussenegger and Gabow | not yet stated | not yet in X3 |
| 5.3.3-5 | 10 |  | W_3(n) <= V_3(n) + 1 | not yet stated | not yet in X3 |
| 5.3.3-6 | 26 | ▶ M | The second largest key when a partial order is known beforehand (Floyd) | not yet stated | not yet in X3 |
| 5.3.3-7 | 20 | M | Proof of the multiset formula (8) for the path lengths of tree selection | not yet stated | not yet in X3 |
| 5.3.3-8 | 21 | M | Other trees for Kislitsyn's bound | not yet stated | not yet in X3 |
| 5.3.3-9 | 20 | ▶ | The median of five keys in six comparisons by replacement selection | not yet stated | not yet in X3 |
| 5.3.3-10 | 35 |  | The median of seven keys in ten comparisons | not yet stated | not yet in X3 |
| 5.3.3-11 | 38 |  | The median of nine keys in fourteen comparisons (Noshita) | not yet stated | not yet in X3 |
| 5.3.3-12 | 21 |  | V_3(n) <= V_3(n-1) + 2 (Hadian and Sobel) | not yet stated | not yet in X3 |
| 5.3.3-13 | 28 | ▶ HM | Floyd's method: the median in 3n/2 + O(n^(2/3) log n) comparisons on average | not yet stated | not yet in X3 |
| 5.3.3-14 | 20 | ▶ | The least number U_t(n) of comparisons that find the t largest keys without their order, and U_2(5) <= 5 | not yet stated | not yet in X3 |
| 5.3.3-15 | 22 |  | The memory words needed by selection (Pohl) | not yet stated | not yet in X3 |
| 5.3.3-16 | 25 | ▶ | The largest and the smallest key in ceil(3n/2) - 2 comparisons | not yet stated | not yet in X3 |
| 5.3.3-17 | 20 |  | The k largest and l smallest keys in order (Floyd) | not yet stated | not yet in X3 |
| 5.3.3-18 | 20 | M | Groups of five instead of seven in the proof of linear selection | not yet stated | not yet in X3 |
| 5.3.3-19 | 42 | M | Extending the table of least average costs to n = 8 | not yet stated | not yet in X3 |
| 5.3.3-20 | 47 | M | The asymptotic value of the least average cost for t = 2, minus n | not yet stated | not yet in X3 |
| 5.3.3-21 | 32 |  | Ramanan and Hyafil: an upper bound for W_t(2^k + 2^(k+1-t)), exact infinitely often | not yet stated | not yet in X3 |
| 5.3.3-22 | 24 |  | Kirkpatrick's improvement of the bound for V_3(n) | not yet stated | not yet in X3 |
| 5.3.3-23 | 49 | M | The asymptotic value of V for the median | not yet stated | not yet in X3 |
| 5.3.3-24 | 40 | HM | The mean number of comparisons of selection is at most n + t + O(sqrt(n log n)) | not yet stated | not yet in X3 |
| 5.3.3-25 | 35 | ▶ M | Cunto and Munro: a lower bound on the mean | not yet stated | not yet in X3 |
| 5.3.3-26 | 32 | M | Schönhage: bounds on U_t(n) | not yet stated | not yet in X3 |
| 5.3.3-27 | 34 | ▶ M | Randomized adversaries for selection | not yet stated | not yet in X3 |

### Lean

The Lean project has no file for Section 5.3.3, so none of the bounds or algorithms above is stated in it. What a formalisation needs from Mathlib is the ceiling of the binary logarithm, which is `Nat.clog 2 n`; the comparison trees themselves, and the count of their leaves, would have to be defined first, as in Section 5.3.1.

### Notes and history

C. L. Dodgson wrote in 1883 on the unfair prizes of knock-out tennis tournaments, and in 1929 and 1930 H. Steinhaus asked how few matches find the best two players. J. Schreier gave the runner-up method in 1932, and the first correct proof that it is best possible came from S. S. Kislitsyn in 1964, who also proved the bound (6). A. Hadian and M. Sobel gave replacement selection in 1969. M. Blum found a method with $O(n\log\log n)$ comparisons in 1971, and R. Rivest and R. Tarjan proved a linear bound in 1973, which is Theorem L. D. G. Kirkpatrick proved the lower bound (12) in 1981, and J. Eusterbrock found that $V_3(22)=28$, one below the value 29 of the upper bound $n+1+\lceil\lg\frac{n-1}4\rceil+\lceil\lg\frac{n-1}5\rceil$ of Kirkpatrick for $V_3(n)$. The exact values of $V_4(9)$ and $V_5(10)$ were proved by a computer search in 1996. The proof of Theorem S in Section 5.3.3 uses an adversary that forces the champion to meet at least $\lceil\lg n\rceil$ players, whereas the proof here counts leaves, an argument that also gives the bound of Exercise 5.3.3-4 for every $t$.
