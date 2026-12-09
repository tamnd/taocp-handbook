---
title: Run lengths of replacement selection and natural selection
follows: "5.4.1"
nodes: [Theorem 5.4.1K, 5.4.1-cor-first, 5.4.1-thm-snowplow, 5.4.1-def-natural, 5.4.1-thm-natural, 5.4.1-alg-natural]
sources: [Knu98]
reads_with: []
requires: [P3, P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Run lengths of replacement selection and natural selection

### Overview

The merge phase needs few runs, so the length of the runs of Part 2 matters. For random input the answer is simple to state: the mean run length is $2P$ for $P$ slots, apart from the first run and the last two. The reason comes in three pieces of different strength.

The first is exact. Theorem K says that $P$-way replacement selection behaves like $P$ independent copies of one-slot selection, so the run lengths for one slot decide everything; for instance the first run has the mean $(e-1)P$. The second is a bound that holds for every input: the number of runs $R$ satisfies $D/P\le R\le D/P+2$, where $D$ counts the keys that must wait for the next run, and on random input the mean of $D$ is close to $N/2$, so $N/(2P)-1\le E[R]\le N/(2P)+2$. The third is a model rather than a proof: natural selection adds a reservoir behind the tree, and a continuous model gives it the mean run length $eP$.

### The ideas

Call a key deferred if it is smaller than the last key written, so that it cannot join the current run. Each deferred key joins the next run, and the next run starts only when the memory is full of them, so the number of runs grows by about 1 for every $P$ deferred keys. How many keys are deferred? Over the whole file the keys written have the mean $\frac12$, because they are the input keys in another order, and a fresh random key falls below a key of mean $\frac12$ half of the time. Hence $D$ is near $N/2$ and $R$ is near $N/(2P)$.

The exact theory rests on a different observation. The tree sends each new key to the slot of the key that left, so each slot sees its own stream of keys, chosen without looking at the keys themselves; the streams are therefore independent, and the runs of $P$-way selection are the merge of the runs of $P$ copies of one-slot selection.

For natural selection a picture helps. Think of keys as snow that falls on a road at random places, and of the current run as a plow that clears the road from left to right. Snow ahead of the plow can still join the run; snow that falls behind it cannot, and in natural selection it goes to a reservoir, and the run ends when the reservoir is full.

### Definitions, results and proofs

The first question is how $P$ slots interact, and the answer is that they do not.

**Theorem C5.5.4.1.9 (independence of the slots, TAOCP Section 5.4.1, Theorem K).** Let the input be a sequence of independent random numbers, uniform on $(0,1)$. Let $a_P(l_1,\ldots,l_k)$ be the probability that $P$-way replacement selection writes a first run of length $l_1$, a second of length $l_2$, and so on up to the $k$th. Let $g_P(z_1,\ldots,z_k)=\sum a_P(l_1,\ldots,l_k)z_1^{l_1}\cdots z_k^{l_k}$. Then $g_P(z_1,\ldots,z_k)=g_1(z_1,\ldots,z_k)^P$. The same probabilities $a_P(l_1,\ldots,l_k)$ result for any finite input of at least $l_1+\cdots+l_k+P$ keys.

Node: Theorem 5.4.1K · Lean: not yet stated

The theorem says that the vector of the first $k$ run lengths of $P$-way selection is the sum of $P$ independent copies of the vector for $P=1$. So the means and the variances of the run lengths are $P$ times those of $P=1$.

For $P=1$ the first run has length $n$ with probability $n/(n+1)!$, which is $1/2,1/3,1/8,1/30,1/144$ for $n=1,\ldots,5$ (see Corollary C5.5.4.1.10). For $P=2$ the first run has length 2 only if both copies have length 1, so the probability is $\frac12\cdot\frac12=\frac14$. It has length 3 if the copies have lengths $(1,2)$ or $(2,1)$, so the probability is $2\cdot\frac12\cdot\frac13=\frac13$. For the length 4 the copies have lengths $(1,3)$, $(3,1)$ or $(2,2)$, so the probability is $2\cdot\frac12\cdot\frac18+\frac13\cdot\frac13=\frac18+\frac19=\frac{17}{72}$.

*Proof.* The idea is to split the input into $P$ streams by slot, to see that the streams are independent, and to read the output as a merge of the runs of the streams. The argument below is an outline of the standard one.

A key $K_n$ is read into the slot that held the key written at the previous step, and that slot is fixed by $K_1,\ldots,K_{n-1}$ only. So the keys read into one slot form a subsequence whose membership rule never looks at the key itself. Each subsequence is then a sequence of independent uniform numbers, and the $P$ subsequences are independent of each other. The new key in a slot is compared with the key that left the same slot, so the tag of a key depends only on its own subsequence: it is the run number that one-slot selection would give in that subsequence. Hence the output is the $P$-way merge of the $P$ outputs of one-slot selection, and run $j$ of the output has the length $l_{1j}+\cdots+l_{Pj}$, where $l_{ij}$ is the length of run $j$ of subsequence $i$. Summing over all splittings of $l_j$ gives the product of generating functions. Finite input of $l_1+\cdots+l_k+P$ keys is enough because the first $k$ runs need at most that many keys.

The theorem can be tested exactly. Take all $8!=40320$ permutations of 8 keys and $P=2$, count the first run lengths, and compare them with the convolution of the $P=1$ probabilities $n/(n+1)!$.

| first run length $l$ | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| enumerated probability | $1/4$ | $1/3$ | $17/72$ | $7/60$ | $43/960$ |
| convolution of $n/(n+1)!$ | $1/4$ | $1/3$ | $17/72$ | $7/60$ | $43/960$ |

*Table 1: the first run length for $P=2$, by enumeration of all permutations of 8 keys and by Theorem K.* Both rows agree, as the theorem requires for $l\le N-P=6$.

The simplest consequence concerns the first run, where one-slot selection can be solved by hand.

**Corollary C5.5.4.1.10 (the first run, TAOCP Section 5.4.1).** With the input of Theorem K, the first run of $P$-way replacement selection has the mean length $(e-1)P\approx1.718P$ and the variance $(3e-e^2)P\approx0.766P$.

Node: 5.4.1-cor-first · Lean: not yet stated

The first run is shorter than $2P$ because the memory starts with $P$ random keys and has no stock of small keys to defer yet. Later runs profit from the keys deferred by earlier runs.

For $P=1$ the first run is the longest ascending prefix, and its mean is $e-1\approx1.718$; in 20000 random files of $60P+60=120$ keys the mean first run is 1.7119. For $P=100$ the mean first run is $100(e-1)\approx171.8$ keys, well short of the $2P=200$ of later runs. For $P=5$ the mean is $5(e-1)=8.591$, and in 20000 random files of $60P+60=360$ keys it is $5\cdot1.7232=8.616$.

*Proof.* The distribution is found for $P=1$, and then $P$ copies are added by Theorem K.

Let $P=1$. The first run has length at least $n$ exactly when $K_1\le K_2\le\cdots\le K_n$. For independent uniform keys the $n!$ orders of the first $n$ keys are equally likely and ties have probability 0, so $\Pr[L\ge n]=1/n!$. Then $E[L]=\sum_{n\ge1}\Pr[L\ge n]=\sum_{n\ge1}1/n!=e-1$. For the second moment, $E[L^2]=\sum_{n\ge1}(2n-1)\Pr[L\ge n]=2\sum_{n\ge1}1/(n-1)!-\sum_{n\ge1}1/n!=2e-(e-1)=e+1$. So $\mathrm{Var}(L)=e+1-(e-1)^2=3e-e^2$. By Theorem K the first run length for $P$ slots is a sum of $P$ independent copies of $L$, so the mean and the variance are $P$ times these values.

Numerically, $3e-e^2=8.15485-7.38906=0.76579$, and in 200000 random files of 20 keys with $P=1$ the first run has the mean 1.7185 and the variance 0.7648. The second run for $P=1$ is already longer, with the mean $e^2-2e\approx1.9525$, which follows from the run theory of Section 5.1.3; in 300000 random files of 30 keys its mean is 1.9527.

The first run is special. For the number of runs in a whole file, a direct count of the keys that wait gives bounds that hold for every input, not only on average.

**Theorem C5.5.4.1.11 (the number of runs, added by the handbook).** Let replacement selection of capacity $P$ run on $N\ge P$ keys. Call a key deferred if it is read at a step when it is smaller than the key just written, and let $D$ be the number of deferred keys. (a) For every input, $D/P\le R\le D/P+2$. (b) If the keys are independent and uniform on $(0,1)$, then $N/2-P\le E[D]\le N/2$ and $N/(2P)-1\le E[R]\le N/(2P)+2$. (c) For $P=1$ the exact value is $E[R]=(N+1)/2$.

Node: 5.4.1-thm-snowplow · Lean: not yet stated

Part (a) holds for every input, also with equal keys. It turns the count of runs into the count of waiting keys. Part (b) says that the mean run length $N/E[R]$ tends to $2P$ as $N\to\infty$, since $N/(N/(2P)+2)\to2P$ and $N/(N/(2P)-1)\to2P$. The theorem does not need Theorem K.

The hand run of Part 2 has $P=3$, $N=14$, five deferred keys $9,36,20,5,30$ and $R=3$. Part (a) gives $5/3\le3\le5/3+2=3.67$, which holds. For $P=1$ every deferred key is a step down of the input, so $R=D+1$, and part (a) gives $D\le R\le D+2$. A random permutation has $(N-1)/2$ steps down on average, so $E[R]=(N+1)/2$, which is part (c).

*Proof.* Every run before the one that holds the last read defers exactly $P$ keys, because it ends only when the whole memory carries the next tag. So $D=(u-1)P+d$, where $u$ is the run of the last read, and $R$ is $u$ or $u+1$. For the mean of $D$, the new key is independent of the key written before it.

(a) If $N=P$ there is no read after the start, so $D=0$ and $R=1$, and the bounds read $0\le1\le2$. Let $N>P$. The reads happen at the steps $1,\ldots,N-P$. Let $u$ be the tag of the pair written at step $N-P$, the step of the last read. Let $d$ be the number of pairs with the tag $u+1$ in memory just after that read.

Claim: for each run $r<u$, exactly $P$ deferred keys are read while run $r$ is written. Run $r<u$ ends before step $N-P$, because the pair written at step $N-P$ has the tag $u>r$. So the last pair of run $r$ is written at a step with a read. After that read, no pair of the tag $r$ is left in memory, not even the new one, since otherwise it would be written later in run $r$. The memory holds $P$ pairs and by the invariant of Lemma C5.5.4.1.7 their tags are $r$ or $r+1$, so they are all $r+1$. Every such pair was created by a deferred read while run $r$ was written, since a pair gets the tag $r+1$ only when the key is smaller than a written key of the tag $r$. Also each deferred read during run $r$ creates a pair with the tag $r+1$ that stays in memory until run $r+1$. So the number of deferred reads during run $r$ is exactly $P$.

During run $u$ the deferred reads create the pairs with the tag $u+1$. All of them are still in memory after step $N-P$, so there are $d$ of them, with $0\le d\le P$. Hence $D=(u-1)P+d$ and $(u-1)P\le D\le uP$, that is $D/P\le u\le D/P+1$. The last tag $R$ is $u$ or $u+1$, since after step $N-P$ all tags in memory are $u$ or $u+1$. So $D/P\le u\le R\le u+1\le D/P+2$.

(b) Let $k_t$ be the key written at step $t$. The key $x_{t+P}$ is read at step $t$ and is deferred exactly when $x_{t+P}<k_t$. The key $k_t$ is chosen among $x_1,\ldots,x_{t+P-1}$, so it does not depend on $x_{t+P}$. For a uniform $x_{t+P}$, $\Pr[x_{t+P}<k_t\mid k_t]=k_t$. Hence $E[D]=\sum_{t=1}^{N-P}E[k_t]$. The written keys are a permutation of the input keys (Lemma C5.5.4.1.7(a)), so $\sum_{t=1}^Nk_t=\sum_{i=1}^Nx_i$ has the mean $N/2$. The last $P$ written keys add a number between 0 and $P$. So $N/2-P\le E[D]\le N/2$. Take the mean of (a): $E[D]/P\le E[R]\le E[D]/P+2$. Together, $N/(2P)-1\le E[R]\le N/(2P)+2$.

(c) For $P=1$ the key $x_{t+1}$ is deferred exactly when it is smaller than the key written at step $t$. With one slot the key written at step $t$ is $x_t$, so $D$ counts the descents $x_t>x_{t+1}$, and $R=D+1$. A descent at a given position has probability $1/2$, so $E[D]=(N-1)/2$ and $E[R]=(N+1)/2$.

Table 2 lists the exact $E[R]$ for all permutations of $N=1,\ldots,9$ keys, found by running the method on every permutation and summing the number of runs. The columns are $P\in\{1,2,3,4\}$ and each entry is a fraction.

| $N$ | $P=1$ | $P=2$ | $P=3$ | $P=4$ |
|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 |
| 2 | 3/2 | 1 | 1 | 1 |
| 3 | 2 | 4/3 | 1 | 1 |
| 4 | 5/2 | 5/3 | 5/4 | 1 |
| 5 | 3 | 23/12 | 31/20 | 6/5 |
| 6 | 7/2 | 155/72 | 71/40 | 22/15 |
| 7 | 4 | 217/90 | 269/140 | 178/105 |
| 8 | 9/2 | 769/288 | 4589/2240 | 194/105 |
| 9 | 5 | 3677/1260 | 133327/60480 | 29321/15120 |

*Table 2: the exact mean number of runs $E[R]$ for random permutations.* The column $P=1$ equals $(N+1)/2$, part (c). In every cell, $N/(2P)-1\le E[R]\le N/(2P)+2$. For $N=9$ the decimals are 5, 2.918, 2.204 and 1.939, and the bounds are $[3.5,6.5]$, $[1.25,4.25]$, $[0.5,3.5]$ and $[0.125,3.125]$.

For large $N$ enumeration is out of reach, and random files show how the runs settle. The input is $N=10^6$ independent uniform keys, with the seed $2026+P$ of python3's `random.Random`. The runs of replacement selection are written with a heap, which gives the same runs as the tree. The column "middle" is the mean of all runs except the first two and the last two.

| $P$ | runs $R$ | first run $/P$ | second run $/P$ | third run $/P$ | mean middle run $/P$ | $N/(RP)$ |
|---|---|---|---|---|---|---|
| 10 | 49982 | 1.4 | 2.2 | 1.8 | 2.0008 | 2.0007 |
| 100 | 5002 | 1.75 | 1.96 | 1.88 | 1.9995 | 1.9992 |
| 1000 | 501 | 1.729 | 1.964 | 1.993 | 2.0001 | 1.996 |

*Table 3: simulated run lengths of replacement selection.* Each row is one random file, so the first three columns are single samples with a spread of order $1/\sqrt P$ (the third value for $P=10$ is far from 2 for that reason). The column of means over the middle runs is close to 2 for every $P$, which agrees with part (b). For $P=100$ part (b) gives the interval $[4999,5002]$ for $E[R]$, and the observed $R=5002$ is one sample.

A run of replacement selection fills up with deferred keys that sit in memory and do nothing for the current run. Moving them out of the tree lets the tree serve the current run longer.

**Definition C5.5.4.1.12 (natural selection with a reservoir, TAOCP Section 5.4.1).** Natural selection has a tree of capacity $P$ and a reservoir of capacity $P'$, with $1\le P'\le P$. The tree is filled with the first $P$ keys. The method repeats the following. Write the least key $k$ of the tree to the current run. Then read keys until one, $x$, satisfies $x\ge k$, and put it in the tree. Each key read with $x<k$ goes to the reservoir. If the reservoir holds $P'$ keys, stop reading and write the remaining keys of the tree in ascending order. This ends the current run. The next run starts with the keys of the reservoir in the tree, and the tree is then filled to $P$ keys from the input. If the input ends, the tree is written out in ascending order, and the keys of the reservoir, sorted, form the last run.

Node: 5.4.1-def-natural · Lean: not yet stated

The reservoir takes the deferred keys out of the tree, so the tree stays full of keys that fit the current run. A deferred key waits in the reservoir without costing a comparison in the tree. The price is one extra write and read of every key that visits the reservoir. Since $P'\le P$, no key visits the reservoir twice.

Take $P=P'=2$ and the keys $5,3,8,1,9,2,7,6,4,0$. The tree starts as $\{5,3\}$. Write 3, read 8, tree $\{5,8\}$. Write 5, read 1, which goes to the reservoir, read 9, tree $\{8,9\}$. Write 8, read 2, which goes to the reservoir. It holds $\{1,2\}$, so stop and write 9. Run 1 is $(3,5,8,9)$. The next tree is $\{1,2\}$. Write 1, read 7. Write 2, read 6, tree $\{6,7\}$. Write 6, read 4 and 0, which fill the reservoir, so write 7. Run 2 is $(1,2,6,7)$. The last run is $(0,4)$.

A second case takes $P=3$, $P'=2$ and the keys $12,7,9,3,15,4,20,2,18,5,6,25$. The tree is $\{12,7,9\}$. Write 7. Read 3, to the reservoir, read 15, tree $\{12,9,15\}$. Write 9. Read 4, which fills the reservoir $\{3,4\}$. Write 12 and 15. Run 1 is $(7,9,12,15)$. The next tree is $\{3,4\}$ plus the input key 20. Write 3, read 2 (reservoir), read 18, tree $\{4,20,18\}$. Write 4, read 5. Write 5, read 6. Write 6, read 25. Write 18, and the input ends, so write 20 and 25. Run 2 is $(3,4,5,6,18,20,25)$. The reservoir holds 2, which is the last run. Replacement selection with $P=3$ on the same keys writes $(7,9,12,15,20)$ and $(2,3,4,5,6,18,25)$.

How much longer the runs become is a question about the steady state, and the snowplow of the ideas above answers it once the reservoir is added to the picture.

**Theorem C5.5.4.1.13 (the run length of natural selection in the snowplow model, TAOCP Section 5.4.1).** Consider natural selection with $P'=P$ on a long random input in the following continuous model. Keys are snow of density $K$ per unit length and unit time on a road $[0,L]$. A plow starts at $x=0$ at time 0 and clears the road from left to right. Snow behind the plow goes to the reservoir. Snow ahead of the plow is in the tree. The run ends at the time $T$ when the reservoir holds $P'=P$ units. Then the plow clears the rest of the road in no time, the reservoir snow becomes the tree, and the plow returns to 0. Assume that all runs are equal in length and time (steady state). Then the plow position is $x(t)=L(1-e^{-t/T})$ and the run length is $KTL=eP$.

Node: 5.4.1-thm-natural · Lean: not yet stated

This is a model and not a proof for the discrete method. It treats keys as a continuum and assumes a periodic steady state. The simulation below supports the result. In the model the tree holds the same $P$ units at all times, which the proof checks.

For $P=100$ the model gives the run length $271.8$, and the replacement selection of Part 2 gives 200. So natural selection writes runs about $e/2=1.359$ times as long, at the price of the reservoir traffic. If a pass over the file needs $S$ runs with replacement selection, natural selection needs about $2S/e=0.736S$ runs, so for $S=1000$ the numbers are 1000 and 736.

*Proof.* The idea is a balance: the tree gains the snow that falls ahead of the plow and loses the snow the plow clears, and in the steady state the two rates are equal. That gives a differential equation for $x(t)$, and the reservoir then fixes the scale.

The height of the snow at the plow comes first. Let $t_y$ be the time at which the plow passes position $y$. A run lasts $T$ and the next run starts at once, so the plow passes $y$ again $T$ units of time later. The snow at $y$ has fallen during these $T$ units, so its height at the plow is $h=KT$ at every position. The plow clears $h\,dx=KT\,dx$ units while it moves by $dx$.

Now the balance. During $dt$ the new keys that fall ahead of the plow, on $[x,L]$, enter the tree. They number $K(L-x)\,dt$. The tree holds a constant number of keys, so this equals the output $KT\,dx$. Hence $dx/dt=(L-x)/T$, and with $x(0)=0$ the solution is $x(t)=L(1-e^{-t/T})$.

The run length follows. At time $T$ the plow stops at $x(T)=L(1-1/e)$. The part $[x(T),L]$ was last cleared at the end of the previous run, $T$ units earlier, so its height is $KT$ and it holds $KT(L-x(T))=KTL/e$ units. This snow is written at once, and the whole run has $KT\,x(T)+KTL/e=KTL$ keys. The reservoir holds the snow that fell behind the plow, which is $\int_0^TKx(t)\,dt=KL\bigl(T-T(1-e^{-1})\bigr)=KLT/e$ units. The run ends when the reservoir is full, so $KLT/e=P'=P$. Hence the run length is $KTL=eP$.

It remains to check that the model is consistent, that is, the tree holds the same $P$ units at every time $t$. At the time $t=\tau T$ the snow ahead of the plow on $[x(t),L]$ has two parts. For positions that the plow passes at the time $s\in(t,T)$ in this run, the previous passage was at $s-T$, so the height is $K(T+t-s)$. For positions beyond $x(T)$ the last clearing was at the start of the run, so the height is $Kt$. The sum is $KLT\bigl[\int_\tau^1(1+\tau-u)e^{-u}\,du+\tau/e\bigr]$ with $u=s/T$. The integral is $(1-\tau)/e$, so the sum is $KLT/e=P$ for every $\tau$.

Table 4 gives the simulated mean run length of natural selection with $P'=P$. The input is independent uniform keys, $N=10^6$ for $P=10$ and $P=1000$, and $N=2\cdot10^6$ for $P=100$, with the seed $31+P$. The mean is over all runs except the first two and the last two.

| $P$ | runs | first run $/P$ | mean middle run $/P$ | $e$ |
|---|---|---|---|---|
| 10 | 38284 | 2.3 | 2.612 | 2.718 |
| 100 | 7393 | 1.96 | 2.706 | 2.718 |
| 1000 | 369 | 2.138 | 2.717 | 2.718 |

*Table 4: simulated run lengths of natural selection with $P'=P$.* The mean tends to $e$ as $P$ grows, as the model says. The shortfall at $P=10$ is a finite-$P$ effect that the continuous model does not describe.

### Algorithms and programs

**Algorithm C5.5.4.1.14 (natural selection, added by the handbook).** Input: a stream of keys, the tree capacity $P$ and the reservoir capacity $P'$ with $1\le P'\le P$. Output: the runs of Definition C5.5.4.1.12.

Node: 5.4.1-alg-natural · Lean: not yet stated

The algorithm keeps a tree of at most $P$ keys that all fit the current run. When a new key is too small it is parked in the reservoir and another is read. When the reservoir is full, the rest of the tree is written and the next run starts from the reservoir.

```text
procedure NaturalSelection(stream K, P, Pp):         # 1 <= Pp <= P
    tree <- the first P keys of the stream (fewer if the stream is short)
    reservoir <- empty
    while tree is not empty:
        closed <- false                              # true: stop reading in this run
        while tree is not empty:
            k <- the least key of tree;  remove it;  write k to the current run
            while not closed:
                x <- read the next key, or none
                if x is none:  closed <- true
                else if x >= k:  insert x into tree;  leave this inner loop
                else:
                    append x to reservoir
                    if |reservoir| = Pp:  closed <- true
        end the current run
        move all keys of reservoir into tree;  reservoir <- empty
        while |tree| < P and the stream is not empty:  insert the next key into tree
```

A worked run takes $P=P'=3$ and the 14 keys $30,14,22,8,35,11,40,16,27,5,33,19,9,38$. The tree starts as $\{14,22,30\}$. The columns give the key written, the keys read with their place (T for the tree, R for the reservoir), and the tree and the reservoir after the step.

| Step | Run | Written | Reads | Tree after | Reservoir after |
|---|---|---|---|---|---|
| 1 | 1 | 14 | $8\to$R, $35\to$T | 22, 30, 35 | 8 |
| 2 | 1 | 22 | $11\to$R, $40\to$T | 30, 35, 40 | 8, 11 |
| 3 | 1 | 30 | $16\to$R, full | 35, 40 | 8, 11, 16 |
| 4 | 1 | 35 | none | 40 | 8, 11, 16 |
| 5 | 1 | 40 | none | empty | 8, 11, 16 |
| 6 | 2 | 8 | $27\to$T | 11, 16, 27 | empty |
| 7 | 2 | 11 | $5\to$R, $33\to$T | 16, 27, 33 | 5 |
| 8 | 2 | 16 | $19\to$T | 19, 27, 33 | 5 |
| 9 | 2 | 19 | $9\to$R, $38\to$T | 27, 33, 38 | 5, 9 |
| 10 | 2 | 27 | input ends | 33, 38 | 5, 9 |
| 11 | 2 | 33 | none | 38 | 5, 9 |
| 12 | 2 | 38 | none | empty | 5, 9 |
| 13 | 3 | 5 | none | 9 | empty |
| 14 | 3 | 9 | none | empty | empty |

The runs are $(14,22,30,35,40)$, $(8,11,16,19,27,33,38)$ and $(5,9)$, with the lengths $5,7,2$. At the start of run 2 the tree is the reservoir $\{8,11,16\}$, and at the start of run 3 it is $\{5,9\}$. Run 1 ends at step 3 because the reservoir is full. Three keys went to the reservoir in run 1, and two in run 2.

The algorithm is correct because of an invariant. At each test of the inner loop, the keys not yet written are exactly the keys of the tree, the keys of the reservoir and the unread input. Every key of the tree is at least the last key written in the current run, and every key of the reservoir is smaller than some key written in the current run. A key enters the tree only if $x\ge k$, where $k$ is the key just written, and the tree keys that were there are at least $k$ because $k$ was the least. A key enters the reservoir only if $x<k$. So the run is ascending. The reservoir has at most $P'\le P$ keys, so the move to the tree fits and no key is parked twice. Each key is written once, and the method ends when the tree is empty after a move, which happens only when the input and the reservoir are empty.

Each key does one insertion and one removal in the tree, at most $\lceil\lg P\rceil$ comparisons each with a tree of losers, and one comparison $x\ge k$ for each read. The number of keys that visit the reservoir is $P'$ for each run except possibly the last, so about $P'R$ in all. For $P'=P$ and runs of $eP$ keys, about $N/e\approx0.37N$ keys are written to the reservoir and read back once. For the hand run, 5 of the 14 keys visit the reservoir.

### The exercises

Exercises 19 to 30 of Section 5.4.1 belong to this part, and all but the last three are about run lengths. Exercises 19 and 20 are the natural first steps: they redo the length of the first run of replacement selection and of natural selection with the snowplow picture. Exercise 21 asks for the run length of natural selection when the reservoir is smaller than the tree, which is the case the model above does not cover. Exercises 22 to 27 go on to other sizes of reservoir, other orders of reading it back, and reversed runs, and most of them are marked as needing higher mathematics. Exercise 28 asks for replacement selection with records of variable length. Exercises 29 and 30 turn to a layout problem for a large tree of losers on a small machine.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.4.1-19 | 22 | HM | proving by the snowplow picture that the first run is about $(e-1)P$ keys long | not yet stated | X3, Exercise 5.4.1-19 |
| 5.4.1-20 | 24 | HM | the length of the first run of natural selection when $P'=P$ | not yet stated | X3, Exercise 5.4.1-20 |
| 5.4.1-21 | 23 | ▶ HM | the length of the runs of natural selection when $P'<P$ | not yet stated | not yet in X3 |
| 5.4.1-22 | 40 | HM | the mean run length of natural selection when $P'>P$, from a family of polynomials with an exponential generating function | not yet stated | not yet in X3 |
| 5.4.1-23 | 35 | HM | the run length when the reservoir is read back in random order instead of in order | not yet stated | not yet in X3 |
| 5.4.1-24 | 39 | HM | the effect of reversing the direction of runs at random on the mean run length | not yet stated | not yet in X3 |
| 5.4.1-25 | 40 | HM | integral equations for a one-word reservoir that outputs descending runs forever | not yet stated | not yet in X3 |
| 5.4.1-26 | 33 | M | the expected length of the first run of the one-word procedure for a reservoir of $r$ words | not yet stated | not yet in X3 |
| 5.4.1-27 | 30 | ▶ HM | natural selection with $P'<P$ that keeps records of later runs in the tree until only $P'$ of the current run are left | not yet stated | not yet in X3 |
| 5.4.1-28 | 25 |  | replacement selection for variable-length records | not yet stated | not yet in X3 |
| 5.4.1-29 | 22 |  | a map of the nodes of a large tree of losers onto a small right-threaded complete tree with balanced load and links | not yet stated | not yet in X3 |
| 5.4.1-30 | 29 | M | the least number of links of any host graph that meets the three conditions of the previous map | not yet stated | not yet in X3 |

### Lean

Nothing in this part is formalized in Lean. The Lean development covers replacement selection in general, as described in Part 2, but it has no probability model of random permutations and no natural selection with a reservoir. Part (a) of Theorem C5.5.4.1.11 is a statement about every finite list, and it could be stated without probability as a bound on the number of runs in terms of the number of deferred keys.

### Notes and history

The independence of the slots was proved by B. J. Gassner about 1958, according to TAOCP Section 5.4.1. The snowplow picture of replacement selection is due to E. F. Moore, according to the same section. The bound of Theorem C5.5.4.1.11 counts waiting keys instead of integrating a profile. Natural selection was proposed by Frazer and Wong, who found the mean run length $eP$ by experiment for $P\ge32$. The model of Theorem C5.5.4.1.13 shows why $e$ appears: the plow is slowed by the snow it has not yet reached, and the solution of $dx/dt=(L-x)/T$ is an exponential. For reservoirs of other sizes the run length changes, and exercises 5.4.1-21 and 5.4.1-22 give the formulas. The choice between replacement selection and natural selection depends on the cost of the reservoir traffic and on the memory that the reservoir takes from the tree.
