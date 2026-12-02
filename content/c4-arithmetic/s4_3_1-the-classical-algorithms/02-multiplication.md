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
reviewed_by: [auditor@claude-opus-5-5]
---
## Multiplication

### Overview

Multiplying an $m$-place integer by an $n$-place integer means multiplying each place of the first by each place of the second and adding the results with the right shifts. The questions are whether a single running carry can do the adding, how large that carry can become, and what the work comes to. The answers are that one carry below $b$ suffices, and that the work is $mn$ one-place products. A MIX program with its exact running time follows.

### The ideas

If $u=\sum_iu_ib^i$ and $v=\sum_jv_jb^j$, then $uv=\sum_j\bigl(\sum_iu_iv_j\,b^i\bigr)b^j$. The inner sum is the product of $u$ by the single place $v_j$, shifted by $j$ places. The algorithm adds these $n$ shifted rows into the result as it goes, one row at a time, and never holds more than the result array.

The one-place step computes $t=u_iv_j+w_{i+j}+k$ from a result place $w_{i+j}$ and a carry $k$, all below $b$. The largest value is $(b-1)^2+(b-1)+(b-1)=b^2-1$, so $t$ is a two-place number whose low place is the new $w_{i+j}$ and whose high place is a carry below $b$. The step therefore costs one product of places and two additions, and no third place is ever needed.

### Definitions, results and proofs

The bound on $t$ is what fixes the size of the registers, so it is stated first.

**Theorem C4.4.3.1.6 (the bounds of the inner step, TAOCP eq. 4.3.1-(1)).** In the classical product below, each value $t=u_iv_j+w_{i+j}+k$ satisfies $0\le t<b^2$, and each carry satisfies $0\le k<b$.

Node: 4.3.1-(1) · Lean: `TAOCP.S4_3_1.rowAdd_spec` (partial)

A two-place register holds $t$, and a one-place register holds the carry. For $b=10$ the worst case is $u_i=v_j=w_{i+j}=k=9$, which gives $t=81+9+9=99=b^2-1$, with the new place $9$ and the new carry $9<b$. The bound is attained, so no smaller register would do.

*Proof.* Induct on the passes. The first pass of a row starts with $k=0$, and every place of $w$ is a digit, so $w_{i+j}\le b-1$. If $k\le b-1$ at the start of a pass, then $t\le(b-1)^2+(b-1)+(b-1)=b^2-1$. The new carry is $\lfloor t/b\rfloor\le\lfloor(b^2-1)/b\rfloor=b-1$, and the new place $t\bmod b$ is a digit. So the bounds hold at the start of the next pass. $\square$

### Algorithms and programs

**Algorithm C4.4.3.1.7 (classical multiplication of nonnegative integers, TAOCP Algorithm 4.3.1M).** Input: $u=(u_{m-1}\ldots u_0)_b$ and $v=(v_{n-1}\ldots v_0)_b$. Output: $w=(w_{m+n-1}\ldots w_0)_b=uv$.

Node: Algorithm 4.3.1M · Lean: `TAOCP.S4_3_1.mulDigits`, `TAOCP.S4_3_1.mulDigits_spec`

Clear the low part of the result. For each place $v_j$ of the multiplier, add the row $u\cdot v_j\,b^j$ into $w$ with a carry that runs along the row. The carry that leaves the top of the row goes into the place $w_{j+m}$, which no earlier row has touched.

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

A version that skips a row when $v_j=0$ is legal, provided that $w_{j+m}$ is then set to $0$, since the row adds nothing.

**Example C4.4.3.1.8 (a run of the classical product, the counterpart of TAOCP Table 4.3.1-1).** Take $b=10$, $u=5827$ ($m=4$, places $u_0,\ldots,u_3=7,2,8,5$) and $v=364$ ($n=3$, places $4,6,3$). Each line of the table is one pass of the inner loop, with the value of $t$ and the whole array $w_6\ldots w_0$ after the pass. The line "end" is the store of the final carry of the row.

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

Node: 4.3.1-table-M · Lean: not yet stated

The result is $w=2121028$, which is $5827\cdot364$. The largest $t$ of the run is $52<100=b^2$, well inside the bound of Theorem C4.4.3.1.6. Notice that the row $j=1$ rewrites the places $w_1$ to $w_4$ that row $0$ had filled, and only the place $w_5$ is new; this is why the carry of a row can go to $w_{j+m}$ with no addition.

To prove the algorithm correct, the invariant has to describe a pass in the middle of a row, so it carries the part of $u$ already used. Let $V_j=\sum_{l<j}v_lb^l$, and let $S=\sum_{l<j+m}w_lb^l$ be the number held in the places of $w$ below $j+m$. The places read in the row $j$ are $w_j,\ldots,w_{j+m-1}$, and each one was written earlier, by the clearing loop or by the end of a previous row. The invariant at the pass $(j,i)$ is
$$S+k\,b^{i+j}=u\,V_j+(u\bmod b^i)\,v_j\,b^j.$$
At the start of the row $j$, $i=0$ and $k=0$, and the claim is $S=uV_j$, the product of $u$ by the first $j$ places of $v$. For $j=0$ it holds since $S=0$. In a pass, $t=u_iv_j+w_{i+j}+k\le(b-1)^2+2(b-1)=b^2-1$, so the new place $w_{i+j}=t\bmod b$ and the new carry $k'=\lfloor t/b\rfloor\le b-1$ satisfy $t=w_{i+j}+k'b$. The change of the left side is $w'_{i+j}b^{i+j}+k'b^{i+j+1}-w_{i+j}b^{i+j}-kb^{i+j}=(t-w_{i+j}-k)b^{i+j}=u_iv_jb^{i+j}$, and the right side changes by $u_iv_jb^{i+j}$ too. At the end of the row, $i=m$ and $(u\bmod b^m)=u$, so $S+kb^{m+j}=uV_j+uv_jb^j=uV_{j+1}$. The store $w_{j+m}\leftarrow k$ with $k<b$ moves the term $kb^{m+j}$ into $S$, and $S=uV_{j+1}$ at the start of the row $j+1$. At $j=n$ the number $S$ has $m+n$ places and equals $uv$.

The cost is the next question, and the count needs no more than the structure of the two loops.

**Analysis C4.4.3.1.9 (the cost of the classical product).** The classical product of an $m$-place and an $n$-place integer makes exactly $mn$ products of places and $2mn$ additions of places, so its time is $O(mn)$.

Node: 4.3.1-thm-cost-M · Lean: not yet stated

*Proof.* The inner pass runs once for each pair $(i,j)$ with $0\le i<m$ and $0\le j<n$, that is $mn$ times. Each pass has one product of places, two additions of places, and one split of $t$ into its two places. The clearing loop and the $n$ stores of a final carry add $m+n$ more steps. $\square$

For $u=5827$ and $v=364$ above, $mn=12$ products were made, one for each line of the table that is not an "end" line. With $m=n$ the time is quadratic in the number of places, and Section 4.3.3 gives methods with a smaller exponent.

**Program C4.4.3.1.10 (classical multiplication, TAOCP Program 4.3.1M).** A MIX program with the two loops of the algorithm.

Node: Program 4.3.1M · Lean: not yet stated

Its inner step adds the old place and the carry first, and multiplies after that. The arrays $U$, $V$, $W$ hold $u$, $v$, $w$, and CARRY and LOW are two scratch words. Let $b=B^5$ with byte size $B$. Register I1 holds $i-m$, I2 holds $j-n$ and I3 holds $i+j$. The rule of `MUL` is that it puts the high five bytes of the product in A and the low five in X, and `SLC 5` swaps A and X. The overflow toggle is not changed by `LDA`, `STA` or `MUL`, so a wrap can be read some instructions after the addition that caused it.

```text
START  ENT1  M-1
CLR    STZ   W,1        w[i] <- 0 for i = M-1 down to 0
       DEC1  1
       J1NN  CLR
       ENN2  N          I2 <- j - n, with j = 0
       JOV   *+1        turn the overflow toggle off
OUT    ENT3  N,2        I3 <- j
       ENN1  M          I1 <- i - m, with i = 0
       STZ   CARRY      carry k <- 0
INN    LDA   W,3        A <- w[i+j]
       ADD   CARRY      A <- (w[i+j] + k) mod b; the toggle keeps the wrap
       STA   LOW        LOW <- (w[i+j] + k) mod b
       LDA   U+M,1      A <- u[i]
       MUL   V+N,2      A <- high part, X <- low part of u[i]*v[j]
       JNOV  *+2
       INCA  1          first wrap: high part + 1
       SLC   5          A <- low part, X <- high part
       ADD   LOW        A <- (low part + LOW) mod b
       JNOV  *+2
       INCX  1          second wrap: high part + 1
       STA   W,3        w[i+j] <- t mod b
       STX   CARRY      k <- floor(t / b)
       INC1  1
       INC3  1
       J1N   INN        until i = m
       STX   W,3        w[j+m] <- k
       INC2  1
       J2N   OUT        until j = n
```

At INN, CARRY holds the carry $k$ of the algorithm and the toggle is off. Write $w_{i+j}+k=s_0+s_1b$ and $u_iv_j=h b+\ell$ with digits $s_0,h,\ell$ and $s_1\in\{0,1\}$. The first `ADD` leaves $s_0$ in LOW and sets the toggle when $s_1=1$, and the first `JNOV` adds $s_1$ to the high part $h$. The second `ADD` forms $\ell+s_0$, and its wrap $c\in\{0,1\}$ goes into X. So $t=u_iv_j+w_{i+j}+k=(h+s_1+c)b+((\ell+s_0)\bmod b)$, the store writes $t\bmod b$, and X holds $\lfloor t/b\rfloor$. This is below $b$ by the bounds of eq. 4.3.1-(1), so `INCA` and `INCX` never overflow. The store at the end of the row reaches $w_{j+m}$ because I3 equals $j+m$ after $m$ passes.

The clearing loop takes $4m+1$ cycles and the set-up `ENN2`, `JOV` takes $2$. Each row costs $4$ for its entry (`ENT3`, `ENN1`, and `STZ` with $2$) and $4$ for its exit (`STX`, `INC2`, `J2N`), that is $8n$ in all. One inner pass costs $2+2+2+2+10+1+2+2+1+2+2+1+1+1=31$ cycles, plus one cycle for each `INCA` or `INCX`. Let $K$ be the total number of wraps over all passes. Then
$$T=4m+3+8n+31mn+K.$$

To trace the program, take byte size $100$, $b=10^{10}$, $m=n=2$, $u=(u_0,u_1)=(9999999999,3)$ and $v=(v_0,v_1)=(9999999999,2)$. The product is $(4b-1)(3b-1)=12b^2-7b+1$, which is $11b^2+(b-7)b+1$, so the program leaves $w=(w_0,w_1,w_2,w_3)=(1,9999999993,11,0)$ with $K=2$ and $T=8+3+16+124+2=153$. The digits $b-1$ make the second addition wrap once in each row, so the trace exercises the correction of the high part.

### The exercises

Exercise 4.3.1-14 proves the multiplication algorithm by inductive assertions and is the natural companion of the invariant above. Exercise 4.3.1-13 asks for a program for multiplication by a single place, the special case $n=1$, and Exercise 4.3.1-15 multiplies two fractions, rounded to $n$ places, with the products of places far to the right left out. The table of all $43$ exercises of Section 4.3.1 is in the last file of this chapter.

### Lean

The Lean file models the algorithm as a sequence of rows, each added into the result with a carry. It proves that the product of $m$ digits and $n$ digits has $m+n$ digits, each in range, and that its value is the product of the two values; this is Exercise 4.3.1-14. The bound of the inner step is covered only in part: the file proves that a row gives digits in range for any incoming carry below $b$, and it does not state $t<b^2$ as such. The table of the run, the cost count and the MIX program are not formalized.

### Notes and history

The classical product has been the standard of the primary school for centuries. Its cost $mn$ is the baseline for the methods of Section 4.3.3.
