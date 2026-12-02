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

Section 4.3 of TAOCP asks how to compute with integers that do not fit in one machine word. The answer of Section 4.3.1 is the primary-school algorithms, made precise: work place by place from the right, and pass a carry or a borrow to the next place. This file treats addition and subtraction of $n$-place numbers, using the radix notation of Section 4.1, in particular the grouping of digits of radix $b$ into blocks that form digits of radix $b^k$, and the MIX machine of Section 1.3.1 for the programs.

### The ideas

An integer below $b^n$ is written with $n$ places, each a digit $0,\ldots,b-1$. The radix $b$ is not $10$; it is chosen so that one place fills one machine word. On a MIX with byte size $100$ a word holds a value below $100^5=10^{10}$, so $b=10^{10}$ and a number of $100$ decimal digits is a $10$-place number.

Three one-place operations are then enough for everything in the section. The machine adds two one-place numbers and gives a one-place sum with a carry; it multiplies two one-place numbers and gives a two-place product; and it divides a two-place number by a one-place number, when the quotient is a one-place number, and gives a one-place remainder. The classical algorithms are loops over these three operations.

What keeps the loops cheap is that a carry is small. Adding two digits and a carry gives at most $(b-1)+(b-1)+1=2b-1$, so the carry out of a place is $0$ or $1$, and a borrow in a subtraction is $0$ or $1$ for the same reason. A carry is a single bit, so addition and subtraction cost a constant number of operations for each place, and the work is linear in $n$.

The correctness of both algorithms rests on one invariant. After the first $j$ places, the digits written so far and the carry stand for the exact sum of the low $j$ places of the inputs.

### Definitions, results and proofs

Everything below needs a fixed meaning for "an $n$-place integer" and for the three primitives.

**Definition C4.4.3.1.1 (an $n$-place integer, TAOCP Section 4.3.1).** Let $b\ge2$ be an integer, the radix. An $n$-place integer is a nonnegative integer $u<b^n$, written $u=(u_{n-1}\ldots u_1u_0)_b=\sum_{i=0}^{n-1}u_ib^i$ with each place $u_i$ in $\{0,\ldots,b-1\}$. The places $u_0$ and $u_{n-1}$ are the least and the most significant place. The three primitive operations on places are the sum of two places with a carry, the product of two places as a two-place number, and the quotient and remainder of a two-place number by a place when the quotient is below $b$.

Node: 4.3.1-def-multiprecision · Lean: `TAOCP.S4_3_1.val`, `TAOCP.S4_3_1.Digits`, `TAOCP.S4_3_1.val_lt`

Every integer $u$ with $0\le u<b^n$ has exactly one such form, by the uniqueness of the radix expansion in Section 4.1. A leading place may be zero, so an $n$-place integer is also an $(n+1)$-place integer. The choice of $b$ changes the grouping of the digits and not the number: if $b'=b^k$, the places of radix $b'$ are the blocks of $k$ consecutive places of radix $b$ (TAOCP eq. 4.1-(5)).

The number $70586$ shows the grouping. It is the $5$-place integer $(7,0,5,8,6)_{10}$. In radix $100$ it is the $3$-place integer $(7,5,86)_{100}$, since $70586=7\cdot100^2+5\cdot100+86$. In radix $256$ it is $(1,19,186)_{256}$, since $70586=1\cdot256^2+19\cdot256+186$, with $19\cdot256=4864$ and $65536+4864+186=70586$. The three forms have $5$, $3$ and $3$ places and the same value.

### Algorithms and programs

Addition comes first, because its proof is the model for the other three algorithms.

**Algorithm C4.4.3.1.2 (addition of nonnegative integers, TAOCP Algorithm 4.3.1A).** Input: two $n$-place integers $u=(u_{n-1}\ldots u_0)_b$ and $v=(v_{n-1}\ldots v_0)_b$. Output: the $(n+1)$-place integer $w=(w_n\ldots w_0)_b=u+v$, where $w_n\in\{0,1\}$ is the final carry.

Node: Algorithm 4.3.1A · Lean: `TAOCP.S4_3_1.addDigits`, `TAOCP.S4_3_1.addDigits_spec`

Add the places from the right and keep a carry $k\in\{0,1\}$. At each place add the two digits and the carry, keep the low digit, and send the high part on as the next carry.

```text
k <- 0
for j from 0 to n-1:
    s <- u[j] + v[j] + k
    w[j] <- s mod b
    k <- floor(s / b)        # k is 0 or 1
w[n] <- k
```

Take $b=10$, $n=5$, $u=40718$ and $v=25396$. The table lists the state after each pass.

| $j$ | $u_j$ | $v_j$ | carry in | $s$ | $w_j$ | carry out |
|---|---|---|---|---|---|---|
| 0 | 8 | 6 | 0 | 14 | 4 | 1 |
| 1 | 1 | 9 | 1 | 11 | 1 | 1 |
| 2 | 7 | 3 | 1 | 11 | 1 | 1 |
| 3 | 0 | 5 | 1 | 6 | 6 | 0 |
| 4 | 4 | 2 | 0 | 6 | 6 | 0 |

The last carry is $0$, so $w=(0,6,6,1,1,4)_{10}=66114$, and indeed $40718+25396=66114$. The carries ripple through three places, which is the case that makes the invariant worth stating.

Write $U_j=\sum_{i<j}u_ib^i$ and the same for $V_j$ and $W_j$. The invariant at the start of pass $j$ is
$$W_j+k\,b^j=U_j+V_j,\qquad k\in\{0,1\}.$$
For $j=0$ both sides are $0$. Assume it for $j$. In the pass, $s=u_j+v_j+k\le(b-1)+(b-1)+1=2b-1$, so $w_j=s\bmod b$ and the new carry $k'=\lfloor s/b\rfloor$ lies in $\{0,1\}$, and $s=w_j+k'b$. Then $W_{j+1}+k'b^{j+1}=W_j+w_jb^j+k'b^{j+1}=W_j+sb^j=W_j+(u_j+v_j+k)b^j=U_{j+1}+V_{j+1}$, using the invariant for $W_j+kb^j$. At the end $j=n$, and $w_n=k$ gives $W_n+w_nb^n=U_n+V_n=u+v$. The loop runs $n$ times, so it stops.

The loop makes $n$ passes, each with two additions, one division by $b$ (a comparison with $b$, since $s<2b$) and one store, so the time is linear in $n$. Let $K$ be the number of passes with carry out $1$, the last pass included. A program that sets the carry with an extra instruction pays once more for each of these $K$ passes, and the last file of this chapter shows that for random digits the mean of $K$ is $\tfrac12\bigl(n-(1-b^{-n})/(b-1)\bigr)$.

A computer has no instruction for this loop, so the next question is how MIX does it, and what that costs in cycles.

**Program C4.4.3.1.3 (addition of nonnegative integers, TAOCP Program 4.3.1A).** A MIX program for Algorithm C4.4.3.1.2.

Node: Program 4.3.1A · Lean: not yet stated

The word of MIX holds a sign and five bytes. Let the byte size be $B$ and $b=B^5$. The locations $U+j$, $V+j$, $W+j$ hold $u_j$, $v_j$, $w_j$ for $0\le j<n$, and $W+n$ receives the carry. Register I1 holds $j-n$, so that the address $U+N,1$ is $U+j$. Register A holds the carry at the top of each pass, and the overflow toggle is off at the start of the loop.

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

At LOOP the register A holds the carry $k$ of the algorithm, $0$ or $1$, and I1 equals $j-n$. The two `ADD` instructions compute $k+u_j+v_j$. Since $k+u_j+v_j\le2b-1$, the value leaves the range $0,\ldots,b-1$ at most once along the way, so the toggle is set at most once, and it is set exactly when $k+u_j+v_j\ge b$. The value left in A is then $s\bmod b$, which is the digit to store.

The cycles add up as follows. Two `ADD`, one `STA`, one `ENTA`, `JNOV`, `INC1` and `J1NZ` take $2+2+2+1+1+1+1=10$ cycles. The extra `ENTA 1` costs $1$ cycle and runs $K$ times. The set-up (`ENN1`, `ENTA`, `JOV`) costs $3$ and the last `STA` costs $2$. So the time is
$$T=10n+K+5\ \text{cycles}.$$

A run to trace by hand uses byte size $100$, so $b=10^{10}$, with $n=3$, $u=(9999999999,9999999999,7)$ and $v=(1,0,3)$ listed as $(u_0,u_1,u_2)$. The first place gives $b$, so $w_0=0$ with a carry; the second gives $b-1+0+1=b$, so $w_1=0$ with a carry; the third gives $7+3+1=11$. The output is $w=(0,0,11,0)$ with $K=2$ and $T=10\cdot3+2+5=37$. The two carries here come from digits $b-1$, which are the inputs that test the toggle.

Subtraction has the same shape, with a borrow in place of a carry.

**Algorithm C4.4.3.1.4 (subtraction of nonnegative integers, TAOCP Algorithm 4.3.1S).** Input: two $n$-place integers $u\ge v$. Output: the $n$-place integer $w=u-v$.

Node: Algorithm 4.3.1S · Lean: `TAOCP.S4_3_1.subDigits`, `TAOCP.S4_3_1.subDigits_spec`

Subtract from the right with a borrow $k\in\{-1,0\}$. When a place gives a negative value, add $b$ to it and pass a borrow of $-1$ to the next place.

```text
k <- 0
for j from 0 to n-1:
    s <- u[j] - v[j] + k
    w[j] <- s mod b          # the mod of a negative s is in 0..b-1
    k <- floor(s / b)        # k is -1 or 0
# k = 0 at the end if and only if u >= v
```

Take $b=10$, $n=5$, $u=63052$ and $v=24317$.

| $j$ | $u_j$ | $v_j$ | borrow in | $s$ | $w_j$ | borrow out |
|---|---|---|---|---|---|---|
| 0 | 2 | 7 | 0 | $-5$ | 5 | $-1$ |
| 1 | 5 | 1 | $-1$ | 3 | 3 | 0 |
| 2 | 0 | 3 | 0 | $-3$ | 7 | $-1$ |
| 3 | 3 | 4 | $-1$ | $-2$ | 8 | $-1$ |
| 4 | 6 | 2 | $-1$ | 3 | 3 | 0 |

The result is $w=38735=63052-24317$ and the final borrow is $0$. When the hypothesis $u\ge v$ fails, the algorithm still runs, and the final borrow reports the failure. For $u=3205$ and $v=4618$ with $n=4$, the four passes give $s=-3,-2,-5,-2$, the digits $7,8,5,8$ and a borrow $-1$ at the end. The digits form $8587=10^4-(4618-3205)$, the complement of the true difference, and the final borrow $-1$ says that $v>u$.

The invariant at the start of pass $j$ is $U_j-V_j=W_j+k\,b^j$ with $k\in\{-1,0\}$. For $j=0$ it holds with $k=0$. In a pass, $-b\le s=u_j-v_j+k\le b-1$, because $u_j-v_j\ge-(b-1)$ and $k\ge-1$, and $u_j-v_j\le b-1$ with $k\le0$. So $w_j=s\bmod b$ and $k'=\lfloor s/b\rfloor\in\{-1,0\}$, with $s=w_j+k'b$, and the calculation of the addition gives the invariant for $j+1$. At the end $u-v=W_n+kb^n$ with $0\le W_n<b^n$. The difference $u-v$ lies in $[0,b^n)$ when $u\ge v$, so $k=0$. If $v>u$ the difference is negative and $k=-1$, since $W_n\ge0$ and $W_n+kb^n<0$ force $k=-1$. This is the test that Exercise 4.3.1-12 uses to recover the absolute difference.

The cost is $n$ passes with one subtraction, one test of the sign and one conditional addition of $b$ for each, so the time is linear in $n$ and a little more than for addition, because of the correction on a borrow.

**Program C4.4.3.1.5 (subtraction of nonnegative integers, TAOCP Program 4.3.1S).** A MIX version with the same layout as the addition program, with the constant $b-1$ in the location WM1.

Node: Program 4.3.1S · Lean: not yet stated

MIX cannot hold $b$ in a word, so the program works with $u_j-v_j+c+(b-1)$, where $c=1-(\text{borrow})\in\{0,1\}$, and reads the overflow toggle as the test "no borrow". The arrays $U$, $V$, $W$ are as before, and WM1 holds $b-1$. Register I1 holds $j-n$. Register A holds $c$ at the top of each pass, so $c=1$ means no borrow, and the toggle is off at the start.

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

At LOOP, A holds $c=1+k$ with $k\in\{-1,0\}$ the borrow of the algorithm. The value $t=c+u_j-v_j+(b-1)$ equals $u_j-v_j+k+b$, which lies in $[0,2b-1]$. If $t\ge b$ then $s=u_j-v_j+k\ge0$ and there is no borrow, and the register A holds $t-b=s$ after the wrap. If $t<b$ then $s<0$ and $A=t=s+b$. In both cases A is $s\bmod b$. The toggle can be set by the first `ADD`, which wraps to $0$ exactly when $c+u_j=b$, or by the last `ADD`, but not by both: after a wrap in the first `ADD` the register A holds $0$, the `SUB` gives $-v_j\ge-(b-1)$ and the last `ADD` gives $b-1-v_j\le b-1$, with no second wrap. The toggle stays on until the `JOV` reads it, and in the wrapped case $t\ge b$ also holds, so the test reads the right answer.

The loop body takes $2+2+2+2+1+1+1+1=12$ cycles, plus $1$ cycle for each borrow (the `ENTA 0`). With $K$ borrows and the set-up of $3$ cycles the time is $T=12n+K+3$.

To trace the program, take byte size $100$, $b=10^{10}$, with WM1 holding $9999999999$, and $u=(0,5,9)$, $v=(1,9999999999,2)$ listed as $(u_0,u_1,u_2)$. The first place gives $0-1<0$, so $w_0=b-1$ with a borrow. The second gives $5-(b-1)-1=5-b$, so $w_1=5$ with a borrow. The third gives $9-2-1=6$. The output is $w=(9999999999,5,6)$ with $K=2$ borrows, A holds $c=1$ at the end (no final borrow), and $T=12\cdot3+2+3=41$.

### The exercises

Exercises 4.3.1-4 and 4.3.1-11 are the place to start: the first proves the addition algorithm by inductive assertions, as the invariant above does, and the second compares two integers place by place from the left. Exercise 4.3.1-12 recovers the magnitude of a difference that ends with a borrow, and 4.3.1-2 adds $m$ numbers column by column. Exercises 4.3.1-5 and 4.3.1-6 add from left to right. Exercise 4.3.1-9 adds in a mixed radix. The table of all $43$ exercises of Section 4.3.1 is in the last file of this chapter.

### Lean

The Lean file for Section 4.3.1 models a number as a list of radix-$b$ digits with the least significant digit first, with a function for its value and a predicate saying that every entry is below $b$. For addition it proves that the carry loop returns $n$ digits in range and a final carry of $0$ or $1$ with the right value. For subtraction it proves the result correct when $v\le u$, and it proves the fix-up after a borrow (Exercise 4.3.1-12). It also proves Exercises 4.3.1-2, 4.3.1-4 and 4.3.1-11, on column addition, the validity of Algorithm C4.4.3.1.2 and comparison. The model counts digits, not cycles, so the MIX programs and their running times are outside what is proved; they rest on the arguments above. Multiplication, division and mixed radix are covered in the other files of the chapter.

### Notes and history

Exercise 4.3.1-1 asks for a study of the early history of these procedures, and no such study is attempted here. The MIX programs here have their own layout, so their cycle counts differ from the counts of the printed programs. The signed case and the complement notations are in the last file of the chapter.
