---
title: Places, addition and subtraction
follows: "4.3.1"
nodes: [4.3.1-def-multiprecision, Algorithm 4.3.1A, Program 4.3.1A, Algorithm 4.3.1S, Program 4.3.1S]
sources: [Knu97]
reads_with: []
requires: [P2, C4.4.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Places, addition and subtraction

### Overview

Section 4.3 of TAOCP asks how to compute with integers that do not fit in one machine word. Section 4.3.1 answers with the classical algorithms, the ones of the primary school made precise. This file covers the first two: addition and subtraction of $n$-place numbers. The text uses the radix notation of Section 4.1, in particular the grouping of digits of radix $b$ into blocks that form digits of radix $b^k$, and the MIX machine of Section 1.3.1 for the programs.

### The ideas

**A big number is an array of places.** An integer below $b^n$ is written with $n$ places, each place a digit $0,\ldots,b-1$. The radix $b$ is not 10. It is chosen so that one place fills one machine word. On a MIX with byte size 100 a word holds a value below $100^5=10^{10}$, so $b=10^{10}$ and a number of 100 decimal digits is a 10-place number.

**Three one-place operations are enough.** The machine adds two one-place numbers and gives a one-place sum with a carry. It multiplies two one-place numbers and gives a two-place product. It divides a two-place number by a one-place number, when the quotient is a one-place number, and gives a one-place remainder. The classical algorithms are loops over these three operations.

**A carry is small.** Adding two digits and a carry gives at most $(b-1)+(b-1)+1=2b-1$, so the carry out of a place is $0$ or $1$. In a subtraction the borrow is $0$ or $1$ for the same reason. Because the carry is a single bit, addition and subtraction cost a constant number of operations for each place, and the work is linear in $n$.

**The loop carries one invariant.** After the first $j$ places, the digits written so far and the carry stand for the exact sum of the low $j$ places of the inputs. This invariant proves each of the two algorithms.

### Definitions, results and proofs

**Definition C4.4.3.1.1 (an $n$-place integer, TAOCP Section 4.3.1).** Let $b\ge2$ be an integer, the radix. An $n$-place integer is a nonnegative integer $u<b^n$, written $u=(u_{n-1}\ldots u_1u_0)_b=\sum_{i=0}^{n-1}u_ib^i$ with each place $u_i$ in $\{0,\ldots,b-1\}$. The places $u_0$ and $u_{n-1}$ are the least and the most significant place. The three primitive operations on places are the sum of two places with a carry, the product of two places as a two-place number, and the quotient and remainder of a two-place number by a place when the quotient is below $b$.

Node: 4.3.1-def-multiprecision · Lean: `TAOCP.S4_3_1.val`, `TAOCP.S4_3_1.Digits`, `TAOCP.S4_3_1.val_lt`

*Explanation.* Every integer $u$ with $0\le u<b^n$ has exactly one such form, by the uniqueness of the radix expansion in Section 4.1. A leading place may be zero, so an $n$-place integer is also an $(n+1)$-place integer. The choice of $b$ does not change the number, only the grouping of its digits: if $b'=b^k$, the places of radix $b'$ are the blocks of $k$ consecutive places of radix $b$ (TAOCP eq. 4.1-(5)).

*Example.* The number $70586$ is the 5-place integer $(7,0,5,8,6)_{10}$. In radix $100$ it is the 3-place integer $(7,5,86)_{100}$, since $70586=7\cdot100^2+5\cdot100+86$. In radix $256$ it is $(1,19,186)_{256}$, since $70586=1\cdot256^2+19\cdot256+186$ and $19\cdot256=4864$, $65536+4864+186=70586$. The three forms have 5, 3 and 3 places, and the same value.

### Algorithms and programs

**Algorithm C4.4.3.1.2 (addition of nonnegative integers, TAOCP Algorithm 4.3.1A).** Input: two $n$-place integers $u=(u_{n-1}\ldots u_0)_b$ and $v=(v_{n-1}\ldots v_0)_b$. Output: the $(n+1)$-place integer $w=(w_n\ldots w_0)_b=u+v$, where $w_n\in\{0,1\}$ is the final carry.

Node: Algorithm 4.3.1A · Lean: `TAOCP.S4_3_1.addDigits`, `TAOCP.S4_3_1.addDigits_spec`

*The idea.* Add the places from the right. Keep a carry $k\in\{0,1\}$. At each place add the two digits and the carry, keep the low digit, and send the high part on as the next carry.

*The steps.*

```text
k <- 0
for j from 0 to n-1:
    s <- u[j] + v[j] + k
    w[j] <- s mod b
    k <- floor(s / b)        # k is 0 or 1
w[n] <- k
```

*A worked run.* Take $b=10$, $n=5$, $u=40718$, $v=25396$. The table lists the state after each pass.

| $j$ | $u_j$ | $v_j$ | carry in | $s$ | $w_j$ | carry out |
|---|---|---|---|---|---|---|
| 0 | 8 | 6 | 0 | 14 | 4 | 1 |
| 1 | 1 | 9 | 1 | 11 | 1 | 1 |
| 2 | 7 | 3 | 1 | 11 | 1 | 1 |
| 3 | 0 | 5 | 1 | 6 | 6 | 0 |
| 4 | 4 | 2 | 0 | 6 | 6 | 0 |

The last carry is $0$, so $w=(0,6,6,1,1,4)_{10}=66114$. Python gives $40718+25396=66114$.

*Correctness.* Write $U_j=\sum_{i<j}u_ib^i$ and the same for $V_j$ and $W_j$. The invariant at the start of the pass $j$ is

$$W_j+k\,b^j=U_j+V_j,\qquad k\in\{0,1\}.$$

For $j=0$ both sides are $0$. Assume it for $j$. In the pass, $s=u_j+v_j+k\le(b-1)+(b-1)+1=2b-1$. So $w_j=s\bmod b$ and the new carry $k'=\lfloor s/b\rfloor$ lies in $\{0,1\}$, and $s=w_j+k'b$. Then $W_{j+1}+k'b^{j+1}=W_j+w_jb^j+k'b^{j+1}=W_j+sb^j=W_j+(u_j+v_j+k)b^j=U_{j+1}+V_{j+1}$, using the invariant for $W_j+kb^j$. At the end $j=n$, and $w_n=k$ gives $W_n+w_nb^n=U_n+V_n=u+v$. The loop runs $n$ times, so it stops.

*Cost.* The loop makes $n$ passes, each with two additions, one division by $b$ (a comparison with $b$, since $s<2b$) and one store, so the time is linear in $n$. Let $K$ be the number of passes with carry out $1$, the last pass included. A program that sets the carry with an extra instruction pays once more for each of these $K$ passes. The last file of this chapter analyses $K$ as a random variable: its mean is $\tfrac12\bigl(n-(1-b^{-n})/(b-1)\bigr)$ for random digits.

**Program C4.4.3.1.3 (addition of nonnegative integers, TAOCP Program 4.3.1A).** The program below is the handbook's own MIX version.

Node: Program 4.3.1A · Lean: not yet stated

*Registers and memory.* The word of MIX holds a sign and five bytes. Let the byte size be $B$ and $b=B^5$. The locations $U+j$, $V+j$, $W+j$ hold $u_j$, $v_j$, $w_j$ for $0\le j<n$, and $W+n$ receives the carry. Register I1 holds $j-n$, so that the address $U+N,1$ is $U+j$. Register A holds the carry at the top of each pass, and the overflow toggle is off at the start of the loop.

```text
START  ENN1  N          I1 <- -n
       ENTA  0          A <- carry 0
       JOV   *+1        turn the overflow toggle off
LOOP   ADD   U+N,1      A <- A + u[j]
       ADD   V+N,1      A <- A + v[j]; overflow if the sum is at least b
       STA   W+N,1      w[j] <- A mod b (the toggle keeps the carry)
       ENTA  0
       JNOV  *+2        no overflow: carry stays 0
       ENTA  1          overflow: carry 1
       INC1  1          j <- j+1
       J1NZ  LOOP       repeat while j < n
       STA   W+N        w[n] <- carry
```

*Invariant at LOOP.* The register A holds the carry $k$ of the algorithm, $0$ or $1$, and I1 equals $j-n$. The two `ADD` instructions compute $k+u_j+v_j$. Since $k+u_j+v_j\le2b-1$ at most one of the two sums leaves the range $0,\ldots,b-1$, so the toggle is set at most once and it is set exactly when $k+u_j+v_j\ge b$. The value left in A is then $s\bmod b$, which is the digit to store.

*Running time.* Two `ADD`, one `STA`, one `ENTA`, `JNOV`, `INC1` and `J1NZ` take $2+2+2+1+1+1+1=10$ cycles. The extra `ENTA 1` costs 1 cycle and runs $K$ times, where $K$ counts the passes with a carry out. The set-up (`ENN1`, `ENTA`, `JOV`) costs 3 and the last `STA` costs 2. So the time is

$$T=10n+K+5\ \text{cycles}.$$

*Check.* Run on a MIX with byte size 100, so $b=10^{10}$, and all other memory zero. Take $n=3$, $u=(9999999999,9999999999,7)$ and $v=(1,0,3)$ as $(u_0,u_1,u_2)$. Then the output is $w=(0,0,11,0)$, there are $K=2$ carries, and the simulator reports $T=37=10\cdot3+2+5$. In general a simulator run on 300 random inputs with $n\le6$, including digits $0$ and $b-1$, gave the sum of the inputs in each case and the time $10n+K+5$ each time.

**Algorithm C4.4.3.1.4 (subtraction of nonnegative integers, TAOCP Algorithm 4.3.1S).** Input: two $n$-place integers $u\ge v$. Output: the $n$-place integer $w=u-v$.

Node: Algorithm 4.3.1S · Lean: `TAOCP.S4_3_1.subDigits`, `TAOCP.S4_3_1.subDigits_spec`

*The idea.* Subtract from the right with a borrow $k\in\{-1,0\}$. When a place gives a negative value, add $b$ and pass a borrow of $-1$ to the next place.

*The steps.*

```text
k <- 0
for j from 0 to n-1:
    s <- u[j] - v[j] + k
    w[j] <- s mod b          # the mod of a negative s is in 0..b-1
    k <- floor(s / b)        # k is -1 or 0
# k = 0 at the end if and only if u >= v
```

*A worked run.* Take $b=10$, $n=5$, $u=63052$, $v=24317$.

| $j$ | $u_j$ | $v_j$ | borrow in | $s$ | $w_j$ | borrow out |
|---|---|---|---|---|---|---|
| 0 | 2 | 7 | 0 | $-5$ | 5 | $-1$ |
| 1 | 5 | 1 | $-1$ | 3 | 3 | 0 |
| 2 | 0 | 3 | 0 | $-3$ | 7 | $-1$ |
| 3 | 3 | 4 | $-1$ | $-2$ | 8 | $-1$ |
| 4 | 6 | 2 | $-1$ | 3 | 3 | 0 |

The result is $w=38735=63052-24317$ and the final borrow is $0$. If the inputs are $u=3205$ and $v=4618$ (with $n=4$), the four passes give $s=-3,-2,-5,-2$, the digits $7,8,5,8$ and a borrow $-1$ at the end. The digits form $8587=10^4-(4618-3205)$, the complement of the true difference, and the final borrow $-1$ says that $v>u$.

*Correctness.* The invariant at the start of the pass $j$ is $U_j-V_j=W_j+k\,b^j$ with $k\in\{-1,0\}$. For $j=0$ it holds with $k=0$. In a pass, $-b\le s=u_j-v_j+k\le b-1$, because $u_j-v_j\ge-(b-1)$ and $k\ge-1$, and $u_j-v_j\le b-1$ with $k\le0$. So $w_j=s\bmod b$ and $k'=\lfloor s/b\rfloor\in\{-1,0\}$, with $s=w_j+k'b$, and the same calculation as for addition gives the invariant for $j+1$. At the end $u-v=W_n+kb^n$ with $0\le W_n<b^n$. The difference $u-v$ is in $[0,b^n)$ when $u\ge v$, so $k=0$. If $v>u$ the difference is negative and $k=-1$, since $W_n\ge0$ and $W_n+kb^n<0$ forces $k=-1$. This is the test that Exercise 4.3.1-12 uses to recover the absolute difference.

*Cost.* $n$ passes with one subtraction, one test of the sign and one conditional addition of $b$ for each. The time is linear in $n$ and a little more than for addition, because of the correction step on a borrow.

**Program C4.4.3.1.5 (subtraction of nonnegative integers, TAOCP Program 4.3.1S).** A MIX version with the same layout as the addition program. The constant $b-1$ is in the location WM1. MIX cannot hold $b$ in a word, so the program works with $u_j-v_j+c+(b-1)$, where $c=1-(\text{borrow})\in\{0,1\}$, and reads the overflow toggle as the test "no borrow".

Node: Program 4.3.1S · Lean: not yet stated

*Registers and memory.* The arrays $U$, $V$, $W$ are as before, and WM1 holds $b-1$. Register I1 holds $j-n$. Register A holds $c$ at the top of each pass: $c=1$ means no borrow. The toggle is off at the start.

```text
START  ENN1  N          I1 <- -n
       ENTA  1          A <- c = 1 (no borrow)
       JOV   *+1        turn the toggle off
LOOP   ADD   U+N,1      A <- c + u[j]
       SUB   V+N,1      A <- c + u[j] - v[j]
       ADD   WM1        A <- c + u[j] - v[j] + (b-1); overflow iff this is >= b
       STA   W+N,1(1:5) w[j] <- |A| (a minus zero is stored as zero)
       ENTA  1
       JOV   *+2        overflow: no borrow, c stays 1
       ENTA  0          no overflow: borrow, c <- 0
       INC1  1
       J1NZ  LOOP
```

*Invariant at LOOP.* A holds $c=1+k$ with $k\in\{-1,0\}$ the borrow of the algorithm. The value $t=c+u_j-v_j+(b-1)$ equals $u_j-v_j+k+b$, which lies in $[0,2b-1]$. If $t\ge b$ then $s=u_j-v_j+k\ge0$ and there is no borrow, and the register A holds $t-b=s$ after the wrap. If $t<b$ then $s<0$ and $A=t=s+b$. In both cases A is $s\bmod b$. The toggle can be set by the first `ADD`, which wraps to $0$ exactly when $c+u_j=b$, or by the last `ADD`. It is not set by both: after a wrap in the first `ADD` the register A holds $0$, the `SUB` gives $-v_j\ge-(b-1)$ and the last `ADD` gives $b-1-v_j\le b-1$, with no second wrap. The toggle stays on until the `JOV` reads it, and in the wrapped case $t\ge b$ also holds, so the test reads the right answer.

*Running time.* The loop body takes $2+2+2+2+1+1+1+1=12$ cycles, plus 1 cycle for each borrow (the `ENTA 0`). With $K$ borrows and the set-up of 3 cycles the time is $T=12n+K+3$.

*Check.* Byte size 100, $b=10^{10}$, WM1 holds $9999999999$, other memory zero. Take $u=(0,5,9)$ and $v=(1,9999999999,2)$ as $(u_0,u_1,u_2)$. The output is $w=(9999999999,5,6)$ with $K=2$ borrows, A holds $c=1$ at the end (no final borrow) and the simulator reports $T=41=36+2+3$. A run on 500 random pairs with $u\ge v$ gave $u-v$ and $T=12n+K+3$ each time.

### The exercises

The table of all 43 exercises of Section 4.3.1 is in the last file of this chapter. The exercises that concern the algorithms of this file are Exercise 4.3.1-2 (column addition of $m$ numbers), Exercise 4.3.1-4 (a proof of the addition algorithm by inductive assertions), Exercise 4.3.1-5 and Exercise 4.3.1-6 (addition from left to right), Exercise 4.3.1-9 (addition in a mixed radix), Exercise 4.3.1-11 (comparison of two integers) and Exercise 4.3.1-12 (the complement of the result of a subtraction that ends with a borrow).

### Lean

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has the file `TAOCP/V2/S4_3_1.lean`, in the namespace `TAOCP.S4_3_1`. A number is a list of radix-$b$ digits with the least significant digit first, and `val` gives its value, with `Digits` saying that every entry is below $b$. Algorithm A is `addDigits`, built on the carry loop `addLoop`, and `addDigits_spec` proves that it returns $n$ digits in range and a final carry of $0$ or $1$ with the right value. Algorithm S is `subDigits`, and `subDigits_spec` proves it correct when $v\le u$. The theorem `subDigits_complement` covers the fix-up after a borrow (Exercise 4.3.1-12). All theorems of the file are proved, with no `sorry`. The same file also covers multiplication, division and mixed radix, as described in the other parts of this section. The MIX programs and their running times are left out. The folders `TAOCP/Problems/S4_3_1` and `TAOCP/Solutions/S4_3_1` state and prove exercises 2, 4, 9, 11, 12, 14, 16, 17, 18, 19, 20, 21, 23 and 43. In this part the exercises that apply are 2 (column addition, `colAdd_spec`), 4 (Algorithm A is valid), 11 (comparison, `cmpDigits_spec`) and 12 (the fix-up after a borrow).

### Notes and history

Exercise 4.3.1-1 asks for a study of the early history of these procedures, and this chapter does not do it. The MIX programs here have their own layout, so their cycle counts differ from the counts of the printed programs. The signed case and the complement notations are in the last file of the chapter.
