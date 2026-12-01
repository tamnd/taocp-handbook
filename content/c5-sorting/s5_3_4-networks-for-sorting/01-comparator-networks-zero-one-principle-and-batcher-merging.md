---
title: Comparator networks, the zero-one principle, Batcher's merging and bitonic sorting
follows: "5.3.4"
nodes: [5.3.4-def-network, 5.3.4-def-size-delay, 5.3.4-def-sorting-network, 5.3.4-zero-one, 5.3.4-(1), 5.3.4-(4), 5.3.4-(10), 5.3.4-(12), 5.3.4-(15)]
sources: [Knu98]
reads_with: []
requires: [P3, P4, C5.5.2.4, C5.5.3.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Comparator networks, the zero-one principle, Batcher's merging and bitonic sorting

### Overview

A comparison tree decides each comparison after it has seen the earlier answers. A comparator network does not. Its comparisons are fixed in advance, and each one puts the smaller of two values on one line and the larger on another. A network has no branches, so many comparisons that touch different lines can run at the same time. Sorting hardware and parallel sorting use this form.

This part defines comparator networks, their size and their delay. It proves the zero-one principle, which cuts the test of a network from all inputs to the $2^n$ vectors of zeros and ones. It builds Batcher's odd-even merging network and proves it correct. It counts its comparators by the recurrence for $C(m,n)$, solves the count for powers of two, and bounds its delay. It builds Batcher's sorting network from the merge and builds the bitonic sorter with a proof. Every network of this part is checked on all zero-one inputs by a program, and the run is in the text.

### The ideas

**Fixed comparisons.** A network is a list $[i_1:j_1],[i_2:j_2],\dots$ of pairs of lines. The comparator $[i:j]$ with $i<j$ leaves the smaller value on line $i$ and the larger on line $j$. The same list serves for every input, so the network is a picture, not a program with tests.

**Only zeros and ones matter.** A comparator commutes with every nondecreasing map $f$ of the values. So a network that fails on some input also fails on the zero-one vector made by a threshold map. To test a network for sorting, run the $2^n$ vectors of zeros and ones. The same argument tests any class of inputs that a nondecreasing map keeps inside the class.

**Merge the odd and the even halves.** To merge two sorted lists, merge their odd-numbered entries and their even-numbered entries, each in its own smaller merge. The two results are almost interleaved in order. Only neighbouring pairs of the interleaved list can be out of order, so one level of comparators finishes the work. The proof counts zeros: the odd merge has at most two more zeros than the even merge.

**Counting by recurrence.** The number of comparators satisfies a recurrence that follows the construction. For two lists of equal length $2^t$ it solves to $t2^t+1$. The sorting network that merges halves recursively has $(t^2-t+4)2^{t-2}-1$ comparators for $2^t$ lines. The solving of the recurrence and the growth of the formula are separate steps, and each has its own table.

**Bitonic sequences.** A sequence that falls and then rises is bitonic. To sort it, sort the odd-numbered entries and the even-numbered entries by the same method, then compare the neighbouring pairs of lines $1:2$, $3:4$, and so on. The count of zeros again shows that at most one pair is out of order. The merge of two sorted lists is a bitonic sorting of the first list reversed and the second.

### Definitions, results and proofs

**Definition C5.5.3.4.1 (comparator and comparator network, TAOCP Section 5.3.4).** A comparator network on $n$ lines is a finite list of comparators $[i:j]$ with $1\le i<j\le n$. It acts on a vector $x=(x_1,\dots,x_n)$ of numbers from left to right. The comparator $[i:j]$ replaces $x_i$ by $\min(x_i,x_j)$ and $x_j$ by $\max(x_i,x_j)$, and leaves the other entries unchanged. The vector at the end is the output of the network on the input $x$.

Node: 5.3.4-def-network · Lean: not yet stated

*Explanation.* This is the standard form: the smaller value always goes to the line with the smaller number. A comparator that puts the larger value on the lower line is called nonstandard. This part uses only the standard form.

*Example 1.* Take the network $[1:3]$ on four lines and the input $(7,4,2,9)$. The comparator compares $7$ with $2$, so line 1 gets $2$ and line 3 gets $7$. The output is $(2,4,7,9)$.

*Example 2.* Take the network $[1:2],[3:4],[1:3]$ on four lines and the input $(6,5,8,1)$. The first comparator gives $(5,6,8,1)$. The second gives $(5,6,1,8)$. The third compares $5$ with $1$ and gives $(1,6,5,8)$. The output is not in order, so this network does not sort.

**Definition C5.5.3.4.2 (size and delay).** The size of a network is its number of comparators. Two comparators are independent if they share no line. Place each comparator at the least level that is above the levels of all earlier comparators that share a line with it. The delay of the network is the number of levels. All comparators of one level touch different lines, so they can run at the same time.

Node: 5.3.4-def-size-delay · Lean: not yet stated

*Explanation.* The delay is the length of the longest chain of comparators in which each shares a line with the next. A network of size $s$ has delay between $1$ and $s$ when $s\ge1$, and delay $0$ when it is empty.

*Example 1.* The network $[1:2],[3:4],[1:3],[2:4],[2:3]$ has size $5$. Levels: $[1:2]$ and $[3:4]$ are on level 1, $[1:3]$ and $[2:4]$ are on level 2, and $[2:3]$ is on level 3. The delay is $3$.

*Example 2.* The network $[1:2],[2:3],[3:4]$ has size $3$. Each comparator shares a line with the one before, so the levels are $1,2,3$ and the delay is $3$. The network $[1:2],[3:4]$ has size $2$ and delay $1$.

**Definition C5.5.3.4.3 (sorting network and merging network).** A comparator network on $n$ lines is a sorting network if its output is $x_1\le x_2\le\dots\le x_n$ for every input. It is an $(m,n)$-merging network if it has $m+n$ lines and puts the output in nondecreasing order for every input whose first $m$ entries and last $n$ entries are each in nondecreasing order. The least size of a sorting network on $n$ lines is $\hat S(n)$, and the least delay is $\hat T(n)$.

Node: 5.3.4-def-sorting-network · Lean: not yet stated

*Explanation.* The hat marks the network form of a number that a comparison tree also defines. A network is a special comparison tree, so $S(n)\le\hat S(n)$.

*Example 1.* The network $[1:2],[2:3],[1:2]$ sorts three lines. The run in Table 1 shows all eight zero-one inputs, and the zero-one principle below turns this into a proof.

*Example 2.* The network $[1:3],[2:3]$ is a $(2,1)$-merging network: lines $1,2$ hold $x_1\le x_2$ and line $3$ holds $y_1$. The input $(2,3,1)$ gives $(1,3,2)$ after $[1:3]$ and $(1,2,3)$ after $[2:3]$. The six sorted zero-one inputs $(0,0,0)$, $(0,0,1)$, $(0,1,0)$, $(0,1,1)$, $(1,1,0)$, $(1,1,1)$ also come out in order. For $(0,1,0)$ the run is $(0,1,0)$ and then $(0,0,1)$. For $(1,1,0)$ it is $(0,1,1)$ and then $(0,1,1)$. The theorem on the odd-even merge below proves that this is a merging network for all inputs.

**Theorem C5.5.3.4.4 (zero-one principle, TAOCP Section 5.3.4).** (a) If $f$ is nondecreasing, a network applied to $f(x)=(f(x_1),\dots,f(x_n))$ gives $f(y)$, where $y$ is its output on $x$. (b) Let $K$ be a set of vectors that is closed under every nondecreasing map $f$ of the reals to the reals. A network sorts all vectors of $K$ if and only if it sorts all vectors of $K$ that have only the entries $0$ and $1$. (c) A network sorts all inputs if and only if it sorts the $2^n$ zero-one vectors. (d) A network sorts all inputs of distinct numbers if and only if it sorts the $2^n$ zero-one vectors.

Node: 5.3.4-zero-one · Lean: not yet stated

*Plan.* Part (a) is an induction over the comparators, using $f(\min(a,b))=\min(f(a),f(b))$. For (b), a failing vector gives a failing zero-one vector by a threshold map. Parts (c) and (d) are special cases, and for (d) a zero-one vector is the image of a vector of distinct numbers.

*Proof.* (a) Let $f$ be nondecreasing. If $a\le b$ then $f(a)\le f(b)$, so $f(\min(a,b))=\min(f(a),f(b))$ and $f(\max(a,b))=\max(f(a),f(b))$. A comparator $[i:j]$ puts $\min$ and $\max$ of two entries on lines $i$ and $j$. So it gives the same vector whether $f$ is applied before or after it. Induction on the number of comparators gives (a).

(b) If the network sorts all of $K$, it sorts the zero-one vectors of $K$. Conversely, suppose it fails on some $x$ in $K$ with output $y$. Then $y_i>y_{i+1}$ for some $i$. Define $f(u)=1$ if $u\ge y_i$ and $f(u)=0$ otherwise. This $f$ is nondecreasing. The vector $f(x)$ lies in $K$ and has only zeros and ones. By (a) its output is $f(y)$, and $f(y_i)=1$, $f(y_{i+1})=0$ because $y_{i+1}<y_i$. So the output of $f(x)$ is not in order, and the network fails on a zero-one vector of $K$.

(c) Take $K$ as all real vectors, which is closed under every $f$.

(d) The set of vectors with distinct entries is not closed under $f$, so (b) does not apply to it directly. If the network sorts all inputs, it sorts the distinct ones. Conversely, let it sort all distinct inputs and let $z$ be a zero-one vector. Choose distinct numbers $x_k$ that keep the order of $z$: give the entries equal to $0$ the values $1,2,\dots$ in the order of their lines, and the entries equal to $1$ the values $n+1,n+2,\dots$. Then $z=f(x)$ for $f(u)=[u>n]$, which is nondecreasing. The output of $x$ is in order, so by (a) the output of $z$ is $f$ of an ordered vector, which is in order. By (c) the network sorts every input. $\square$

*Example 1.* The network $[1:2],[2:3]$ on three lines fails on the zero-one vector $(1,1,0)$. It gives $(1,1,0)$ after the first comparator and $(1,0,1)$ after the second. The threshold map of the proof turns this into a real failure: the input $(5,5,3)$ has the output $(5,3,5)$.

*Example 2.* The network $[1:2],[2:3],[1:2]$ sorts all eight zero-one vectors (Table 1). By part (c) it sorts every input of three numbers, with ties as well.

**Theorem C5.5.3.4.5 (odd-even merge, TAOCP Section 5.3.4, eqs. (1) to (4) and (12)).** Let $m,n\ge1$. The following network $M(m,n)$ merges $x_1\le\dots\le x_m$ with $y_1\le\dots\le y_n$. (i) Merge $x_1,x_3,\dots$ with $y_1,y_3,\dots$ to get $v_1\le v_2\le\dots$, and merge $x_2,x_4,\dots$ with $y_2,y_4,\dots$ to get $w_1\le w_2\le\dots$, each by a network of the same kind. (ii) Compare $w_i$ with $v_{i+1}$ for every $i\ge1$ for which both exist. The output is $v_1,\min(w_1,v_2),\max(w_1,v_2),\min(w_2,v_3),\max(w_2,v_3),\dots$ followed by the unused entries. For $mn\le1$ the network has $mn$ comparators, and for $mn\ge2$ its size is $C(m,n)=C(\lceil m/2\rceil,\lceil n/2\rceil)+C(\lfloor m/2\rfloor,\lfloor n/2\rfloor)+\lfloor (m+n-1)/2\rfloor$. Its delay is at most $1+\lceil\lg\max(m,n)\rceil$.

Node: 5.3.4-(4) · Lean: not yet stated

*Plan.* The proof is by the zero-one principle for the class of two sorted lists, which is closed under nondecreasing maps. A zero-one input is $k$ zeros and $m-k$ ones, then $l$ zeros and $n-l$ ones. Count the zeros of $v$ and $w$. They differ by $0$, $1$ or $2$, and this puts at most one neighbouring pair of the interleaved list out of order.

*Proof.* The sub-merges are correct by induction on $m+n$. The base cases are $m\ge1$, $n=0$ and the like (nothing to do) and $m=n=1$ (one comparator, which merges). For the correctness of the construction, apply part (b) of the zero-one principle with $K$ the set of vectors whose first $m$ and last $n$ entries are sorted. This set is closed under nondecreasing maps. So it is enough to take $x=0^k1^{m-k}$ and $y=0^l1^{n-l}$.

The odd entries $x_1,x_3,\dots$ have $\lceil k/2\rceil$ zeros, and the odd entries of $y$ have $\lceil l/2\rceil$ zeros. So $v$ has $p=\lceil k/2\rceil+\lceil l/2\rceil$ zeros. In the same way $w$ has $q=\lfloor k/2\rfloor+\lfloor l/2\rfloor$ zeros. The difference is $p-q=[k\text{ odd}]+[l\text{ odd}]\in\{0,1,2\}$.

List the entries in the order $z=v_1,w_1,v_2,w_2,\dots$. The entry $v_i$ has position $2i-1$ and $w_i$ has position $2i$, as long as both exist. If $m$ and $n$ are both odd, then $v$ has two entries more than $w$, and the last entry $v_{|w|+2}$ stands at the end. In every other case the lengths of $v$ and $w$ differ by at most one, so the lists run out together or one list has one entry left. The zeros of $z$ are at the positions $2i-1$ for $i\le p$ and $2i$ for $i\le q$.

If $p=q$, the zeros fill the positions $1,\dots,2q$ and $z$ is in order. If $p=q+1$, they fill $1,\dots,2q+1$ and $z$ is in order. If $p=q+2$, the positions $1,\dots,2q+1$ hold zeros, and position $2q+3$ holds the zero $v_{q+2}$. Position $2q+2$ holds $w_{q+1}$, which is a one. If $w_{q+1}$ does not exist, then $k=m$ and $l=n$ are both odd, all entries of $x$ and $y$ are zero, and $z$ is all zero. Otherwise the pair $(w_{q+1},v_{q+2})$ is the only pair out of order, and the comparator that step (ii) places on exactly this pair repairs it. In the first two cases no comparator of step (ii) changes anything, because every pair of neighbours of a sorted vector is in order. So the output is in order for all zero-one inputs, and the network merges.

The size follows from the construction. The two sub-merges have the sizes of the formula. Step (ii) has one comparator for each $i\ge1$ with both $w_i$ and $v_{i+1}$ present. The numbers of entries are $|v|=\lceil m/2\rceil+\lceil n/2\rceil$ and $|w|=\lfloor m/2\rfloor+\lfloor n/2\rfloor$, and $i\le\min(|w|,|v|-1)$. This minimum is $\lfloor(m+n-1)/2\rfloor$: for $m+n$ odd, $|v|=|w|+1=(m+n+1)/2$ and the minimum is $(m+n-1)/2$; for $m,n$ even, $|v|=|w|=(m+n)/2$ and the minimum is $(m+n)/2-1$; for $m,n$ odd, $|v|=|w|+2$ and the minimum is $|w|=(m+n)/2-1$.

For the delay, let $D(m,n)$ be the delay of the network. For $m=n=1$ it is $1=1+\lceil\lg1\rceil$. Let $mn\ge2$ and $M=\max(m,n)\ge2$. The two sub-merges run side by side, and the comparators of step (ii) come after both, on one level. So $D(m,n)\le1+\max(D(\lceil m/2\rceil,\lceil n/2\rceil),D(\lfloor m/2\rfloor,\lfloor n/2\rfloor))$, where $D=0$ if a list is empty. By induction both terms are at most $1+\lceil\lg\lceil M/2\rceil\rceil$, because the second pair has the smaller maximum. For $M\ge2$ we have $\lceil\lg\lceil M/2\rceil\rceil=\lceil\lg M\rceil-1$. So $D(m,n)\le1+\lceil\lg M\rceil$. $\square$

*Explanation.* Table 2 lists $C(m,n)$ for small $m$ and $n$. The program of Table 4 builds the network for all $m,n\le24$ and finds the delay $1+\lceil\lg\max(m,n)\rceil$ exactly, so the bound is an equality in this range.

*Example 1.* For $m=3$ and $n=2$ the recurrence gives $C(3,2)=C(2,1)+C(1,1)+\lfloor4/2\rfloor$. Here $C(2,1)=C(1,1)+C(1,0)+\lfloor2/2\rfloor=1+0+1=2$ and $C(1,1)=1$. So $C(3,2)=2+1+2=5$.

*Example 2.* For $m=n=4$ the recurrence gives $C(4,4)=2C(2,2)+3$. Also $C(2,2)=2C(1,1)+1=3$, so $C(4,4)=9$. This is $t2^t+1$ for $t=2$, as the next theorem says.

**Theorem C5.5.3.4.6 (counts for powers of two, TAOCP Section 5.3.4, eqs. (8) and (10)).** For $t\ge0$, $C(2^t,2^t)=t2^t+1$. The sorting network $B(n)$ made from the merge has size $c(1)=0$, $c(n)=c(\lceil n/2\rceil)+c(\lfloor n/2\rfloor)+C(\lceil n/2\rceil,\lfloor n/2\rfloor)$, and $c(2^t)=(t^2-t+4)2^{t-2}-1$ for $t\ge1$. Its delay is at most $\binom{1+\lceil\lg n\rceil}{2}$.

Node: 5.3.4-(10) · Lean: not yet stated

*Plan.* Both closed forms are proved by induction on $t$ from the recurrences. The delay bound adds the delays of the merges of the successive stages.

*Proof.* For $t=0$, $C(1,1)=1=0\cdot1+1$. For $t\ge1$ the recurrence gives $C(2^t,2^t)=2C(2^{t-1},2^{t-1})+\lfloor(2^{t+1}-1)/2\rfloor=2((t-1)2^{t-1}+1)+2^t-1=(t-1)2^t+2+2^t-1=t2^t+1$.

For $c$, the case $t=1$ is $c(2)=C(1,1)=1=(1-1+4)2^{-1}-1$. For $t\ge2$,
$$c(2^t)=2c(2^{t-1})+C(2^{t-1},2^{t-1})=2\big((t^2-3t+6)2^{t-3}-1\big)+(t-1)2^{t-1}+1.$$
This equals $(t^2-3t+6)2^{t-2}+(2t-2)2^{t-2}-1=(t^2-t+4)2^{t-2}-1$.

For the delay, let $L=\lceil\lg n\rceil$. The network sorts the first $\lceil n/2\rceil$ lines and the last $\lfloor n/2\rfloor$ lines side by side, and then merges. The merge of the two halves has delay at most $1+\lceil\lg\lceil n/2\rceil\rceil=L$. So the delay $D_s(n)$ obeys $D_s(n)\le D_s(\lceil n/2\rceil)+\lceil\lg n\rceil$ for $n\ge2$, with $D_s(1)=0$. Since $\lceil\lg\lceil n/2\rceil\rceil=L-1$, the delays add to $L+(L-1)+\dots+1=L(L+1)/2$. $\square$

*Explanation.* With $n=2^t$ the first formula reads $C(n,n)=n\lg n+1$. The formula for $c$ gives $c(n)=\frac14n\lg^2n-\frac14n\lg n+n-1$. Table 3 gives the exact numbers next to the main term $\frac14n\lg^2n$, so the step from the recurrence to the form and the step to the growth are shown apart.

*Example 1.* For $t=3$: $C(8,8)=3\cdot8+1=25$ and $c(8)=(9-3+4)\cdot2-1=19$. Table 5 gives $c(8)=19$, the same number from the recurrence.

*Example 2.* For $t=4$: $c(16)=(16-4+4)\cdot4-1=63$, and the delay is at most $\binom52=10$. The network built for $n=16$ has size $63$ and delay $10$ (Table 5).

**Theorem C5.5.3.4.7 (bitonic sorting, TAOCP Section 5.3.4, eq. (15)).** A sequence is bitonic if it is $z_1\ge\dots\ge z_k\le\dots\le z_p$ for some $k$. The following network $\mathrm{Bit}(p)$ sorts every bitonic sequence of $p$ lines into nondecreasing order. If $p\le1$ it is empty. Otherwise apply $\mathrm{Bit}(\lceil p/2\rceil)$ to the odd lines $1,3,5,\dots$ and $\mathrm{Bit}(\lfloor p/2\rfloor)$ to the even lines $2,4,\dots$, and then apply the comparators $[2i-1:2i]$ for $1\le i\le\lfloor p/2\rfloor$. Its size is $C'(p)=C'(\lceil p/2\rceil)+C'(\lfloor p/2\rfloor)+\lfloor p/2\rfloor$ and its delay is $\lceil\lg p\rceil$. For $p=2^t$ the size is $t2^{t-1}$, and every comparator joins two lines whose numbers, counted from $0$, differ in exactly one bit.

Node: 5.3.4-(15) · Lean: not yet stated

*Plan.* The class of bitonic sequences is closed under nondecreasing maps and a zero-one bitonic sequence is $1^k0^l1^r$. The two sub-networks sort the odd and even entries, and a count of zeros shows that the interleaved result has at most one pair out of order, which the last level repairs.

*Proof.* By the zero-one principle, part (b), it is enough to treat the sequences $1^k0^l1^r$. For $p\le1$ there is nothing to prove. Let $p\ge2$. A subsequence of $1^k0^l1^r$ has the form $1^{k'}0^{l'}1^{r'}$, so it is bitonic, and by induction the two sub-networks sort the odd and the even lines. Let the odd lines hold $a$ zeros and the even lines hold $b$ zeros. The zeros of the input are consecutive, so odd and even positions share them evenly, and $|a-b|\le1$.

After the sub-networks, line $2i-1$ holds the $i$th smallest odd entry and line $2i$ holds the $i$th smallest even entry. So line $2i-1$ holds a zero if and only if $i\le a$, and line $2i$ holds a zero if and only if $i\le b$. If $a=b$ the zeros are on lines $1,\dots,2a$. If $a=b+1$ they are on lines $1,\dots,2b+1$. In these two cases the vector is in order. If $b=a+1$, the zeros are on the lines $1,\dots,2a$ and the line $2a+2$, and line $2a+1$ holds a one. It exists because $a+1=b\le\lfloor p/2\rfloor\le\lceil p/2\rceil$. Exactly the pair $(2a+1,2a+2)$ is out of order, and the comparator $[2a+1:2a+2]$ with $i=a+1$ repairs it. The other comparators of the last level meet pairs that are in order. So the output is in order.

The size recurrence counts the sub-networks and the $\lfloor p/2\rfloor$ comparators of the last level. The two sub-networks work in parallel and the last level has delay one, so the delay $d(p)$ obeys $d(p)=d(\lceil p/2\rceil)+1$ and $d(p)=\lceil\lg p\rceil$.

For $p=2^t$, $C'(2^t)=2C'(2^{t-1})+2^{t-1}$ gives $t2^{t-1}$ by induction. For the bits, number the lines from $0$. The last level joins lines $2s$ and $2s+1$, which differ in bit 0. The odd lines $1,3,5,\dots$ have the numbers $2s$ from $0$, and the even lines $2,4,\dots$ have the numbers $2s+1$. So the sub-network on the odd lines treats the line $2s$ as its line $s$, and the one on the even lines treats $2s+1$ as its line $s$. So a comparator of a sub-network that joins lines $s$ and $s'$ differing in bit $e$ joins two lines that differ in bit $e+1$. Induction on $t$ finishes the proof. $\square$

*Explanation.* To merge $x_1\le\dots\le x_m$ with $y_1\le\dots\le y_n$, feed $x_m,\dots,x_1,y_1,\dots,y_n$ to $\mathrm{Bit}(m+n)$: the vector falls and then rises. The merge has delay $\lceil\lg(m+n)\rceil$. The odd-even merge of the earlier theorem has delay $1+\lceil\lg\max(m,n)\rceil$, which is never below $\lceil\lg(m+n)\rceil$ and is larger for $m=1$, $n=9$ (5 against 4). In Table 6 the odd-even merge has no more comparators than the bitonic sorter for $p\le16$. Only the way the inputs enter changes, and the comparators stay standard.

*Example 1.* For $p=5$ the network has $C'(5)=C'(3)+C'(2)+2=2+1+2=5$ comparators: $[1:5],[1:3],[2:4],[1:2],[3:4]$. The delay is $3$.

*Example 2.* For $p=4$ the network is $[1:3],[2:4],[1:2],[3:4]$. Lines $1,3$ differ in the second bit and $1,2$ in the first. The size is $4=2\cdot2$ and the delay is $2$.

### Algorithms and programs

**Algorithm C5.5.3.4.8 (build the odd-even merge network).** Input: two lists $X$ and $Y$ of line names, with $m$ and $n$ names. Output: the list of comparators and the list of the lines that hold the merged output in order.

Node: 5.3.4-(1) · Lean: not yet stated

*The idea.* The recursion of the theorem gives the construction. Line names are carried along so that the sub-merges act on the odd and even names without any renumbering.

*The steps.*

```text
procedure MergeNet(X, Y):
    if X is empty: return (empty list, Y)
    if Y is empty: return (empty list, X)
    if |X| = 1 and |Y| = 1:
        return ([(X1, Y1)], [X1, Y1])
    (L1, V) <- MergeNet(X1, X3, X5, ...; Y1, Y3, Y5, ...)
    (L2, W) <- MergeNet(X2, X4, ...; Y2, Y4, ...)
    L <- L1 followed by L2
    out <- [V1]
    k <- 0
    while k + 1 <= |W| and k + 2 <= |V|:
        k <- k + 1
        (a, b) <- the two names W[k], V[k+1] with a < b
        append (a, b) to L; append a, b to out
    append V[k+2], V[k+3], ... and then W[k+1], W[k+2], ... to out
    return (L, out)
```

*Invariant.* If the entries of $X$ and of $Y$ are sorted, then after the comparators of $L$ the lines named in `out`, taken in order, hold the merged list. The comparator list `L` has $\mathrm{C}(m,n)$ comparators, and the smaller value is on the line with the smaller number, as in the standard form.

*Cost.* The size is the recurrence $C(m,n)$ of the theorem, and the delay is at most $1+\lceil\lg\max(m,n)\rceil$. The construction itself takes time proportional to the size.

*A worked run.* Let $m=3$ and $n=2$ with $X=(1,2,3)$ and $Y=(4,5)$. The odd merge takes $X'=(1,3)$ and $Y'=(4)$. It calls MergeNet on $(1)$ and $(4)$ and gets the comparator $[1:4]$ and $V'=(1,4)$. It calls MergeNet on $(3)$ and the empty list and gets $W'=(3)$. The loop takes $k=1$ and pairs $W'_1=3$ with $V'_2=4$, which adds $[3:4]$ and gives the output $(1,3,4)$. So $V=(1,3,4)$ and the odd merge has the comparators $[1:4],[3:4]$. The even merge takes $(2)$ and $(5)$ and gives $[2:5]$ and $W=(2,5)$. In the main loop $k=1$ pairs $W_1=2$ with $V_2=3$, which adds $[2:3]$ and the output $(1,2,3)$. Then $k=2$ pairs $W_2=5$ with $V_3=4$, which adds $[4:5]$ and the output $(1,2,3,4,5)$. The loop stops because $|W|=2$. The network is $[1:4],[3:4],[2:5],[2:3],[4:5]$, of size $5=C(3,2)$ and delay $3$.

Now the input $x=(3,8,9)$, $y=(2,6)$, that is the line vector $(3,8,9,2,6)$. After $[1:4]$: $(2,8,9,3,6)$. After $[3:4]$: $(2,8,3,9,6)$. After $[2:5]$: $(2,6,3,9,8)$. After $[2:3]$: $(2,3,6,9,8)$. After $[4:5]$: $(2,3,6,8,9)$. The output is in order.

**Algorithm C5.5.3.4.9 (build Batcher's sorting network).** Input: a list $W$ of $n$ line names. Output: a list of comparators that sorts the lines of $W$ and the list of lines that hold the output in order.

Node: 5.3.4-(10) · Lean: not yet stated

*The idea.* Sort the first half and the second half by the same method, each on its own lines, then merge them with the network of the previous algorithm.

*The steps.*

```text
procedure SortNet(W):
    n <- |W|
    if n <= 1: return (empty list, W)
    h <- ceil(n / 2)
    (L1, A) <- SortNet(W1, ..., Wh)
    (L2, B) <- SortNet(W(h+1), ..., Wn)
    (L3, out) <- MergeNet(A, B)
    return (L1 followed by L2 followed by L3, out)
```

*Invariant.* After the comparators of $L_1$ and $L_2$, the lines of $A$ hold the first half in order and the lines of $B$ hold the second half in order. After $L_3$ the lines of `out` hold all $n$ values in order.

*Cost.* The size is $c(n)$ and the delay is at most $\binom{1+\lceil\lg n\rceil}{2}$.

*A worked run.* For $n=6$ the call splits the lines into $\{1,2,3\}$ and $\{4,5,6\}$. Each three-line sort is $[1:2],[1:3],[2:3]$ on its own lines, which is the merge of $(1)$ with $(1)$ and then of $(2)$ with $(1)$. The merge of the two sorted halves has $C(3,3)=6$ comparators $[1:4],[3:6],[3:4],[2:5],[2:3],[4:5]$. The network has size $12=c(6)$. Table 8 shows the vector after each comparator for the input $(5,2,9,1,7,3)$. The output is in order.

**Algorithm C5.5.3.4.10 (test a network on all zero-one inputs).** Input: a comparator list $L$ on $n$ lines. Output: the number of zero-one inputs that the network does not sort.

Node: 5.3.4-zero-one · Lean: not yet stated

*The idea.* By the zero-one principle the $2^n$ vectors are enough. Store line $k$ as a bit string with one bit for each vector, so one logical operation treats all vectors at once.

*The steps.*

```text
procedure ZeroOneTest(L, n):
    N <- 2^n
    for k <- 1 to n:
        row[k] <- the N-bit string whose bit v is bit k of the number v
    for each comparator [i:j] in L, in order:
        lo <- row[i] AND row[j];  hi <- row[i] OR row[j]
        row[i] <- lo;  row[j] <- hi
    bad <- 0 (an N-bit string)
    for k <- 1 to n - 1:
        bad <- bad OR (row[k] AND NOT row[k+1])
    return the number of ones in bad
```

*Invariant.* After the comparators $[i_1:j_1],\dots,[i_s:j_s]$, bit $v$ of `row[k]` is entry $k$ of the output of the first $s$ comparators on the vector $v$. For a zero-one vector $\min$ is AND and $\max$ is OR. The final test marks a vector with a one on line $k$ and a zero on line $k+1$.

*Cost.* There are $2n$ steps to set up, then two logical operations per comparator, then $n-1$ for the test, each on a string of $2^n$ bits. The count is $O((s+n)2^n/w)$ word operations for $s$ comparators on words of $w$ bits.

*A worked run.* Take $n=3$ and $L=[1:2],[2:3],[1:2]$. Table 1 lists the eight vectors and their outputs. All eight outputs are sorted, so the function returns $0$ and, by the zero-one principle, the network sorts every input of three numbers.

**Algorithm C5.5.3.4.11 (build the bitonic sorting network).** Input: a list $W$ of $p$ line names. Output: a list of comparators that sorts a bitonic sequence on the lines of $W$, and the list of the lines that hold the output in order.

Node: 5.3.4-(15) · Lean: not yet stated

*The idea.* Sort the odd-numbered and the even-numbered lines by the same method, and then compare each odd line with the even line that follows it.

*The steps.*

```text
procedure BitonicNet(W):
    p <- |W|
    if p <= 1: return (empty list, W)
    (L1, A) <- BitonicNet(W1, W3, W5, ...)
    (L2, B) <- BitonicNet(W2, W4, W6, ...)
    L <- L1 followed by L2;  out <- empty list
    for i <- 1 to floor(p / 2):
        (a, b) <- the two names A[i], B[i] with a < b
        append (a, b) to L;  append a, b to out
    if p is odd: append A[last] to out
    return (L, out)
```

*Invariant.* If the input is bitonic, the lines of $A$ and $B$ hold their sub-sequences in order after $L_1$ and $L_2$. After the loop the lines of `out` hold the whole input in order.

*Cost.* The size is $C'(p)$ and the delay is $\lceil\lg p\rceil$.

*A worked run.* For $p=6$ the odd lines are $(1,3,5)$ and the even lines are $(2,4,6)$. The call on the odd lines gives $[1:5],[1:3]$ and the call on the even lines gives $[2:6],[2:4]$. The loop adds $[1:2],[3:4],[5:6]$. The network has size $7=C'(6)$ and delay $3$. Table 9 shows the vector after each comparator for the bitonic input $(8,5,3,4,6,9)$. The output is in order.

### Tables

#### Table 1: the zero-one run of a three-line network

The network is $[1:2],[2:3],[1:2]$. The run is made by the algorithm ZeroOneTest, here by hand and by the program.

| Input | After [1:2] | After [2:3] | After [1:2] | In order |
|---|---|---|---|---|
| (0,0,0) | (0,0,0) | (0,0,0) | (0,0,0) | yes |
| (0,0,1) | (0,0,1) | (0,0,1) | (0,0,1) | yes |
| (0,1,0) | (0,1,0) | (0,0,1) | (0,0,1) | yes |
| (0,1,1) | (0,1,1) | (0,1,1) | (0,1,1) | yes |
| (1,0,0) | (0,1,0) | (0,0,1) | (0,0,1) | yes |
| (1,0,1) | (0,1,1) | (0,1,1) | (0,1,1) | yes |
| (1,1,0) | (1,1,0) | (1,0,1) | (0,1,1) | yes |
| (1,1,1) | (1,1,1) | (1,1,1) | (1,1,1) | yes |

All $8$ outputs are in order, so $0$ vectors fail.

#### Table 2: the size C(m,n) of the odd-even merge

The entry in row $m$ and column $n$ is $C(m,n)$ from the recurrence. The program builds each network and counts its comparators, and the count equals the recurrence for all $0\le m,n\le12$.

| m \ n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| 2 | 2 | 3 | 5 | 6 | 8 | 9 | 11 | 12 | 14 | 15 | 17 | 18 |
| 3 | 3 | 5 | 6 | 8 | 10 | 12 | 13 | 15 | 17 | 19 | 20 | 22 |
| 4 | 4 | 6 | 8 | 9 | 12 | 14 | 16 | 17 | 20 | 22 | 24 | 25 |
| 5 | 5 | 8 | 10 | 12 | 13 | 16 | 18 | 20 | 22 | 25 | 27 | 29 |
| 6 | 6 | 9 | 12 | 14 | 16 | 17 | 20 | 22 | 25 | 27 | 30 | 32 |
| 7 | 7 | 11 | 13 | 16 | 18 | 20 | 21 | 24 | 27 | 30 | 32 | 35 |
| 8 | 8 | 12 | 15 | 17 | 20 | 22 | 24 | 25 | 29 | 32 | 35 | 37 |

#### Table 3: exact c(2^t) and the main term

The formula $c(2^t)=(t^2-t+4)2^{t-2}-1$ is exact. The last column shows the ratio to the main term $\frac14n\lg^2n$ with $n=2^t$. The ratio tends to $1$ slowly, since $c(n)=\frac14n\lg^2n-\frac14n\lg n+n-1$.

| t | n=2^t | C(n,n)=t2^t+1 | c(n) | (1/4) n lg^2 n | ratio |
|---|---|---|---|---|---|
| 1 | 2 | 3 | 1 | 0.5 | 2.000 |
| 2 | 4 | 9 | 5 | 4 | 1.250 |
| 3 | 8 | 25 | 19 | 18 | 1.056 |
| 4 | 16 | 65 | 63 | 64 | 0.984 |
| 5 | 32 | 161 | 191 | 200 | 0.955 |
| 6 | 64 | 385 | 543 | 576 | 0.943 |
| 7 | 128 | 897 | 1471 | 1568 | 0.938 |
| 8 | 256 | 2049 | 3839 | 4096 | 0.937 |
| 9 | 512 | 4609 | 9727 | 10368 | 0.938 |
| 10 | 1024 | 10241 | 24063 | 25600 | 0.940 |
| 11 | 2048 | 22529 | 58367 | 61952 | 0.942 |
| 12 | 4096 | 49153 | 139263 | 147456 | 0.944 |

#### Table 4: the delay of the odd-even merge

For every $1\le m,n\le24$ with $mn\ge2$ the program builds $M(m,n)$ and counts its levels. The count is $1+\lceil\lg\max(m,n)\rceil$ in all 575 cases. A sample of the values follows.

| m | n | size C(m,n) | delay found | 1+ceil(lg max) | ceil(lg(m+n)) |
|---|---|---|---|---|---|
| 1 | 2 | 2 | 2 | 2 | 2 |
| 2 | 2 | 3 | 2 | 2 | 2 |
| 3 | 3 | 6 | 3 | 3 | 3 |
| 3 | 5 | 10 | 4 | 4 | 3 |
| 4 | 4 | 9 | 3 | 3 | 3 |
| 5 | 8 | 20 | 4 | 4 | 4 |
| 6 | 9 | 25 | 5 | 5 | 4 |
| 8 | 8 | 25 | 4 | 4 | 4 |
| 9 | 9 | 30 | 5 | 5 | 5 |
| 10 | 17 | 55 | 6 | 6 | 5 |
| 16 | 16 | 65 | 5 | 5 | 5 |
| 17 | 24 | 97 | 6 | 6 | 6 |

#### Table 5: Batcher's sorting network for n up to 16

The size is $c(n)$ from the recurrence, and the program builds each network and finds the same size. Each network is run on all $2^n$ zero-one inputs. The column "fail" counts the inputs that are not sorted. The delay is the measured number of levels, and the last column is the bound $\binom{1+\lceil\lg n\rceil}{2}$.

| n | size c(n) | delay found | bound L(L+1)/2 | inputs tested | fail |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 2 | 0 |
| 2 | 1 | 1 | 1 | 4 | 0 |
| 3 | 3 | 3 | 3 | 8 | 0 |
| 4 | 5 | 3 | 3 | 16 | 0 |
| 5 | 9 | 5 | 6 | 32 | 0 |
| 6 | 12 | 6 | 6 | 64 | 0 |
| 7 | 16 | 6 | 6 | 128 | 0 |
| 8 | 19 | 6 | 6 | 256 | 0 |
| 9 | 26 | 8 | 10 | 512 | 0 |
| 10 | 31 | 9 | 10 | 1024 | 0 |
| 11 | 37 | 10 | 10 | 2048 | 0 |
| 12 | 41 | 10 | 10 | 4096 | 0 |
| 13 | 48 | 10 | 10 | 8192 | 0 |
| 14 | 53 | 10 | 10 | 16384 | 0 |
| 15 | 59 | 10 | 10 | 32768 | 0 |
| 16 | 63 | 10 | 10 | 65536 | 0 |

The measured delay equals the bound except for $n=5,9,10$, where the levels of the two merging stages overlap and the delay is smaller.

#### Table 6: the bitonic sorter

The columns are $p$, the size $C'(p)$, the delay $\lceil\lg p\rceil$ (also measured), and the size $C(\lceil p/2\rceil,\lfloor p/2\rfloor)$ of the odd-even merge of two lists of sizes $\lceil p/2\rceil$ and $\lfloor p/2\rfloor$. The program ran every network on all vectors $1^k0^l1^r$ with $k+l+r=p$, with no failure, for $p\le20$.

| p | C'(p) | delay found | ceil(lg p) | C(ceil(p/2), floor(p/2)) |
|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 |
| 2 | 1 | 1 | 1 | 1 |
| 3 | 2 | 2 | 2 | 2 |
| 4 | 4 | 2 | 2 | 3 |
| 5 | 5 | 3 | 3 | 5 |
| 6 | 7 | 3 | 3 | 6 |
| 7 | 9 | 3 | 3 | 8 |
| 8 | 12 | 3 | 3 | 9 |
| 9 | 13 | 4 | 4 | 12 |
| 10 | 15 | 4 | 4 | 13 |
| 11 | 17 | 4 | 4 | 16 |
| 12 | 20 | 4 | 4 | 17 |
| 13 | 22 | 4 | 4 | 20 |
| 14 | 25 | 4 | 4 | 21 |
| 15 | 28 | 4 | 4 | 24 |
| 16 | 32 | 4 | 4 | 25 |
| 17 | 33 | 5 | 5 | 29 |
| 18 | 35 | 5 | 5 | 30 |
| 19 | 37 | 5 | 5 | 34 |
| 20 | 40 | 5 | 5 | 35 |

#### Table 7: C(m,m) and binary insertion

TAOCP gives in eq. (8) the formula $C(m,m)=B(m)+m$, where $B(m)=\sum_{k=1}^m\lceil\lg k\rceil$ is the cost of binary insertion. The program checks it for all $m\le16$ against the recurrence.

| m | B(m) | C(m,m) | B(m)+m |
|---|---|---|---|
| 1 | 0 | 1 | 1 |
| 2 | 1 | 3 | 3 |
| 3 | 3 | 6 | 6 |
| 4 | 5 | 9 | 9 |
| 5 | 8 | 13 | 13 |
| 6 | 11 | 17 | 17 |
| 7 | 14 | 21 | 21 |
| 8 | 17 | 25 | 25 |
| 9 | 21 | 30 | 30 |
| 10 | 25 | 35 | 35 |
| 11 | 29 | 40 | 40 |
| 12 | 33 | 45 | 45 |
| 13 | 37 | 50 | 50 |
| 14 | 41 | 55 | 55 |
| 15 | 45 | 60 | 60 |
| 16 | 49 | 65 | 65 |

#### Table 8: the run of the six-line sorting network

| Step | Comparator | Vector |
|---|---|---|
| start |  | (5,2,9,1,7,3) |
| 1 | [1:2] | (2,5,9,1,7,3) |
| 2 | [1:3] | (2,5,9,1,7,3) |
| 3 | [2:3] | (2,5,9,1,7,3) |
| 4 | [4:5] | (2,5,9,1,7,3) |
| 5 | [4:6] | (2,5,9,1,7,3) |
| 6 | [5:6] | (2,5,9,1,3,7) |
| 7 | [1:4] | (1,5,9,2,3,7) |
| 8 | [3:6] | (1,5,7,2,3,9) |
| 9 | [3:4] | (1,5,2,7,3,9) |
| 10 | [2:5] | (1,3,2,7,5,9) |
| 11 | [2:3] | (1,2,3,7,5,9) |
| 12 | [4:5] | (1,2,3,5,7,9) |

#### Table 9: the run of the bitonic sorter of order 6

| Step | Comparator | Vector |
|---|---|---|
| start |  | (8,5,3,4,6,9) |
| 1 | [1:5] | (6,5,3,4,8,9) |
| 2 | [1:3] | (3,5,6,4,8,9) |
| 3 | [2:6] | (3,5,6,4,8,9) |
| 4 | [2:4] | (3,4,6,5,8,9) |
| 5 | [1:2] | (3,4,6,5,8,9) |
| 6 | [3:4] | (3,4,5,6,8,9) |
| 7 | [5:6] | (3,4,5,6,8,9) |

### The exercises

The table lists exercises 1 to 16 of Section 5.3.4. The ratings and markers come from the map, and the topic is given in one phrase. X3 has no solution of these exercises yet.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.3.4-1 | 20 |  | Odd-even merge diagram for m=3, n=5 | not yet stated | not yet in X3 |
| 5.3.4-2 | 22 |  | Pratt's sorting network of about log2 n times log3 n levels, for n=12 | not yet stated | not yet in X3 |
| 5.3.4-3 | 20 | M | Relation between C(m,m-1) and C(m,m) | not yet stated | not yet in X3 |
| 5.3.4-4 | 23 | ▶ M | The least delay T-hat(6)=5 | not yet stated | not yet in X3 |
| 5.3.4-5 | 16 | M | The delay time of the Batcher sorting network | not yet stated | not yet in X3 |
| 5.3.4-6 | 28 |  | T(5)=T(6)=5 by simultaneous disjoint comparisons | not yet stated | not yet in X3 |
| 5.3.4-7 | 25 |  | A weaker set of final comparators in the 10-line network | not yet stated | not yet in X3 |
| 5.3.4-8 | 20 | M | Lower bound M-hat(m1+m2,n1+n2) >= M-hat(m1,n1)+M-hat(m2,n2)+min(m1,n2) | not yet stated | not yet in X3 |
| 5.3.4-9 | 25 | M | M-hat(3,3)=6, M-hat(4,4)=9, M-hat(5,5)=13 | not yet stated | not yet in X3 |
| 5.3.4-10 | 22 | M | Validity of the bitonic sorter | not yet stated | not yet in X3 |
| 5.3.4-11 | 23 | M | The bitonic sorter also sorts rising-then-falling sequences, and a 16-line network | not yet stated | not yet in X3 |
| 5.3.4-12 | 20 | M | Whether the join and meet of bitonic sequences are bitonic | not yet stated | not yet in X3 |
| 5.3.4-13 | 24 | ▶ | Stone's perfect shuffle sorting network | not yet stated | not yet in X3 |
| 5.3.4-14 | 27 | ▶ M | Alekseev's conjugates of a network | not yet stated | not yet in X3 |
| 5.3.4-15 | 20 |  | A nonstandard 4-sorter with five comparators | not yet stated | not yet in X3 |
| 5.3.4-16 | 22 | M | Transforming a network into a standard network | not yet stated | not yet in X3 |

### Lean

A search of the `TAOCP` folder of the Lean project (server3) for comparator networks and sorting networks finds no file for Section 5.3.4. Mathlib defines `Nat.clog`, the ceiling of the logarithm, in `Mathlib/Data/Nat/Log.lean`, so $\lceil\lg n\rceil$ is `Nat.clog 2 n`. The zero-one principle, the networks and their counts are not in Lean yet.

### Notes and history

K. E. Batcher published the odd-even merge and the bitonic sorter in 1968 and patented the bitonic sorter in 1969. The zero-one principle was used for networks from the 1950s, and its proof by threshold maps is the standard one. The sizes of Table 5 agree with the table of $c(n)$ in TAOCP, eq. (11). The explicit program runs, the zero-one runs of every network and the check of the bit structure of the bitonic network for orders up to 32 are added by the handbook.
