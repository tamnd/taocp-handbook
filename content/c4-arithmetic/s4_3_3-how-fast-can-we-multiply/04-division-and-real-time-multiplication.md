---
title: Division and multiplication in real time
follows: "4.3.3"
nodes: [4.3.3-alg-reciprocal, 4.3.3-thm-reciprocal, 4.3.3-thm-division-cost, 4.3.3-def-iterative-array, 4.3.3-alg-array-step, 4.3.3-thm-real-time]
sources: [Knu97]
reads_with: []
requires: [P2, P6, C4.4.3.1, C4.4.3.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Division and multiplication in real time

### Overview

This file closes Section 4.3.3. A fast product gives a fast quotient: Newton's iteration finds a reciprocal with a number of correct bits that doubles at each step, and the cost of the whole division is a constant times the cost of one product. The last topic is the opposite extreme. A line of identical finite automata, each talking to its two neighbours, produces the product bit by bit as the operand bits arrive. The file ends with the table of the nineteen exercises of the section.

### The ideas

**The reciprocal first.** To divide $u$ by $v$, find an approximation to $1/v$, multiply by $u$, and repair the last bit with one more product.

**Newton's step doubles the accuracy.** If $z$ approximates $1/v$ with error $\delta$, then $2z-vz^2$ approximates it with error $v\delta^2$. The work at each step is done with only as many bits as the accuracy needs, so the last step dominates and the total is a geometric sum.

**Real time needs unbounded hardware.** An array of automata with no memory of the operand length can give output bit $t$ at time $t+1$. Each automaton takes over the multiplication of the later digits when the earlier ones have been used.

### Definitions, results and proofs

**Theorem C4.4.3.3.22 (the accuracy of the reciprocal, TAOCP Section 4.3.3, eq. (55)).** At the start and at the end of each pass, $z\le2$ and $|z-1/v|\le2^{-2^k}$, where $k$ is the number of completed passes.

Node: 4.3.3-thm-reciprocal · Lean: not yet stated

*Proof.* The start. With $v'=(v_1v_2v_3)_2$, $z_0=\tfrac14\lfloor32/v'\rfloor$ and $\delta_0=1/v-z_0=\eta_1+\eta_2$, where $\eta_1=1/v-8/v'=(v'-8v)/(vv')$ and $\eta_2=\tfrac14(32/v'-\lfloor32/v'\rfloor)$. Since $v'=\lfloor8v\rfloor$, $v'\ge4$ and $v\ge\tfrac12$, $vv'\ge2$ and $-\tfrac12<\eta_1\le0$. Also $0\le\eta_2<\tfrac14$. So $|\delta_0|<\tfrac12$. The step. Let $\delta=1/v-z$ be the error before a pass, with $|\delta|\le2^{-2^k}$ and $z\le2$. Let $P$ be the truncation of $v$ used, so $0\le v-P<2^{-(2^{k+1}+3)}$, and let $r$ be the rounding increment, $0\le r<2^{-(2^{k+1}+1)}$. The new value is $z'=2z-Pz^2+r$. Since $z=1/v-\delta$, one has $1/v-2z+vz^2=v\delta^2$, so the new error is $\delta'=1/v-z'=v\delta^2-(v-P)z^2-r$. The first term is in $[0,\delta^2]\subseteq[0,2^{-2^{k+1}}]$ because $v<1$. The sum $(v-P)z^2+r$ is in $[0,2^{-2^{k+1}})$, because $z^2\le4$ and $4\cdot2^{-(2^{k+1}+3)}+2^{-(2^{k+1}+1)}=2^{-2^{k+1}}$. So $|\delta'|\le2^{-2^{k+1}}$. For the bound on $z'$, write $2z-Pz^2=1/P-P(z-1/P)^2\le1/P\le2$, since $P\ge\tfrac12$ (its leading bit is $v_1=1$). The number 2 is a multiple of $2^{-(2^{k+1}+1)}$, so rounding a number at most 2 up to the next such multiple gives at most 2, and $z'\le2$. At the start, $\lfloor32/v'\rfloor\le8$, so $z_0\le2$. $\square$

*Examples.* In the table of the worked run of the reciprocal algorithm, in the part Algorithms and programs, every row satisfies the bound. For $v=\tfrac12$ exactly, $1/v=2$, $t=4$ and $z_0=8/4=2$, which is exact. For $v$ close to 1 with $v_1v_2v_3=111$, $t=7$ and $z_0=\lfloor32/7\rfloor/4=4/4=1$.

*Explanation.* The two truncation errors, from $P$ and from the rounding, both push $z'$ up, while the Newton error $v\delta^2$ pushes it down. So they partly cancel, and each needs to stay below $2^{-2^{k+1}}$ only, not half of it. Rounding up keeps the cancellation, and the bound $z\le2$ survives it because 2 lies on the grid. Only the leading $2^{k+1}+3$ bits of $v$ enter pass $k$, so the cost of the pass does not depend on how many bits $v$ has.

**Theorem C4.4.3.3.23 (the cost of division, TAOCP Section 4.3.3, eq. (56) and the discussion before it).** Let $T(m)=mf(m)$ with $f$ nondecreasing be the cost of an $m$-bit product. Then $T(4n)+T(2n)+T(n)+\cdots<T(8n)$, so a reciprocal to $n$ bits costs at most $2T(8n)+O(n)$. If also $f(8n)=O(f(n))$, as for every bound of this section, this is $O(T(n))$, and so is the cost of a quotient of a $2n$-bit number by an $n$-bit number.

Node: 4.3.3-thm-division-cost · Lean: not yet stated

*Proof.* The $j$-th term is $T(4n/2^j)=(4n/2^j)f(4n/2^j)\le(4n/2^j)f(8n)$. The sum over the finitely many terms is less than $f(8n)\cdot4n\cdot2=8nf(8n)=T(8n)$. Pass $k$ runs only while $2^k<n$, and its two products have operands of $2^{k+1}+O(1)$ bits. So for large $n$ the passes cost at most $2T(4n)+2T(2n)+2T(n)+\cdots+O(n)<2T(8n)+O(n)$. For a division of $u<2^{2n}$ by $v$ with $2^{n-1}\le v<2^n$, scale $v$ by $2^{-n}$ to get a fraction in $[\tfrac12,1)$ and find its reciprocal to $2n+2$ places. Then $\hat q=u\cdot z\cdot2^{-n}$ has $|\hat q-u/v|<2^{2n}\cdot2^{-n}\cdot2^{-(2n+2)}=2^{-n-2}\le\tfrac14$. The integer quotient is therefore $\lfloor\hat q\rfloor-1$, $\lfloor\hat q\rfloor$ or $\lfloor\hat q\rfloor+1$. One product $c\cdot v$ and a comparison of $u-cv$ with $0$ and $v$ settle which. $\square$

*Example.* Divide $u=40000$ by $v=181$ with $n=8$. The reciprocal of the fraction $181/256$ to $18$ places is $z=12149299755/8589934592\approx1.4143646$ (the last row of the worked run of the reciprocal algorithm). Then $\hat q=uz/256\approx220.99448$, and $\lfloor\hat q\rfloor=220$. Check: $u-219\cdot181=361\ge181$, $u-220\cdot181=180$, and $0\le180<181$, $u-221\cdot181=-1<0$. So $q=220$ and $r=180$.

*Explanation.* The same geometric sum bounds any Newton iteration whose pass $k$ does a fixed number of products of $O(2^k)$ bits. R. P. Brent proved that $n$-bit values of $\log x$, $\exp x$ and $\arctan x$ cost $O(M(n)\log n)$ steps, where $M(n)$ is the cost of an $n$-bit product. This is cited, not proved here.

**Definition C4.4.3.3.24 (a linear iterative array).** A linear iterative array is a sequence of finite automata $M_1,M_2,M_3,\ldots$ with a common finite set of states. The automata $M_2,M_3,\ldots$ are identical: at each time step the state of $M_j$ becomes a fixed function of its own state and the states of $M_{j-1}$ and $M_{j+1}$. The first automaton $M_1$ has a rule of its own that also reads the input of that time step, and the output of the array is a function of the state of $M_1$.

Node: 4.3.3-def-iterative-array · Lean: not yet stated

*Examples.* A row of identical shift registers, each copying its left neighbour, is a linear iterative array. A counter that adds the input bit at each step is another: $M_j$ holds one bit of the count and a pending carry, and passes the carry to $M_{j+1}$ at the next step.

*Explanation.* The number of states is fixed and does not depend on the length of the operands. Only the number of automata in the array grows.

**Theorem C4.4.3.3.25 (multiplication in real time, TAOCP Section 4.3.3, eqs. (57) and (58)).** There is a linear iterative array with $2^{11}$ states, independent of $n$, such that, when given the inputs $(u_t,v_t,q_t)$ at times $t=0,1,2,\ldots$ with $u,v,q<2^n$ and zero input bits after the $n$-th, it outputs the bit $w_t$ of $w=uv+q$ at time $t+1$, for $t=0,1,\ldots,2n-1$.

Node: 4.3.3-thm-real-time · Lean: not yet stated

*Proof.* Not given here; TAOCP also gives only the construction and a sketch of why it works. The rules of the array step were simulated for 2000 random triples $(u,v,q)$ with $1\le n\le12$ bits each, with $2n+3$ automata and $2n+2$ time steps. In all cases the first $2n$ outputs were the bits of $uv+q$.

*Examples.* The worked run of the array step, in the part Algorithms and programs. Another: $u=13$, $v=11$, $q=5$ with $n=4$ gives $uv+q=148=(10010100)_2$, and the array outputs $0,0,1,0,1,0,0,1$ at times $1,\ldots,8$, which read from the right is $10010100_2$.

*Explanation.* The array wins only when the operand bits come in serially. When all $2n$ bits are there at the start, a parallel circuit of depth $O(\log n)$ finds the product faster. The array refines an earlier one of Atrubin. Exercise 4.3.3-11 asks how many automata are needed for $n$-bit inputs, and Exercise 4.3.3-15 asks about online multiplication on various automata.

### Algorithms and programs

**Algorithm C4.4.3.3.26 (the reciprocal by Newton's iteration).** Input: a binary fraction $v=(0.v_1v_2v_3\ldots)_2$ with $v_1=1$, so $\tfrac12\le v<1$, and an integer $n$. Output: a number $z$ with $|z-1/v|\le2^{-n}$.

Node: 4.3.3-alg-reciprocal · Lean: not yet stated

*The idea.* Start from a guess with a few correct bits taken from a table of the first three bits of $v$. At step $k$ the number $z$ has $2^k+1$ places after the point. Square it exactly, multiply by the leading $2^{k+1}+3$ bits of $v$ only, and form $2z$ minus the result, rounded up to $2^{k+1}+1$ places.

*The steps.*

```text
reciprocal(v, n):
    t <- v1 * 4 + v2 * 2 + v3                 # 4 <= t <= 7
    z <- floor(32 / t) / 4                    # first guess, 2 places
    k <- 0
    while 2^k < n:
        P <- leading 2^(k+1) + 3 bits of v    # a fraction
        w <- z * z                            # exact
        y <- P * w                            # exact
        z <- 2 * z - y
        z <- z rounded up to a multiple of 2^-(2^(k+1) + 1)
        k <- k + 1
    return z
```

*Invariant.* After $k$ passes, $z\le2$, $z$ is a multiple of $2^{-(2^k+1)}$, and $|z-1/v|\le2^{-2^k}$.

*Correctness.* See the theorem on the accuracy of the reciprocal in Definitions, results and proofs.

*A worked run.* Take $v=(0.10110101)_2=181/256$, so $1/v\approx1.41436$, and $n=18$. The first three bits are $101$, so $t=5$ and $z_0=\lfloor32/5\rfloor/4=6/4=3/2$, with error $1/v-z_0=0.0856$. The passes are:

| $k$ after pass | $z$ | places | $|z-1/v|$ | bound $2^{-2^k}$ |
|---|---|---|---|---|
| 0 | $3/2$ | 2 | $0.0856$ | $0.5$ |
| 1 | $3/2$ | 3 | $0.0856$ | $0.25$ |
| 2 | $23/16$ | 5 | $0.0231$ | $0.0625$ |
| 3 | $181/128$ | 9 | $0.000302$ | $0.0039$ |
| 4 | $23173/16384$ | 17 | $3.03\cdot10^{-6}$ | $1.5\cdot10^{-5}$ |
| 5 | $12149299755/8589934592$ | 33 | $6.6\cdot10^{-11}$ | $2.3\cdot10^{-10}$ |

For the pass from $k=1$ to $k=2$: $P$ is the leading $2^2+3=7$ bits of $v$, $P=(0.1011010)_2=45/64$; $z^2=9/4$; $Pz^2=405/256$; $2z-Pz^2=3-405/256=363/256\approx1.418$, which is rounded up to the next multiple of $2^{-5}=1/32$, namely $23/16=1.4375$. The loop stops when $2^k\ge n=18$, that is at $k=5$. The first pass leaves $z$ unchanged: the exact value $2z-Pz^2=93/64$ is rounded up to $3/2$.

*Cost.* Pass $k$ multiplies numbers of $O(2^k)$ bits, twice. If $T(m)$ is the cost of an $m$-bit product, the passes cost $2T(4n)+2T(2n)+2T(n)+\cdots+O(n)$ at most.

**Algorithm C4.4.3.3.27 (the transition of one automaton of the multiplier array).** A state is a record: a counter $c\in\{0,1,2,3\}$; three pairs of bits $(a_0,b_0)$, $(a_1,b_1)$, $(a,b)$; and three bits $s_2,s_1,s_0$. That is $4\cdot2^9=2^{11}$ states. All automata start with every field 0. Let $L$ denote the left neighbour and $R$ the right neighbour, at the same time. The new state of $M_j$ is as follows.

Node: 4.3.3-alg-array-step · Lean: not yet stated

*The idea.* The counter says how many pairs of operand bits the machine has already taken. It stores the first pair in slot 0, the second in slot 1 and all later pairs, one at a time, in the running pair $(a,b)$, always copied from the left neighbour. The machine adds up the products of stored bits with the pair that just arrived, and the sum bits carry into the neighbours.

*The steps.*

```text
step(own, L, R):
    c' <- min(c + 1, 3)  if c^L = 3,  else 0
    if c = 0:  (a0, b0) <- (a^L, b^L)
    if c = 1:  (a1, b1) <- (a^L, b^L)
    if c >= 2: (a,  b ) <- (a^L, b^L)
    case c of
        0:  p <- a^L * b^L
        1:  p <- a0 * b^L + a^L * b0
        2:  p <- a0 * b^L + a1 * b1 + a^L * b0
        3:  p <- a0 * b^L + a1 * b + a * b1 + a^L * b0
    (s2', s1', s0') <- binary digits of  s0^R + s1 + s2^L + p
```

The first automaton $M_1$ acts as if a left neighbour in the state $c^L=3$, $a^L=u_t$, $b^L=v_t$, $s_2^L=q_t$, all other fields 0, were present at time $t$, where $(u_t,v_t,q_t)$ are the input bits at time $t$. The output at time $t+1$ is the bit $s_0$ of $M_1$.

*Invariant.* The counter of $M_j$ stays 0 until the counter of $M_{j-1}$ is 3. Then it rises by 1 at each step up to 3, and stays there. So $M_j$ keeps the first two pairs it receives in the slots 0 and 1, and every later pair passes through $(a,b)$. Whether the output bits are right is checked by simulation (see the theorem).

*A worked run.* Take $u=5=(101)_2$, $v=6=(110)_2$, $q=3=(011)_2$, so the output must be $uv+q=33=(100001)_2$. The inputs $(u_t,v_t,q_t)$ at times $0,1,2$ are $(1,0,1)$, $(0,1,1)$, $(1,1,0)$ and zero after. The table shows for $M_1,M_2,M_3$ the pair $(c,s_0)$ after each time step, and the output is the $s_0$ of $M_1$.

| time $t+1$ | input at $t$ | $M_1$ | $M_2$ | $M_3$ |
|---|---|---|---|---|
| 1 | $(1,0,1)$ | $(1,1)$ | $(0,0)$ | $(0,0)$ |
| 2 | $(0,1,1)$ | $(2,0)$ | $(0,0)$ | $(0,0)$ |
| 3 | $(1,1,0)$ | $(3,0)$ | $(0,0)$ | $(0,0)$ |
| 4 | $(0,0,0)$ | $(3,0)$ | $(1,1)$ | $(0,0)$ |
| 5 | $(0,0,0)$ | $(3,0)$ | $(2,0)$ | $(0,0)$ |
| 6 | $(0,0,0)$ | $(3,1)$ | $(3,0)$ | $(0,0)$ |
| 7 | $(0,0,0)$ | $(3,0)$ | $(3,0)$ | $(1,0)$ |

The outputs at times $1,\ldots,6$ are $1,0,0,0,0,1$, that is $w_0,\ldots,w_5$, and $(100001)_2=33$. Each output is the low bit of a sum, with the carry kept in $s_1$ for the next step. At time 1, $M_1$ computes $u_0v_0+q_0=0+1=1$. At time 2 it computes $u_0v_1+u_1v_0+q_1=1+0+1=2$: the bit 0 and a carry 1 in $s_1$. At time 3 it computes $u_0v_2+u_1v_1+u_2v_0+q_2+\text{carry}=1+0+0+0+1=2$: the bit 0 and a carry 1. The counter of $M_1$ is 3 after this step, so $M_2$ starts to count at time 4, and its bit $s_0=1$ at time 4 is read by $M_1$ at the next step.

*Cost.* One transition is a constant number of operations, so the array runs in $2n$ time steps with a number of automata that grows with $n$, and outputs the $2n$ bits of the product in the first $2n$ steps after the first input, one per step.

The reciprocal needs a multiplication routine for numbers of different sizes. A program keeps $z$ as an integer scaled by $2^{2^k+1}$. The multiplication $Pz^2$ needs the leading $2^{k+1}+3$ bits of $v$, so only the part of $v$ in use is read at each pass.

The array can be simulated in a program by two arrays of records, the old states and the new states, and a loop over the automata for each time step. The table above was produced in this way.

### The exercises

Exercise 4.3.3-11 asks how many of the automata are needed for $n$-bit numbers. Exercise 4.3.3-15 asks for the fastest online multiplication on various automata.

The exercises of the whole section are in the table. The Solution column names the solution in the volume of worked solutions. Lean is not yet stated for any of them.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 4.3.3-1 | 22 |  | K8 | not yet stated | X2, Exercise 4.3.3-1 |
| 4.3.3-2 | 22 | M | K1 | not yet stated | X2, Exercise 4.3.3-2 |
| 4.3.3-3 | 22 | M | K1 | not yet stated | X2, Exercise 4.3.3-3 |
| 4.3.3-4 | 28 | ▶ | K5 | not yet stated | X2, Exercise 4.3.3-4 |
| 4.3.3-5 | 35 | ▶ | K7 | not yet stated | X2, Exercise 4.3.3-5 |
| 4.3.3-6 | 23 | M | K1 | not yet stated | X2, Exercise 4.3.3-6 |
| 4.3.3-7 | 23 | M | K7 | not yet stated | X2, Exercise 4.3.3-7 |
| 4.3.3-8 | 20 | M | K1 | not yet stated | X2, Exercise 4.3.3-8 |
| 4.3.3-9 | 15 | M | K1 | not yet stated | X2, Exercise 4.3.3-9 |
| 4.3.3-10 | 26 | M | K1 | not yet stated | X2, Exercise 4.3.3-10 |
| 4.3.3-11 | 26 | ▶ M | K1 | not yet stated | X2, Exercise 4.3.3-11 |
| 4.3.3-12 | 41 | ▶ M | K1 | not yet stated | X2, Exercise 4.3.3-12 |
| 4.3.3-13 | 25 | M | K1 | not yet stated | X2, Exercise 4.3.3-13 |
| 4.3.3-14 | 42 | M | K6 | not yet stated | X2, Exercise 4.3.3-14 |
| 4.3.3-15 | 49 | M | K9 | not yet stated | X2, Exercise 4.3.3-15 |
| 4.3.3-16 | 25 | ▶ | K1 | not yet stated | X2, Exercise 4.3.3-16 |
| 4.3.3-17 | 26 | M | K1 | not yet stated | X2, Exercise 4.3.3-17 |
| 4.3.3-18 | 30 | ▶ M | K1 | not yet stated | X2, Exercise 4.3.3-18 |
| 4.3.3-19 | 23 | ▶ M | K1 | not yet stated | X2, Exercise 4.3.3-19 |

### Lean

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has the file `TAOCP/V2/S4_3_3.lean`, in the namespace `TAOCP.S4_3_3`. All its theorems are proved, with no `sorry`. Nothing of this part is stated in the file: the reciprocal by Newton's iteration, the cost of division and the iterative array have no Lean name, so every Node line above says that it is not yet stated.

### Notes and history

The reciprocal iteration follows a suggestion of S. A. Cook; a similar method was used in the hardware of the IBM System/360 Model 91 (Anderson, Earle, Goldschmidt and Powers, IBM J. Res. Dev. 11, 1967). R. P. Brent extended the idea to elementary functions (JACM 23, 1976). The array of automata refines one published by A. J. Atrubin (IEEE Trans. EC-14, 1965). The pointer machine result (Exercise 4.3.3-12) is due to Schönhage, 1979.
