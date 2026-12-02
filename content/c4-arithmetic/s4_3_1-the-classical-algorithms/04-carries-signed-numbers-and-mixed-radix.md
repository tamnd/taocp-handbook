---
title: Carries, signed numbers and mixed radix
follows: "4.3.1"
nodes: [4.3.1-(6), 4.3.1-(5), 4.3.1-note-signed, 4.3.1-ex-mixed-radix]
sources: [Knu97]
reads_with: []
requires: [P2, P4, C4.4.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Carries, signed numbers and mixed radix

### Overview

The loop of the addition algorithm has a data-dependent part: the instruction that sets the carry runs once for each carry. This file computes the average number of carries for random $n$-place inputs, which is what the running time $10n+K+5$ of the MIX addition needs. It also shows how signed numbers are kept in a computer word and how addition changes when the places have different radixes.

### The ideas

**The carry is a two-state chain.** Take the places $u_j,v_j$ independent and uniform on $\{0,\ldots,b-1\}$. The carry out of the place $j$ depends on the carry in and on the new pair of places. So the sequence of carries is a Markov chain on the states $0$ and $1$.

**Two numbers of pairs.** Of the $b^2$ pairs $(u_j,v_j)$, exactly $b(b-1)/2$ have $u_j+v_j\ge b$ (a carry out when the carry in is $0$), and exactly $b(b+1)/2$ have $u_j+v_j\ge b-1$ (a carry out when the carry in is $1$). So the chance of a carry out is $p_0=(b-1)/(2b)$ after a carry $0$ and $p_1=(b+1)/(2b)$ after a carry $1$.

**Complements.** A negative number is stored as $b^n-|u|$. Then the addition algorithm adds signed numbers with no change, and the carry out of the top place is dropped.

### Definitions, results and proofs

**Theorem C4.4.3.1.18 (the mean number of carries, TAOCP eq. 4.3.1-(6)).** Let $u$ and $v$ be independent uniform $n$-place integers and let $K$ be the number of places $j\in\{0,\ldots,n-1\}$ with a carry out in the addition algorithm. Then
$$\mathbb E\,K=\frac12\Bigl(n-\frac{1-b^{-n}}{b-1}\Bigr).$$

Node: 4.3.1-(6) · Lean: not yet stated

*Proof.* Let $e_j$ be the probability of a carry into the place $j$, so $e_0=0$. By the two numbers of pairs, $e_{j+1}=e_jp_1+(1-e_j)p_0=p_0+e_j(p_1-p_0)=\frac{b-1}{2b}+\frac{e_j}{b}$. The solution is $e_j=\frac12(1-b^{-j})$: it holds for $j=0$, and if it holds for $j$ then $e_{j+1}=\frac{b-1+1-b^{-j}}{2b}=\frac12(1-b^{-j-1})$. The number $K$ is the sum of the carries into the places $1,\ldots,n$, so $\mathbb EK=\sum_{j=1}^ne_j=\frac12\bigl(n-\sum_{j=1}^nb^{-j}\bigr)$, and $\sum_{j=1}^nb^{-j}=(1-b^{-n})/(b-1)$. $\square$

The book reaches the same mean through the generating function of eq. 4.3.1-(5) and partial fractions. The proof here uses the chance of a carry at each place instead.

*Example.* For $b=10$ and $n=3$ the mean is $\frac12(3-0.999/9)=1.4445$. Exact fractions agree, with $e_1=0.45$, $e_2=0.495$, $e_3=0.4995$ and sum $1.4445$. For a ten-place number in radix $10^{10}$ the mean is $5-\frac12\cdot\frac{1-10^{-100}}{10^{10}-1}$, which is $5$ up to $5\cdot10^{-11}$, so the extra `ENTA 1` of the MIX program runs for half of the places on average, and $\mathbb ET=10n+5+\mathbb EK\approx100+5+5=110$ cycles for $n=10$.

**Proposition C4.4.3.1.19 (the distribution of the carries, TAOCP eq. 4.3.1-(5)).** Let $P_n(t)=\sum_kP(K=k)t^k$. With the row vector $(1,0)$ for the start in the state $0$ and the matrix $M(t)=\begin{pmatrix}1-p_0&p_0t\\1-p_1&p_1t\end{pmatrix},\quad p_0=\frac{b-1}{2b},\ p_1=\frac{b+1}{2b}$, then $P_n(t)=(1,0)\,M(t)^n\,(1,1)^{\mathsf T}$. In particular $P(K=0)=\bigl(\frac{b+1}{2b}\bigr)^n$.

Node: 4.3.1-(5) · Lean: not yet stated

*Proof.* The entry $(s,s')$ of $M(t)$ is the chance of passing from the carry $s$ to the carry $s'$, times $t$ when $s'=1$. The product of $n$ entries along a path of carries is the chance of the path times $t^{\text{(number of 1s)}}$. Summing over all end states gives $P_n(t)$. For $K=0$ every carry is $0$, and the chance of each step is $1-p_0=(b+1)/(2b)$. $\square$

The book gives the same law through a generating function in two variables, eq. 4.3.1-(5), where one variable marks the carries and the other the number of places. The matrix form is the handbook's.

*Example.* For $b=3$ and $n=3$ the chance of no carry is $(4/6)^3=8/27=216/729$. Of the $3^6=729$ pairs of three-place base-3 numbers, the counts with $K=0,1,2,3$ carries are $216,216,189,108$ (which add up to $729$) by the matrix, and the same by direct enumeration of all pairs. For $b=10$ and $n=2$, the counts out of $10^4$ pairs are $3025,4500,2475$ for $K=0,1,2$, again from both the matrix and the enumeration.

*Variance.* The second moment from $P_n(t)$ with exact fractions gives, for $b=10$, $\operatorname{Var}K_n-\frac{11}{36}n$ equal to $-0.0648148148\ldots=-7/108$ to ten digits for $n=10,20,40$. These values agree with the exact variance of eq. 4.3.1-(7), whose linear part is $\frac n4\bigl(1+\frac2{b-1}\bigr)$ and whose constant part is $-\frac{2b+1}{4(b-1)^2}$, that is $-\frac{21}{324}=-\frac7{108}$ for $b=10$. The slope $\frac{11}{36}=\frac{b+1}{4(b-1)}$ is the variance per place of a stationary chain with carry chance $\frac12$ and correlation $1/b$ between neighbours. So for random data the number of carries is tightly grouped around $n/2$, and a typical run of the program is within about $\sqrt n$ of the mean.

### Algorithms and programs

**Radix complement (TAOCP Section 4.3.1 and Section 4.1).** An $n$-place number $x$ with $-b^n/2\le x<b^n/2$ ($b$ even) is stored as $x\bmod b^n$. The negative of $u$ is $b^n-u$, found by subtracting each place from $b-1$ and adding $1$. Addition is the unsigned addition with the carry out of the top place dropped, since $b^n\equiv0$.

Node: 4.3.1-note-signed · Lean: not yet stated

*Example.* With $b=10$, $n=4$ the number $-317$ is stored as $10^4-317=9683$. Then $4210+9683=13893$, and dropping the carry gives $3893=4210-317$. Also $317+(10^4-4210)=317+5790=6107$, and $6107=10^4-3893$ stands for $-3893=317-4210$. The sum of two numbers of the same sign overflows when the stored result has the other sign: $4210+5790=10000\to0000$ is no overflow since the signs differ, but $5000+5000$ (two negative numbers in the signed range, since $5000\ge b^n/2$) gives $0000$, a positive result.

**A sign-magnitude word.** A MIX word holds a sign and a magnitude, so the programs of this chapter work on magnitudes and keep the sign apart. The sum of two numbers of opposite signs is the difference of the magnitudes with the sign of the larger. To find the larger, the algorithm compares the two numbers place by place from the left (Exercise 4.3.1-11). A subtraction that ends with a borrow gives the complement of the true difference, and Exercise 4.3.1-12 recovers the magnitude. For the product and the quotient the sign is the exclusive-or of the two signs and the algorithms of the two earlier files run on the magnitudes.

**Mixed radix addition.** Let the place $j$ have its own radix $b_j$, with $0\le u_j,v_j<b_j$ (TAOCP Section 4.1, Exercise 4.3.1-9). The addition algorithm changes in two lines: $w_j=s\bmod b_j$ and $k=\lfloor s/b_j\rfloor$ with $s=u_j+v_j+k$. The carry is again $0$ or $1$, because $s\le2b_j-1$.

Node: 4.3.1-ex-mixed-radix · Lean: `TAOCP.S4_3_1.addMixed`, `TAOCP.S4_3_1.addMixed_spec`

*Example.* A time of day is a number with radixes $b_0=60$ (seconds), $b_1=60$ (minutes), $b_2=24$ (hours). Add $13{:}45{:}50$ and $9{:}20{:}35$. Seconds: $50+35=85=1\cdot60+25$, so $w_0=25$ and the carry is $1$. Minutes: $45+20+1=66=1\cdot60+6$, so $w_1=6$ and the carry is $1$. Hours: $13+9+1=23<24$, so $w_2=23$ and no carry out. The result is $23{:}06{:}25$. In seconds, $49550+33635=83185=23\cdot3600+6\cdot60+25$.

### The exercises

The table lists the 43 exercises of Section 4.3.1. The kind and the solution link come from the solutions chapter for Volume 2.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 4.3.1-1 | 42 |  | informal | not yet stated | X2, Exercise 4.3.1-1 |
| 4.3.1-2 | 15 |  | K5 | not yet stated | X2, Exercise 4.3.1-2 |
| 4.3.1-3 | 21 |  | K6 | not yet stated | X2, Exercise 4.3.1-3 |
| 4.3.1-4 | 21 | M | K1 | not yet stated | X2, Exercise 4.3.1-4 |
| 4.3.1-5 | 21 |  | K5 | not yet stated | X2, Exercise 4.3.1-5 |
| 4.3.1-6 | 22 | ▶ | K5 | not yet stated | X2, Exercise 4.3.1-6 |
| 4.3.1-7 | 26 | M | K7 | not yet stated | X2, Exercise 4.3.1-7 |
| 4.3.1-8 | 26 | M | K6 | not yet stated | X2, Exercise 4.3.1-8 |
| 4.3.1-9 | 21 | ▶ | K5 | not yet stated | X2, Exercise 4.3.1-9 |
| 4.3.1-10 | 18 |  | K2 | not yet stated | X2, Exercise 4.3.1-10 |
| 4.3.1-11 | 10 |  | K5 | not yet stated | X2, Exercise 4.3.1-11 |
| 4.3.1-12 | 16 |  | K5 | not yet stated | X2, Exercise 4.3.1-12 |
| 4.3.1-13 | 21 |  | K6 | not yet stated | X2, Exercise 4.3.1-13 |
| 4.3.1-14 | 22 | ▶ M | K1 | not yet stated | X2, Exercise 4.3.1-14 |
| 4.3.1-15 | 20 | M | K4 | not yet stated | X2, Exercise 4.3.1-15 |
| 4.3.1-16 | 20 | ▶ | K5 | not yet stated | X2, Exercise 4.3.1-16 |
| 4.3.1-17 | 20 | M | K1 | not yet stated | X2, Exercise 4.3.1-17 |
| 4.3.1-18 | 20 | M | K1 | not yet stated | X2, Exercise 4.3.1-18 |
| 4.3.1-19 | 21 | ▶ M | K1 | not yet stated | X2, Exercise 4.3.1-19 |
| 4.3.1-20 | 22 | M | K1 | not yet stated | X2, Exercise 4.3.1-20 |
| 4.3.1-21 | 23 | ▶ M | K1 | not yet stated | X2, Exercise 4.3.1-21 |
| 4.3.1-22 | 24 | ▶ | K3 | not yet stated | X2, Exercise 4.3.1-22 |
| 4.3.1-23 | 23 | M | K1 | not yet stated | X2, Exercise 4.3.1-23 |
| 4.3.1-24 | 20 | M | K7 | not yet stated | X2, Exercise 4.3.1-24 |
| 4.3.1-25 | 26 |  | K6 | not yet stated | X2, Exercise 4.3.1-25 |
| 4.3.1-26 | 21 |  | K6 | not yet stated | X2, Exercise 4.3.1-26 |
| 4.3.1-27 | 20 | M | K1 | not yet stated | X2, Exercise 4.3.1-27 |
| 4.3.1-28 | 30 | M | K1 | not yet stated | X2, Exercise 4.3.1-28 |
| 4.3.1-29 | 15 |  | K2 | not yet stated | X2, Exercise 4.3.1-29 |
| 4.3.1-30 | 22 | ▶ | K2 | not yet stated | X2, Exercise 4.3.1-30 |
| 4.3.1-31 | 28 |  | K5 | not yet stated | X2, Exercise 4.3.1-31 |
| 4.3.1-32 | 40 | M | K5 | not yet stated | X2, Exercise 4.3.1-32 |
| 4.3.1-33 | 40 | M | K5 | not yet stated | X2, Exercise 4.3.1-33 |
| 4.3.1-34 | 40 |  | K5 | not yet stated | X2, Exercise 4.3.1-34 |
| 4.3.1-35 | 40 |  | K5 | not yet stated | X2, Exercise 4.3.1-35 |
| 4.3.1-36 | 25 | M | K1 | not yet stated | X2, Exercise 4.3.1-36 |
| 4.3.1-37 | 20 | ▶ | K5 | not yet stated | X2, Exercise 4.3.1-37 |
| 4.3.1-38 | 35 | M | K5 | not yet stated | X2, Exercise 4.3.1-38 |
| 4.3.1-39 | 25 |  | K5 | not yet stated | X2, Exercise 4.3.1-39 |
| 4.3.1-40 | 24 | M | K7 | not yet stated | X2, Exercise 4.3.1-40 |
| 4.3.1-41 | 26 | ▶ M | K5 | not yet stated | X2, Exercise 4.3.1-41 |
| 4.3.1-42 | 35 | HM | K7 | not yet stated | X2, Exercise 4.3.1-42 |
| 4.3.1-43 | 22 | ▶ | K1 | not yet stated | X2, Exercise 4.3.1-43 |

### Lean

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has the file `TAOCP/V2/S4_3_1.lean`, in the namespace `TAOCP.S4_3_1`. The mixed radix addition is `addMixed`, with `valMixed` for the value. The theorem `addMixed_spec` proves that the loop returns digits each below its base and a final carry of $0$ or $1$, with the value of the sum. This is Exercise 4.3.1-9, stated and proved in `TAOCP/Problems/S4_3_1/Ex9.lean` and `TAOCP/Solutions/S4_3_1/Ex9.lean`. Exercises 11 and 12 on comparison and on the fix-up after a borrow are in `cmpDigits_spec` and `subDigits_complement`. The distribution and the mean of the carries (equations 4.3.1-(5) and 4.3.1-(6)) and the radix complement note are not stated in Lean. The other statements of the file are listed in Part 1 of this section.

### Notes and history

The count of carries enters the running time of the MIX addition only through the term $K$, and the next two chapters use the same loop with a carry below $b$. The table above has one line for each exercise of the section, in the order of the book.
