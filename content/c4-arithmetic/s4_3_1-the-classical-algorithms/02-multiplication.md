---
title: Multiplication
follows: "4.3.1"
nodes: [Algorithm 4.3.1M, 4.3.1-table-M, Program 4.3.1M, 4.3.1-thm-cost-M]
sources: [Knu97]
reads_with: []
requires: [P2, C4.4.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Multiplication

### Overview

The classical product of an $m$-place integer and an $n$-place integer multiplies each place of the first by each place of the second and adds the results with the right shifts. This file proves that a single running carry is enough, that it stays below $b$, and counts the work: $mn$ one-place products. It then gives a MIX program with its exact time.

### The ideas

**The product is a double sum.** If $u=\sum_iu_ib^i$ and $v=\sum_jv_jb^j$, then $uv=\sum_j\bigl(\sum_iu_iv_j\,b^i\bigr)b^j$. The inner sum is the product of $u$ by the single place $v_j$, shifted by $j$ places. The algorithm adds these $n$ shifted rows as it goes, one row at a time, and never holds more than the result array.

**One place of carry is enough.** The one-place step computes $t=u_iv_j+w_{i+j}+k$ with a result place $w_{i+j}$ and a carry $k$, all below $b$. The largest value is $(b-1)^2+(b-1)+(b-1)=b^2-1$. So $t$ is a two-place number, its low place is the new $w_{i+j}$, and its high place is a carry below $b$. The step is the $a_0$ operation: one product, two additions.

### Definitions, results and proofs

The result of this file is the exactness of the running carry and the count of one-place products. Both are proved with the algorithm below, in its correctness and cost parts.

### Algorithms and programs

**Algorithm C4.4.3.1.6 (classical multiplication of nonnegative integers, TAOCP Algorithm 4.3.1M).** Input: $u=(u_{m-1}\ldots u_0)_b$ and $v=(v_{n-1}\ldots v_0)_b$. Output: $w=(w_{m+n-1}\ldots w_0)_b=uv$.

Node: Algorithm 4.3.1M · Lean: not yet stated

*The idea.* Clear the low part of the result. For each place $v_j$ of the multiplier, add the row $u\cdot v_j\,b^j$ into $w$ with a carry that runs along the row. The carry that leaves the top of the row goes into the place $w_{j+m}$, which no earlier row has touched.

*The steps.*

```text
for i from 0 to m-1: w[i] <- 0
for j from 0 to n-1:
    k <- 0
    for i from 0 to m-1:
        t <- u[i]*v[j] + w[i+j] + k
        w[i+j] <- t mod b
        k <- floor(t / b)
    w[j+m] <- k
```

A version that skips a row when $v_j=0$ is legal. The row adds nothing, and $w_{j+m}$ must then be set to $0$.

*A worked run.* Take $b=10$, $u=5827$ ($m=4$, places $u_0,\ldots,u_3=7,2,8,5$) and $v=364$ ($n=3$, places $4,6,3$). Each line of the table is one pass of the inner loop, with the value of $t$ and the whole array $w_6\ldots w_0$ after the pass. The line "end" is the store of the final carry of the row.

| $j$ | $i$ | $u_iv_j$ | $t$ | $w_6\ldots w_0$ |
|---|---|---|---|---|
| 0 | 0 | 28 | 28 | 0000008 |
| 0 | 1 | 8 | 10 | 0000008 |
| 0 | 2 | 32 | 33 | 0000308 |
| 0 | 3 | 20 | 23 | 0003308 |
| 0 | end | | carry 2 to $w_{4}$ | 0023308 |
| 1 | 0 | 42 | 42 | 0023328 |
| 1 | 1 | 12 | 19 | 0023928 |
| 1 | 2 | 48 | 52 | 0022928 |
| 1 | 3 | 30 | 37 | 0072928 |
| 1 | end | | carry 3 to $w_{5}$ | 0372928 |
| 2 | 0 | 21 | 30 | 0372028 |
| 2 | 1 | 6 | 11 | 0371028 |
| 2 | 2 | 24 | 32 | 0321028 |
| 2 | 3 | 15 | 21 | 0121028 |
| 2 | end | | carry 2 to $w_{6}$ | 2121028 |

The result is $w=2121028$, and Python gives $5827\cdot364=2121028$. The largest $t$ of the run is $52<100=b^2$.

*Correctness.* Let $V_j=\sum_{l<j}v_lb^l$, and let $S=\sum_{l<j+m}w_lb^l$ be the number held in the places of $w$ below $j+m$. The places read in the row $j$ are $w_j,\ldots,w_{j+m-1}$, and each one was written earlier: by the clearing loop or by the end of a previous row. The invariant at the pass $(j,i)$ is

$$S+k\,b^{i+j}=u\,V_j+(u\bmod b^i)\,v_j\,b^j.$$

At the start of the row $j$, $i=0$ and $k=0$, and the claim is $S=uV_j$, the product of $u$ by the first $j$ places of $v$. For $j=0$ it holds since $S=0$. In a pass, $t=u_iv_j+w_{i+j}+k\le(b-1)^2+2(b-1)=b^2-1$. So the new place $w_{i+j}=t\bmod b$ and the new carry $k'=\lfloor t/b\rfloor\le b-1$ satisfy $t=w_{i+j}+k'b$. The change of the left side is $w'_{i+j}b^{i+j}+k'b^{i+j+1}-w_{i+j}b^{i+j}-kb^{i+j}=(t-w_{i+j}-k)b^{i+j}=u_iv_jb^{i+j}$, and the right side changes by $u_iv_jb^{i+j}$ too. At the end of the row, $i=m$ and $(u\bmod b^m)=u$, so $S+kb^{m+j}=uV_j+uv_jb^j=uV_{j+1}$. The store $w_{j+m}\leftarrow k$ with $k<b$ moves the term $kb^{m+j}$ into $S$, and $S=uV_{j+1}$ at the start of the row $j+1$. At $j=n$ the number $S$ has $m+n$ places and equals $uv$.

*Cost.* The inner pass runs $mn$ times. Each pass has one one-place product, two additions of places, and one split of $t$ into its two places. So the algorithm makes exactly $mn$ one-place products and $2mn$ additions of places, and its time is $O(mn)$. With $m=n$ the time is quadratic in the number of places. Section 4.3.3 gives methods with a smaller exponent.

**Program C4.4.3.1.7 (classical multiplication, TAOCP Program 4.3.1M).** The handbook's MIX version works with the two loops of the algorithm.

Node: Program 4.3.1M · Lean: not yet stated

*Registers and memory.* The arrays $U$, $V$, $W$ hold $u$, $v$, $w$, and CARRY is one scratch word. Let $b=B^5$ with byte size $B$. Register I1 holds $i-m$, I2 holds $j-n$ and I3 holds $i+j$. Register A and X hold the product, with the rule that `MUL` puts the high five bytes in A and the low five in X, and `SLC 5` swaps them.

```text
START  ENT1  M-1
CLR    STZ   W,1        w[i] <- 0 for i = M-1 down to 0
       DEC1  1
       J1NN  CLR
       ENN2  N          I2 <- j - n, with j = 0
       JOV   *+1        turn the overflow toggle off
OUT    ENT3  N,2        I3 <- j
       ENN1  M          I1 <- i - m, with i = 0
       ENTX  0          carry k <- 0
INN    STX   CARRY      save the carry k
       LDA   U+M,1      A <- u[i]
       MUL   V+N,2      rAX <- u[i]*v[j]
       SLC   5          A <- low part, X <- high part
       ADD   W,3        A <- low + w[i+j]
       JNOV  *+2
       INCX  1          wrapped: high part + 1
       ADD   CARRY      A <- A + k
       JNOV  *+2
       INCX  1          wrapped: high part + 1
       STA   W,3        w[i+j] <- A
       INC1  1
       INC3  1
       J1N   INN        until i = m
       STX   W,3        w[j+m] <- k
       INC2  1
       J2N   OUT        until j = n
```

*Invariant at INN.* The register X holds the carry $k$ of the algorithm and CARRY is free. The two `JNOV` tests and the two `INCX 1` add the wraps of the two additions into the high part. The high part of the product plus the two wraps is $\lfloor t/b\rfloor$, and it is below $b$ because $t\le b^2-1$. The store at the end of the row reaches $w_{j+m}$ because I3 equals $j+m$ after $m$ passes.

*Running time.* The clearing loop takes $4m+1$, the set-up `ENN2`, `JOV` takes 2. Each row costs $3$ for its entry (`ENT3`, `ENN1`, `ENTX`) and $4$ for its exit (`STX`, `INC2`, `J2N`), that is $7n$ in all. One inner pass costs $2+2+10+2+2+1+2+1+2+1+1+1=27$ cycles, plus one cycle for each `INCX`. Let $K$ be the total number of wraps over all passes. Then

$$T=4m+3+7n+27mn+K.$$

*Check.* The memory is zero except as stated. Byte size $100$, $b=10^{10}$, $m=n=2$. Take $u=(u_0,u_1)=(9999999999,3)$ and $v=(v_0,v_1)=(9999999999,2)$. The program leaves $w=(w_0,w_1,w_2,w_3)=(1,9999999993,11,0)$ with $K=2$ and the simulator reports $T=135=8+3+14+108+2$. The product is $(4b-1)(3b-1)=12b^2-7b+1$, which is $11b^2+(b-7)b+1$, as stored. A run on 300 random pairs with $m,n\le5$, including digits $0$, $1$ and $b-1$, gave $uv$ and $T=4m+3+7n+27mn+K$ each time.

### The exercises

The exercises of this file are Exercise 4.3.1-13 (a program for multiplication by a single place), Exercise 4.3.1-14 (a proof of the multiplication algorithm by inductive assertions) and Exercise 4.3.1-15 (the product of two fractions, rounded to $n$ places, with the products of places far to the right left out). The table of all 43 exercises is in the last file of this chapter.

### Lean

Nothing of this file is stated in Lean yet. A statement would be that the output list of the algorithm has `Nat.ofDigits b w = Nat.ofDigits b u * Nat.ofDigits b v`.

### Notes and history

The classical product has been the standard for primary schools for centuries. Its cost $mn$ is the baseline for the methods of Section 4.3.3.
