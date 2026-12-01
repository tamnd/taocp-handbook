---
title: The cascade pattern and its perfect distributions
follows: "5.4.3"
nodes: [5.4.3-def-cascade, 5.4.3-thm-perfect, 5.4.3-thm-growth, 5.4.3-alg-levels]
sources: [Knu98]
reads_with: []
requires: [P3, P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## The cascade pattern and its perfect distributions

### Overview

The polyphase merge of Section 5.4.2 ends a phase as soon as one input tape is empty. The cascade merge does more in one go. It merges all $T-1$ input tapes until the shortest is empty, then merges the remaining tapes with one way less, and so on down to a copy of the longest tape. This sequence of merges is one pass. At the end of a pass every run has been read once.

This part defines the pass and the perfect distributions, which are the run counts that make every pass leave a perfect distribution of the next lower level. It proves that one pass takes level $n$ to level $n-1$, so that the number of passes is the level, and that the totals grow like the powers of $\lambda=1/(2\sin(\pi/(4T-2)))$. It gives a procedure for the levels. The dummy runs and the merge algorithm are in the next part.

### The ideas

**A pass is a staircase.** Let the input tapes hold $c_1\ge c_2\ge\cdots\ge c_p$ runs, with $p=T-1$. A $p$-way merge can run $c_p$ times before tape $p$ is empty. Then a $(p-1)$-way merge can run $c_{p-1}-c_p$ times. Then a $(p-2)$-way merge can run $c_{p-2}-c_{p-1}$ times, and so on. The last step is a one-way merge, which is a copy, and it runs $c_1-c_2$ times.

**The outputs fill the empty tapes.** The $p$-way merge writes on the empty tape $T$. When tape $p$ is empty, the $(p-1)$-way merge writes on it. Each merge writes on the tape that the merge before it emptied. So no tape is ever read and written in the same step.

**Level $n$ goes to level $n-1$.** The new counts are the differences $c_j-c_{j+1}$. The perfect distributions are chosen so that these differences are exactly the counts of the level below, in reverse order.

**Work is passes times runs.** Every run on a tape is read once in the pass. So a pass costs the total length of the data, and the work with the copies is the level times the number of runs.

**Growth.** The counts of level $n+1$ are partial sums of the counts of level $n$. This is a linear map with a symmetric non-negative matrix. Its dominant eigenvalue has an explicit eigenvector, and the totals grow by that eigenvalue per level.

### Definitions, results and proofs

**Definition C5.5.4.3.1 (cascade pass and perfect cascade distribution, TAOCP Section 5.4.3).** Let $T\ge3$ and $p=T-1$. A cascade state is a list of counts $(c_1,\ldots,c_p)$ of runs on tapes $1,\ldots,p$ with $c_1\ge\cdots\ge c_p\ge0$, together with an empty tape $T$. Put $c_{p+1}=0$. A cascade pass does, for $j=p,p-1,\ldots,1$ in this order, the following $c_j-c_{j+1}$ times: merge the first runs of tapes $1,\ldots,j$ into one run and append it to tape $j+1$. The merge for $j=1$ is a copy. Write $t_n$ for the sum of the counts of level $n$. The perfect cascade distribution of level $0$ is $(1,0,\ldots,0)$. The perfect distribution of level $n+1$ from the one $(c_1,\ldots,c_p)$ of level $n$ is $(e_1,\ldots,e_p)$ with
$$e_k=c_1+c_2+\cdots+c_{p+1-k}\qquad(1\le k\le p).$$

Node: 5.4.3-def-cascade · Lean: not yet stated

*Explanation.* The rule $e_k$ says that tape $k$ of the new level receives the sum of the first $p+1-k$ old counts. So the first tape gets all of the old counts, and the last tape gets only the first old count. The next theorem proves that a pass undoes this rule. The pass is written in the order of the merges, from the widest to the copy. Each merge takes the first run of each tape that it uses.

*Example 1.* Take $T=5$, so $p=4$, and the state $(4,3,2,1)$ with all runs of length 1. The differences are $c_4-c_5=1$, $c_3-c_4=1$, $c_2-c_3=1$ and $c_1-c_2=1$. The four-way merge writes a run of length 4 on tape 5. The tapes now hold $(3,2,1,0)$. The three-way merge writes a run of length 3 on tape 4, and the tapes hold $(2,1,0,0)$. The two-way merge writes a run of length 2 on tape 3, and the tapes hold $(1,0,0,0)$. The copy writes a run of length 1 on tape 2. Tapes 2 to 5 now hold one run each, of lengths $1,2,3,4$, and the total length is 10, the same as before the pass. The counts $(1,1,1,1)$ are the perfect distribution of level 1.

*Example 2.* Take $T=3$, so $p=2$, and the state $(5,3)$ with runs of length 1. The two-way merge runs $c_2-c_3=3$ times and writes three runs of length 2 on tape 3. The tapes hold $(2,0)$. The copy runs $c_1-c_2=2$ times and writes two runs of length 1 on tape 2. Tape 2 holds 2 runs and tape 3 holds 3 runs. In reverse order the counts are $(3,2)$. This is level 3, and the state $(5,3)$ is level 4, because the rule gives $e_1=3+2=5$ and $e_2=3$ for the level 3 list $(3,2)$.

**Theorem C5.5.4.3.2 (the perfect cascade distributions, TAOCP Section 5.4.3).** Let $p\ge2$ and let $c^{(n)}=(c_1,\ldots,c_p)$ be the perfect distribution of level $n$. Then the following facts hold. (a) The counts do not increase with $k$, and for $n\ge1$ they are all at least 1. Also $c^{(n)}_1=t_{n-1}$, $c^{(n)}_p=c^{(n-1)}_1$ and $t_n=\sum_{i=1}^{p}(p+1-i)\,c^{(n-1)}_i$. (b) A cascade pass applied to the state $c^{(n)}$ with $n\ge1$ puts the counts $c^{(n-1)}_p,\ldots,c^{(n-1)}_1$ on tapes $2,\ldots,T$, and tape 1 is empty. (c) Let the state $c^{(n)}$ hold $S=t_n$ runs of total length $S$. A merge that applies the pass and renames the tapes so that the counts decrease reaches one run after exactly $n$ passes, and each pass reads a total length $S$. So the work, with the copies counted, is $nS$.

Node: 5.4.3-thm-perfect · Lean: not yet stated

*Explanation.* Part (a) gives the shape of a level. Part (b) is the core. The pass is the inverse of the rule of Definition C5.5.4.3.1, so the sort goes down one level per pass. Part (c) turns this into the cost. Table 1 lists the levels for $T=4$ and $T=5$ with $S=t_n$ and the work $nS$.

*Example 1.* Take $T=4$ and level 3, the state $(6,5,3)$ with $S=14$. The pass does $c_3-c_4=3$ three-way merges, $c_2-c_3=2$ two-way merges and $c_1-c_2=1$ copy. It puts $(1,2,3)$ runs on tapes 2, 3 and 4. In reverse order this is $(3,2,1)$, the level 2 list. The work of the pass is $3\times3+2\times2+1=14=S$.

*Example 2.* Take $T=5$ and level 3, the state $(10,9,7,4)$ with $S=30$. The differences are $4,3,2,1$. The pass writes counts $(1,2,3,4)$ on tapes 2 to 5, and in reverse order this is $(4,3,2,1)$, the level 2 list of Definition C5.5.4.3.1. The work of the pass is $4\times4+3\times3+2\times2+1=30$. By (c), the whole sort has 3 passes and work $3\times30=90$.

*Proof.* Proof plan: show (a) by induction on the level. Then count the runs that each merge of a pass takes from each tape, to get (b). Then follow the lengths for (c).

(a) At level 0 the counts are $(1,0,\ldots,0)$, which do not increase. Let $e$ be the level obtained from $c$ by the rule. For $k<p$, $e_k-e_{k+1}=c_{p+1-k}\ge0$, and $e_p=c_1\ge0$. So the counts of $e$ do not increase. Also $e_1=c_1+\cdots+c_p=t_{n-1}$ and $e_p=c_1$ are the two identities of (a). The first count of every level is at least 1, because it is 1 at level 0 and equals $t_{m-1}\ge1$ at level $m\ge1$. So $e_k\ge e_p=c_1\ge1$ for $n\ge1$. Finally $\sum_ke_k=\sum_k\sum_{i\le p+1-k}c_i$ counts each $c_i$ once for each $k\le p+1-i$, which is $p+1-i$ times.

(b) Let the state be $c=c^{(n)}$ with $c_{p+1}=0$. Process the merges in the order $j=p,\ldots,1$. Claim: before the merges of index $j$, tape $i$ with $i\le j$ holds $c_i-c_{j+1}$ runs. For $j=p$ this says tape $i$ holds $c_i$, which is true. The merges of index $j$ run $c_j-c_{j+1}$ times. Tape $j$ holds exactly $c_j-c_{j+1}$ runs, so it is empty after that, and tapes $i<j$ hold at least this many. So the merges are possible, they use one run from each of tapes $1,\ldots,j$, and tape $i\le j$ holds $c_i-c_{j+1}-(c_j-c_{j+1})=c_i-c_j$ afterwards. This is the claim for $j-1$. The merges of index $j$ write on tape $j+1$. By the claim for $j+1$, tape $j+1$ held $c_{j+1}-c_{j+2}$ runs before the merges of index $j+1$, and those merges ran that many times. So tape $j+1$ is empty, or it is tape $T$ when $j=p$. The outputs do not mix with unread runs. At the end tape $j+1$ holds $c_j-c_{j+1}$ runs for $j=1,\ldots,p$, and tape 1 is empty. Write $d=c^{(n-1)}$. The rule gives $c_j-c_{j+1}=d_{p+1-j}$ for $j<p$ and $c_p=d_1=d_{p+1-p}$. So tape $j+1$ receives $d_{p+1-j}$ runs for $j=1,\ldots,p$, which is the list $d_p,\ldots,d_1$ on tapes $2,\ldots,T$.

(c) By (b), after a pass the counts on the tapes, in decreasing order, are the level $n-1$ distribution. So the renamed state is a cascade state of level $n-1$. After $n$ passes the level is 0, and the state is the counts $(1,0,\ldots,0)$, which is one run. In a pass, every run on tapes $1,\ldots,p$ is taken by exactly one merge, because each tape is emptied. No output is read again in the same pass, by the order of the merges. So the merges read each run once. The total length is the same before and after a pass, so each pass reads length $S$. $\square$

*Check.* The pass was run on counts in python3 for $p=2$ to 9 and levels 1 to 9. In every case the counts on tapes $2,\ldots,T$ were the reversed level $n-1$, and the identities of (a) held.

**Table 1.** The perfect cascade distributions for $T=4$ and $T=5$. The counts come from the rule of Definition C5.5.4.3.1 and the passes and the work from Theorem C5.5.4.3.2. The work counts the copies.

| $T$ | level $n$ | counts on tapes $1$ to $p$ | $S=t_n$ | passes | work $nS$ |
|---|---|---|---|---|---|
| 4 | 1 | (1, 1, 1) | 3 | 1 | 3 |
| 4 | 2 | (3, 2, 1) | 6 | 2 | 12 |
| 4 | 3 | (6, 5, 3) | 14 | 3 | 42 |
| 4 | 4 | (14, 11, 6) | 31 | 4 | 124 |
| 4 | 5 | (31, 25, 14) | 70 | 5 | 350 |
| 4 | 6 | (70, 56, 31) | 157 | 6 | 942 |
| 4 | 7 | (157, 126, 70) | 353 | 7 | 2471 |
| 5 | 1 | (1, 1, 1, 1) | 4 | 1 | 4 |
| 5 | 2 | (4, 3, 2, 1) | 10 | 2 | 20 |
| 5 | 3 | (10, 9, 7, 4) | 30 | 3 | 90 |
| 5 | 4 | (30, 26, 19, 10) | 85 | 4 | 340 |
| 5 | 5 | (85, 75, 56, 30) | 246 | 5 | 1230 |
| 5 | 6 | (246, 216, 160, 85) | 707 | 6 | 4242 |

**Theorem C5.5.4.3.3 (growth of the cascade numbers, TAOCP Section 5.4.3).** Let $p\ge2$, $\theta=\pi/(4p+2)$, $\lambda=1/(2\sin\theta)$ and $v_k=\cos((2k-1)\theta)$ for $1\le k\le p$. Then the following facts hold. (a) The numbers $v_k$ are positive and $v_1+\cdots+v_{p+1-k}=\lambda v_k$ for $1\le k\le p$. (b) For every $k$ there is a constant $r<\lambda$ with $c_k^{(n)}=\lambda^n\,v_1v_k/(v_1^2+\cdots+v_p^2)+O(r^n)$. (c) The totals satisfy $t_n=C\lambda^n+O(r^n)$ with $C=v_1(v_1+\cdots+v_p)/(v_1^2+\cdots+v_p^2)>0$, so $t_n/t_{n-1}\to\lambda$. (d) For $S=t_n$ the number of passes is $n=(\ln S-\ln C)/\ln\lambda+o(1)$.

Node: 5.4.3-thm-growth · Lean: not yet stated

*Explanation.* Part (a) is a trigonometric identity and it gives the eigenvalue and the eigenvector. Part (b) and (c) say that the totals grow by the factor $\lambda$ per level, with a constant $C$ that is found from the eigenvector. Part (d) says that the passes grow like $\ln S/\ln\lambda$. Table 2 lists $\lambda$, $C$ and the coefficient $1/\ln\lambda$ for $T=3$ to 10, next to the coefficient of the polyphase merge from Table 3 of Section 5.4.2. The constant $C$ has a closed form. Part (a) with $k=1$ gives $v_1+\cdots+v_p=\lambda v_1$. The identity $\sum_{k=1}^p\cos((2k-1)x)=\sin(2px)/(2\sin x)$ at $x=2\theta=\pi/(2p+1)$ gives $\sum_{k=1}^p\cos((4k-2)\theta)=\sin(\pi-2\theta)/(2\sin2\theta)=1/2$, so $v_1^2+\cdots+v_p^2=p/2+1/4=(2T-1)/4$. So $C=4\lambda\cos^2\theta/(2T-1)$. For $T=3$ this is $1.171$, as in Table 2.

*Example 1.* Take $T=3$, so $p=2$ and $\theta=\pi/10$. Then $\lambda=1/(2\sin18^\circ)=1.6180$, $v=(0.9511,0.5878)$ and the partial sums are $1.5388$ and $0.9511$. These equal $\lambda v_1=1.5388$ and $\lambda v_2=0.9511$. The totals $t_n$ are $1,2,3,5,8,\ldots$, which are Fibonacci numbers, and $\lambda$ is the golden ratio.

*Example 2.* Take $T=4$, so $p=3$ and $\theta=\pi/14$. Then $\lambda=2.2470$ and $v=(0.9749,0.7818,0.4339)$. The three partial sums are $2.1906$, $1.7568$ and $0.9749$, and these equal $\lambda v_1$, $\lambda v_2$ and $\lambda v_3$. The limiting shares $v_k/(v_1+v_2+v_3)$ are $(0.445,0.357,0.198)$. Level 7 of Table 1 has $(157,126,70)/353=(0.445,0.357,0.198)$.

*Proof.* Proof plan: the recurrence step first. Put the rule of Definition C5.5.4.3.1 into the form of a matrix, find a positive eigenvector, and use the Perron theorem to show that its eigenvalue is the largest. Then the asymptotic step: split the matrix into its dominant part and a remainder, and read off the growth.

The recurrence step. Let $Q$ be the $p\times p$ matrix with $Q_{ki}=1$ if $k+i\le p+1$ and $Q_{ki}=0$ otherwise. By the rule, $c^{(n+1)}=Qc^{(n)}$, so $c^{(n)}=Q^nu$ with $u=(1,0,\ldots,0)^{\mathsf T}$. The matrix $Q$ is symmetric. For (a), use $2\sin\theta\cos((2i-1)\theta)=\sin(2i\theta)-\sin((2i-2)\theta)$. Summing over $i=1,\ldots,m$ gives $\sum_{i\le m}\cos((2i-1)\theta)=\sin(2m\theta)/(2\sin\theta)$. Take $m=p+1-k$. Since $2(p+1)\theta=\pi/2+\theta$, it follows that $\sin(2m\theta)=\sin(\pi/2+\theta-2k\theta)=\cos((2k-1)\theta)$. So $(Qv)_k=v_k/(2\sin\theta)=\lambda v_k$. The numbers $v_k$ are positive, because $0<(2k-1)\theta\le(2p-1)\pi/(4p+2)<\pi/2$.

The asymptotic step. The entry $(Q^2)_{kj}$ counts the indices $i$ with $1\le i\le p+1-k$ and $1\le i\le p+1-j$. It is at least 1, because $i=1$ qualifies. So $Q^2$ has only positive entries. By the Perron theorem for such matrices, which is proved in books on matrix analysis, the spectral radius of $Q$ is a simple eigenvalue, every other eigenvalue has a smaller absolute value, and only the spectral radius has an eigenvector with all entries positive. By (a) the vector $v$ is such an eigenvector, so $\lambda$ is the spectral radius. Let $r$ be the largest absolute value of the other eigenvalues, so $r<\lambda$. Since $Q$ is symmetric, the spectral theorem gives $Q^n=\lambda^n vv^{\mathsf T}/(v^{\mathsf T}v)+R_n$ with $R_n$ symmetric and of norm $r^n$. Apply this to $u$. Then $c^{(n)}_k=\lambda^nv_kv_1/(v^{\mathsf T}v)+O(r^n)$, which is (b). Summing over $k$ gives (c). Since $C>0$, $t_n/t_{n-1}=\lambda(1+O((r/\lambda)^n))\to\lambda$.

For (d), take logarithms of $S=t_n=C\lambda^n(1+o(1))$. This gives $\ln S=\ln C+n\ln\lambda+o(1)$. By Theorem C5.5.4.3.2 the number of passes is $n$. $\square$

*Check.* The identity of (a) was evaluated in python3 for $p=2$ to 11, and the largest difference between the two sides was $1.3\times10^{-15}$. For $T=3$ to 10 the ratio $t_{20}/t_{19}$ was computed from the exact counts, and it matches $\lambda$ to the four decimals of Table 2. The values of $C$ were found from the formula of (c), and they match $t_{20}/\lambda^{20}$ to the three decimals shown.

**Table 2.** The constants of Theorem C5.5.4.3.3 for $T=3$ to 10 tapes. The column $t_{20}/t_{19}$ comes from the exact counts. The last column is the coefficient $1/(\delta\ln\varphi)$ of $\ln S$ for the polyphase merge, from Table 3 of Section 5.4.2. Both coefficients count passes. The cascade coefficient is the smaller from $T=7$ on, and the two are equal to three decimals at $T=6$.

| $T$ | $\lambda$ | $t_{20}/t_{19}$ | $C$ | passes per $\ln S$: $1/\ln\lambda$ | constant $-\ln C/\ln\lambda$ | polyphase coefficient |
|---|---|---|---|---|---|---|
| 3 | 1.6180 | 1.6180 | 1.171 | 2.078 | $-0.328$ | 1.504 |
| 4 | 2.2470 | 2.2470 | 1.220 | 1.235 | $-0.246$ | 1.015 |
| 5 | 2.8794 | 2.8794 | 1.241 | 0.946 | $-0.204$ | 0.863 |
| 6 | 3.5133 | 3.5133 | 1.252 | 0.796 | $-0.179$ | 0.796 |
| 7 | 4.1481 | 4.1481 | 1.258 | 0.703 | $-0.161$ | 0.762 |
| 8 | 4.7834 | 4.7834 | 1.262 | 0.639 | $-0.148$ | 0.744 |
| 9 | 5.4190 | 5.4190 | 1.264 | 0.592 | $-0.139$ | 0.734 |
| 10 | 6.0548 | 6.0548 | 1.266 | 0.555 | $-0.131$ | 0.728 |


### Algorithms and programs

**Algorithm C5.5.4.3.4 (levels of the perfect cascade distributions, TAOCP Section 5.4.3).** Input: the number $p\ge2$ of input tapes and a level $N\ge1$. Output: for each level $n=0,\ldots,N$ the counts $c^{(n)}$ and the total $t_n$.

Node: 5.4.3-alg-levels · Lean: not yet stated

*The idea.* Level $n+1$ is made of the partial sums of level $n$, read in the reverse order. Keep the counts in one array. Compute the prefix sums first, then write them back reversed.

*The steps.*

```text
procedure CascadeLevels(p, N):
    c[1] <- 1
    for k <- 2 to p:  c[k] <- 0
    t[0] <- 1
    output (0, c, t[0])
    for n <- 1 to N:
        s <- 0
        for k <- 1 to p:
            s <- s + c[k]
            pre[k] <- s
        t[n] <- 0
        for k <- 1 to p:
            c[k] <- pre[p+1-k]
            t[n] <- t[n] + c[k]
        output (n, c, t[n])
```

*A worked run.* Take $p=6$, so $T=7$, and $N=4$. At $n=1$ the prefix sums of $(1,0,0,0,0,0)$ are all 1, so $c=(1,1,1,1,1,1)$ and $t_1=6$. At $n=2$ the prefix sums of $(1,1,1,1,1,1)$ are $1,2,3,4,5,6$. Reversed, they give $c=(6,5,4,3,2,1)$ and $t_2=21$. At $n=3$ the prefix sums of $(6,5,4,3,2,1)$ are $6,11,15,18,20,21$. Reversed, they give $c=(21,20,18,15,11,6)$ and $t_3=91$. At $n=4$ the prefix sums of that list are $21,41,59,74,85,91$. Reversed, they give $c=(91,85,74,59,41,21)$ and $t_4=371$.

*Correctness.* Invariant: at the start of the iteration for $n$, the array $c$ holds the perfect distribution of level $n-1$ and $t[n-1]$ is its sum. The first loop makes $pre[k]=c_1+\cdots+c_k$. The second loop sets $c_k\leftarrow pre[p+1-k]=c_1+\cdots+c_{p+1-k}$, which is the rule of Definition C5.5.4.3.1, and $t[n]$ is the sum of the new counts. The invariant holds at $n=1$ because $c=(1,0,\ldots,0)$ is level 0.

*Cost.* The loops of one iteration take $O(p)$ time, so the whole procedure takes $O(pN)$ time and $O(p)$ memory besides the output. By Theorem C5.5.4.3.3 the numbers $t_n$ grow like $\lambda^n$, so $t_n$ needs about $n\log_2\lambda$ bits.

### The exercises

The exercise table is in the second part of this section, after the dummy runs.

### Lean

The project tamnd/taocp-lean has TAOCP/Notation/Fibonacci.lean with `TAOCP.fibInt`, which is built on `Nat.fib`, and it has no Volume 3 sorting file. Mathlib has `Nat.fib` and the lemma `Nat.fib_add_two`. For $p=2$ the totals of Theorem C5.5.4.3.3 are the Fibonacci numbers, as in Example 1 of that theorem. The perfect distributions for $p\ge3$, the pass and the eigenvector of part (a) are not in Lean yet. A statement of part (b) of Theorem C5.5.4.3.2 would define the pass on lists of runs and prove the claim of its proof by induction on $j$.

### Notes and history

Knuth credits the cascade merge to B. K. Betz and W. C. Carter, in 1959, and notes that it was found before the polyphase merge. He credits the first analysis to Carter, the explicit growth ratio $1/(2\sin\theta)$ to R. W. Floyd in 1964, and an independent study of the numbers to G. N. Raney, who met them outside sorting. The proof of Theorem C5.5.4.3.3 uses only the Perron theorem and a sum of cosines. The other eigenvalues of $Q$ give a closed form for every count, which this text does not state. Exercises 5.4.3-8 and 5.4.3-9 ask for such forms. Floyd and Raney used matrices in their proofs, as the proof above does, and Exercise 5.4.3-6 asks for the matrix for six tapes, which the proof above gives for every $p$.
