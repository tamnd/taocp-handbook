---
title: Evaluation of powers
follows: "4.6.3"
nodes: [4.6.3-def-addition-chain, Algorithm 4.6.3A, 4.6.3-alg-left-right, 4.6.3-thm-binary-cost, 4.6.3-alg-factor, Theorem 4.6.3A, Corollary 4.6.3A, Theorem 4.6.3B, Theorem 4.6.3C, Theorem 4.6.3D, Theorem 4.6.3E, Lemma 4.6.3P, Corollary 4.6.3E, Lemma 4.6.3K, Theorem 4.6.3H, Theorem 4.6.3F, Theorem 4.6.3G, 4.6.3-ex-table]
sources: [Knu97]
reads_with: []
requires: [P2, P6]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Evaluation of powers

### Overview

Section 4.6.3 asks how few multiplications are needed to compute $x^n$ for a known positive integer $n$ in a system that has only an associative product. The multiplications act on exponents by addition, so the question becomes a question about sequences of integers, the addition chains. The section starts with the binary method, which needs $\lambda(n)+\nu(n)-1$ products, and shows that this is not always the best: $n=15$ is the first failure. It then compares the binary method with the factor method, the $m$-ary method and the power tree, defines the shortest length $l(n)$ of an addition chain, and proves what is known about it. The exact values are known for numbers with at most four one bits, the growth is $\lambda(n)+\lambda(n)/\lambda\lambda(n)$ for almost every $n$, and the star-chain conjecture $l(n)=l^*(n)$ is false. The Scholz-Brauer conjecture on $l(2^n-1)$ is open. This chapter of C4 gives each statement with its proof where the handbook has one, runs each method by hand on numbers of its own, and checks every table by a program. The tools are the binary notation and the carry rule of Section 4.1 and 4.3.1, the Fibonacci numbers of Section 1.2.8, and the sums and estimates of P2 and P5. The section follows the polynomial arithmetic of Section 4.6.1 and 4.6.2, where powers modulo a polynomial are the main use of the binary method.

### The ideas

**A power is a sum of exponents.** The product $x^a\cdot x^b$ is $x^{a+b}$, so a program that forms $x^n$ by products is a list of exponents in which each entry is the sum of two earlier entries. The list starts with the exponent $1$ of $x$ itself. The number of products is the length of the list minus one. The task "compute $x^n$ with few products" is the task "reach $n$ from $1$ by few additions of earlier results".

**Doubling is the cheapest step.** A square $x^{2a}$ is the product of $x^a$ with itself and needs only one stored value. Writing $n$ in binary and reading the bits from the left turns each bit into a squaring, and each one bit into one extra product by $x$. For $n=45=(101101)_2$ the exponents are $1,2,4,5,10,11,22,44,45$: eight products for a number with six bits. The right-to-left scan gives the same result with one extra product, because the first product multiplies by $1$.

**The binary method is not optimal.** The exponent $45$ has the shorter route $1,2,4,8,9,18,36,45$ with seven products. This route builds $9$, doubles it twice and adds $9$. The factor method finds a seven-step route too, by $45=3\cdot 15$ and $15=3\cdot 5$: it spends $2+2+3$ products. The two ideas, to use the factors of $n$ and to build a base that is added many times, are the two sources of all short chains.

**Counting steps by type explains the lower bounds.** A step that doubles keeps the bit length growing. A step that adds a smaller number grows the value by less than a factor of two. Every step that does not raise the bit length is a small step, and the length of the chain is the bit length of $n$ minus one plus the number of small steps. A chain that is short has few small steps, and few small steps force many doublings. This is the content of the Fibonacci bound of Theorem A. It gives the exact values for $\nu(n)\le 4$ by a finite case analysis of chains with one or two small steps.

**Almost all $n$ need about $\lambda(n)+\lambda(n)/\lambda\lambda(n)$ steps.** The $2^k$-ary method needs about $(1+1/k)\lg n+2^k$ products and gives the upper bound by a choice of $k$. A counting argument shows that too few chains exist of shorter length to reach all $n$. The exact value of $l(n)$ for a single $n$ is much harder to settle, and no formula for it is known.

**Star chains are not enough.** A star chain always adds the previous entry. It is natural to guess that nothing is lost by this restriction. Hansen's theorems show the guess is wrong for large $n$ with few one bits, by a structure argument on the multiset of powers of two inside each entry. The book reports $12509$ as the smallest $n$ where the guess fails, from a computer search that this chapter does not repeat.

**A chain is a graph, and the graph has a dual.** Draw an arc from each summand to the sum. The label of each vertex is the number of paths from the source. Reverse all arcs and relabel by paths from the old sink: the length is unchanged, so every chain has a dual of the same length for the same $n$.

### Definitions, results and proofs

**Definition C4.4.6.3.1 (addition chain and its length, TAOCP eqs. 4.6.3-(1), (2) and the text after them).** An addition chain for a positive integer $n$ is a sequence of integers $1=a_0,a_1,\dots,a_r=n$ such that each $a_i$ with $i\ge1$ is a sum $a_j+a_k$ with $k\le j<i$. The number $r$ is the length of the chain. The least length of a chain for $n$ is written $l(n)$.

Node: 4.6.3-def-addition-chain · Lean: not yet stated

A chain describes a computation of $x^n$. The entry $a_i$ stands for the power $x^{a_i}$, and the step $a_i=a_j+a_k$ is the product $x^{a_j}\cdot x^{a_k}$. A chain of length $r$ is a computation with $r$ products, and every computation by products of powers of $x$ is a chain. So $l(n)$ is the least number of products that give $x^n$ by this kind of computation. The values are $l(1)=0$, $l(2)=1$, $l(3)=l(4)=2$. The entry $a_1$ is always $2$, and $a_2$ is $2$, $3$ or $4$ in a chain that has no repeated entry.

Example. The sequence $1,2,4,3,7,7,14$ is a chain for $14$ in the sense of the definition: $2=1+1$, $4=2+2$, $3=2+1$, $7=4+3$, $7=4+3$, $14=7+7$. Its length is $6$. The sorted sequence without the repeated entry is $1,2,3,4,7,14$. It is a chain again, and its length is $5$. The next lemma says that this clean-up never fails.

**Lemma C4.4.6.3.2 (ascending chains).** Every $n$ has a shortest chain with $1=a_0<a_1<\dots<a_r=n$. The handbook calls such a chain ascending and uses only ascending chains from here on.

Proof. Take any chain for $n$. Remove every entry that is larger than $n$, remove every repeated entry (keep one copy), and sort what is left. Each remaining entry $v\ne1$ was a sum $a_j+a_k$ of two entries before it in the old order. Both summands are smaller than $v$, so both are still present and both come before $v$ in the sorted list. The entry $1$ is present and first, and $n$ is present and last, because $n$ is the largest entry that was kept. The new chain is strictly ascending and has at most as many entries. $\blacksquare$

**Lemma C4.4.6.3.3 (a lower bound).** Every chain of length $r$ has $a_i\le 2^i$ for all $i$. So $l(n)\ge\lceil\lg n\rceil$, $l(2^A)=A$ and $l(2^A+2^B)=A+1$ for $A>B\ge0$.

Proof. The claim holds for $i=0$. If $a_j,a_k\le 2^{i-1}$ for all indices below $i$, then $a_i=a_j+a_k\le 2^i$. Hence $n=a_r\le 2^r$ and $r\ge\lg n$. The chain $1,2,4,\dots,2^A$ has length $A$. The chain $1,2,\dots,2^A,2^A+2^B$ has length $A+1$, so the binary upper bound of the next block meets the lower bound $\lceil\lg(2^A+2^B)\rceil=A+1$. $\blacksquare$

**Theorem C4.4.6.3.4 (cost of the binary method, TAOCP eqs. 4.6.3-(5), (10)).** For every $n\ge1$, $l(n)\le\lambda(n)+\nu(n)-1$, where $\lambda(n)=\lfloor\lg n\rfloor$ and $\nu(n)$ is the number of one bits of $n$. The left-to-right binary method computes $x^n$ with exactly $\lambda(n)+\nu(n)-1$ products.

Node: 4.6.3-thm-binary-cost · Lean: not yet stated

The two functions satisfy $\lambda(1)=0$, $\lambda(2m)=\lambda(2m+1)=\lambda(m)+1$ and $\nu(1)=1$, $\nu(2m)=\nu(m)$, $\nu(2m+1)=\nu(m)+1$. The proof builds the chain from these three rules.

Proof. Define a chain $B(n)$ by $B(1)=(1)$, $B(2m)=B(m)$ followed by $2m$, and $B(2m+1)=B(2m)$ followed by $2m+1$. The new entry $2m=m+m$ and the new entry $2m+1=2m+1$ are sums of earlier entries, so $B(n)$ is a chain for every $n$. The length $\beta(n)$ of $B(n)$ is $0$ for $n=1$, $\beta(2m)=\beta(m)+1$, and $\beta(2m+1)=\beta(m)+2$. The quantity $\lambda(n)+\nu(n)-1$ is $0$ for $n=1$, and it grows by $1+0$ from $m$ to $2m$ and by $1+1$ from $m$ to $2m+1$. So $\beta(n)=\lambda(n)+\nu(n)-1$ by induction on $n$. $\blacksquare$

Example. For $n=100=(1100100)_2$ the rules give $B(100)=1,2,3,6,12,24,25,50,100$. The length is $8=6+3-1$. By the theorem on three one bits below, the value $8$ is optimal for $100$, since $\nu(100)=3$ and $\lambda(100)=6$. For $n=45$ the binary chain has length $5+4-1=8$ but $l(45)=7$ (the chain $1,2,4,8,9,18,36,45$), so the bound can be strict.

**Definition C4.4.6.3.5 (doubling, star step, small step, star chain, TAOCP text after eq. 4.6.3-(11)).** Let $a_0<\dots<a_r$ be an ascending chain. For each step $i\ge1$ choose a representation $a_i=a_j+a_k$ with $k\le j<i$ and $j$ as large as possible. Step $i$ is a doubling if $j=k=i-1$. It is a star step if $j=i-1$. It is a small step if $\lambda(a_i)=\lambda(a_{i-1})$. A star chain is a chain in which every step is a star step. The least length of a star chain for $n$ is $l^*(n)$, and $l(n)\le l^*(n)$.

Example. Take the chain $1,2,4,5,8,10,18$. The table lists the largest $j$ for each entry and the type of each step.

| $i$ | $a_i$ | sum used | doubling | star | small |
|---|---|---|---|---|---|
| 1 | 2 | $1+1$ | yes | yes | no |
| 2 | 4 | $2+2$ | yes | yes | no |
| 3 | 5 | $4+1$ | no | yes | yes |
| 4 | 8 | $4+4$ | no | no | no |
| 5 | 10 | $8+2$ | no | yes | yes |
| 6 | 18 | $10+8$ | no | yes | no |

The chain has $d=2$ doublings, $f=4$ nondoublings and $s=2$ small steps. It is not a star chain, because step $4$ is not a star step. The entry $8$ has $\lambda=3$, so $\lambda(18)=4$ plus the two small steps is the length $6$.

**Lemma C4.4.6.3.6 (step types).** In an ascending chain: (a) the length is $r=\lambda(n)+s$, where $s$ is the number of small steps; (b) step $1$ is a doubling, a doubling is never a small step, and a step after a doubling is a star step; (c) if step $i$ is not small, then step $i+1$ is small or a star step.

Proof. (a) Since $a_{i-1}<a_i\le 2a_{i-1}$, the value $\lambda(a_i)$ is $\lambda(a_{i-1})$ or $\lambda(a_{i-1})+1$. The value $\lambda$ rises from $0$ to $\lambda(n)$ in $r$ steps, so exactly $\lambda(n)$ steps are not small. (b) A doubling has $a_i=2a_{i-1}$, so $\lambda$ rises. For the third claim let $a_i=2a_{i-1}$ and $a_{i+1}=a_j+a_k$ with $j<i$. Then $a_{i+1}\le 2a_{i-1}=a_i$, which contradicts $a_{i+1}>a_i$. So $j=i$. (c) Suppose step $i$ is not small, so $\lambda(a_i)=\lambda(a_{i-1})+1$. Suppose also that step $i+1$ is neither small nor a star step. Then $a_{i+1}=a_j+a_k$ with $j\le i-1$, so $a_{i+1}\le 2a_{i-1}<2^{\lambda(a_{i-1})+2}$. But $\lambda(a_{i+1})=\lambda(a_{i-1})+2$ forces $a_{i+1}\ge 2^{\lambda(a_{i-1})+2}$. This is a contradiction. $\blacksquare$

**Lemma C4.4.6.3.7 (the factor inequality, TAOCP eq. 4.6.3-(3)).** $l(mn)\le l(m)+l(n)$ for all positive integers $m,n$.

Proof. Let $1=a_0,\dots,a_r=m$ and $1=b_0,\dots,b_s=n$ be chains. The sequence $a_0,\dots,a_r,a_rb_1,\dots,a_rb_s$ is a chain: for $i\ge1$ the entry $a_rb_i$ is $a_rb_j+a_rb_k$ whenever $b_i=b_j+b_k$, and $a_rb_0=a_r$ is already present. Its last entry is $mn$ and its length is $r+s$. $\blacksquare$

Example. $45=3\cdot15$ gives $l(45)\le l(3)+l(15)=2+5=7$. The binary chain for $45$ has length $8$. The table of $l(n)$ in this chapter gives $l(45)=7$, so the factor chain is optimal here.

**Theorem C4.4.6.3.8 (Fibonacci bound, TAOCP Theorem 4.6.3A).** Let an ascending chain have $d$ doublings and $f=r-d$ nondoublings. Then $a_r\le 2^{d-1}F_{f+3}$.

Node: Theorem 4.6.3A · Lean: not yet stated

The numbers $F_k$ are the Fibonacci numbers $F_1=F_2=1$, $F_{k+2}=F_{k+1}+F_k$. The bound says that nondoublings grow the value only at the Fibonacci rate while a doubling gives the factor $2$.

Proof. Induction on $r$. For $r=1$ the chain is $1,2$ with $d=1$, $f=0$ and $a_1=2=2^0F_3$. For $r=2$ the chains are $1,2,3$ ($d=1,f=1$, bound $F_4=3$) and $1,2,4$ ($d=2$, $f=0$, bound $2F_3=4$), and both meet the bound. Let $r\ge3$. Step $1$ is a doubling, so $d\ge1$.

Case 1: step $r$ is a doubling. Steps $1$ and $r$ are two different doublings, so the prefix up to $a_{r-1}$ has $d-1\ge1$ doublings and $f$ nondoublings. By induction $a_{r-1}\le 2^{d-2}F_{f+3}$, so $a_r=2a_{r-1}\le 2^{d-1}F_{f+3}$.

Case 2: steps $r-1$ and $r$ are both nondoublings. A step that is not a doubling has $a_r\le a_{r-1}+a_{r-2}$, because the only larger sum $a_j+a_k$ with $j,k\le r-1$ is $2a_{r-1}$. The prefix up to $a_{r-1}$ has $d$ doublings and $f-1$ nondoublings, and the prefix up to $a_{r-2}$ has $d$ doublings and $f-2$ nondoublings. Then $a_r\le 2^{d-1}(F_{f+2}+F_{f+1})=2^{d-1}F_{f+3}$.

Case 3: step $r$ is a nondoubling and step $r-1$ is a doubling. Then $a_{r-1}=2a_{r-2}$ and $a_r\le a_{r-1}+a_{r-2}=3a_{r-2}$. The prefix up to $a_{r-2}$ has $d-1$ doublings and $f-1$ nondoublings, so $a_{r-2}\le 2^{d-2}F_{f+2}$ and $a_r\le 3\cdot2^{d-2}F_{f+2}$. The claim follows from $2F_{f+3}-3F_{f+2}=2F_{f+1}-F_{f+2}=F_{f+1}-F_f\ge0$. $\blacksquare$

The chain $1,2,\dots,2^{d-1},2^{d-1}F_3,2^{d-1}F_4,\dots,2^{d-1}F_{f+3}$ has $d$ doublings and $f$ nondoublings and meets the bound, so the bound cannot be improved. Example: $d=3$, $f=2$ gives $1,2,4,8,12,20$ and $20=2^{2}F_5=4\cdot5$. The chain $1,2,4,5,8,10,18$ of the example above has $d=2$, $f=4$ and $18\le 2\cdot F_7=26$.

**Corollary C4.4.6.3.9 (small steps and nondoublings, TAOCP Corollary 4.6.3A).** An ascending chain with $f$ nondoublings and $s$ small steps has $s\le f\le 3.271\,s$.

Node: Corollary 4.6.3A · Lean: not yet stated

Proof. A small step is not a doubling, so $s\le f$. For the other inequality, first $F_{f+3}\le 2\varphi^f$ for $f\ge0$ with $\varphi=(1+\sqrt5)/2$: it holds for $f=0$ ($2\le2$) and $f=1$ ($3\le 3.23$), and $F_{f+3}=F_{f+2}+F_{f+1}\le2\varphi^{f-1}+2\varphi^{f-2}=2\varphi^{f-2}(\varphi+1)=2\varphi^f$. Now $2^{\lambda(n)}\le n\le 2^{d-1}F_{f+3}\le 2^d\varphi^f$. By the Lemma on step types, $d+f=r=\lambda(n)+s$, so $2^d=2^{\lambda(n)+s-f}$. Taking logarithms gives $0\le s\ln2-f\ln2+f\ln\varphi=s\ln2-f\ln(2/\varphi)$. So $f\le s\ln2/\ln(2/\varphi)$, and $\ln2/\ln(2/\varphi)=3.27056\ldots<3.271$. $\blacksquare$

Check. The program enumerated all $915369$ ascending chains of length at most $9$. None violates the bound of Theorem C4.4.6.3.8, $s\le f$ or $f\le3.271s$. The largest ratio $f/s$ seen is $3$, for the chain $1,2,3,5,8$ ($f=3$, $s=1$).

**Lemma C4.4.6.3.10 (carries in a sum).** If $x,y\ge1$ and $c$ is the number of carries when $x$ and $y$ are added in binary, then $\nu(x+y)=\nu(x)+\nu(y)-c$.

Proof. Let $x_i,y_i$ be the bits, $c_i\in\{0,1\}$ the carry into position $i$ (with $c_0=0$), and $z_i$ the bit of the sum. Each position satisfies $x_i+y_i+c_i=z_i+2c_{i+1}$. Add these equations over all positions. The carries contribute $\sum c_i$ on the left and $2\sum c_{i+1}=2c$ on the right, where $c=\sum c_i$ counts all carries. So $\nu(x)+\nu(y)+c=\nu(x+y)+2c$. $\blacksquare$

Example. $45=(101101)_2$ and $27=(11011)_2$ give $72=(1001000)_2$. The numbers of one bits are $4,4,2$, so the number of carries is $4+4-2=6$. Adding the columns from the right by hand gives six carries.

**Theorem C4.4.6.3.11 (numbers with three one bits, TAOCP Theorem 4.6.3B).** $l(2^A+2^B+2^C)=A+2$ for $A>B>C\ge0$.

Node: Theorem 4.6.3B · Lean: not yet stated

The binary bound gives $l\le A+2$. The lower bound $A+2$ says that no chain has only one small step. The proof reduces to a statement about chains with exactly one small step.

Claim. Every ascending chain with exactly one small step is one of six types, and every entry of such a chain has at most two one bits. Write $P(A)$ for the doublings $1,2,\dots,2^A$.

- Type 1: $P(A)$, then $2^A+2^B$, then $C$ doublings, with $A>B\ge0$, $C\ge0$.
- Type 2: $P(A)$, then $2^A+2^B$, $2^{A+1}+2^B$, then $C$ doublings, with $A>B\ge0$, $C\ge0$.
- Type 3: $P(A)$, then $2^A+2^{A-1}$, $2^{A+1}+2^{A-1}$, $2^{A+2}$, then doublings up to $2^{A+C}$, with $A>0$, $C\ge2$.
- Type 4: $P(A)$, then $2^A+2^{A-1}$, $2^{A+1}+2^A$, $2^{A+2}$, then doublings up to $2^{A+C}$, with $A>0$, $C\ge2$.
- Type 5: $P(A)$, then $2^A+2^{A-1}$ and $C$ doublings (ending at $2^{A+C}+2^{A+C-1}$), then $2^{A+C+1}+2^{A+C-2}$, then $D$ doublings, with $A>0$, $C>0$, $D\ge0$.
- Type 6: $P(A)$, then $2^A+2^B$, then $2^{A+1}$ and doublings up to $2^{A+C}$, with $A>B\ge0$, $C\ge1$.

What the handbook proves here. The part before the small step is easy. The first small step has index $i$. Before it every step raises $\lambda$, so $\lambda(a_j)=j$, and $a_j\le 2^j$ by the lower-bound lemma, so $a_j=2^j$ for $j<i$. The small step adds a smaller power $2^B$ to $2^{i-1}$. The enumeration of all continuations is the "straightforward hand calculation" of the book. This chapter did not carry it out in print. It checked the claim by program instead: the six families, generated from the formulas, give exactly the set of all ascending chains with one small step and length at most $11$ ($742$ chains; at length at most $9$ there are $386$). The families are disjoint in this range, and no entry has more than two one bits.

From the claim the theorem follows. A chain for a number with $\nu(n)=3$ and length $A+1$ would have $\lambda(n)=A$ and exactly one small step (zero small steps give only powers of two). By the claim its last entry has at most two one bits, which is a contradiction. So $l(n)\ge A+2$, and the binary chain gives equality. $\blacksquare$ (given the claim)

Example. $74=2^6+2^3+2^1$ has $l(74)=8$, with the chain $1,2,4,8,16,32,64,72,74$ found by the search program. The binary chain has length $6+3-1=8$ too.

**Theorem C4.4.6.3.12 (numbers with four one bits, TAOCP Theorem 4.6.3C).** If $\nu(n)\ge4$ then $l(n)\ge\lambda(n)+3$, with these exceptions. Let $n=2^A+2^B+2^C+2^D$ with $A>B>C>D\ge0$. Then $l(n)=A+2$ exactly in four cases: (1) $A-B=C-D$; (2) $A-B=C-D+1$; (3) $A-B=3$ and $C-D=1$; (4) $A-B=5$ and $B-C=C-D=1$.

Node: Theorem 4.6.3C · Lean: not yet stated

If $\nu(n)=4$ then the binary method gives $l(n)\le\lambda(n)+3$, so the theorem decides every number with four one bits: $l(n)=\lambda(n)+2$ in the four cases and $\lambda(n)+3$ otherwise. It also says that every number with $\nu(n)>4$ needs at least $\lambda(n)+3$.

Examples, with $l$ from the exhaustive search of this chapter. $27=2^4+2^3+2^1+2^0$ is case (1) ($A-B=1=C-D$), and $l(27)=6=\lambda+2$. $23=2^4+2^2+2^1+2^0$ is case (2) ($A-B=2=C-D+1$), and $l(23)=6$. $39=2^5+2^2+2^1+2^0$ is case (3), and $l(39)=7$. $135=2^7+2^2+2^1+2^0$ is case (4), and $l(135)=9$. The number $29=2^4+2^3+2^2+2^0$ satisfies none of the four, and $l(29)=7=\lambda+3$.

What the handbook proves here. The structure is a minimal counterexample argument: a chain with exactly two small steps starts with one of the six types, then has one more small step, then only non-small steps. A shortest counterexample chain ends with a nondoubling star step $a_r=a_{r-1}+a_{r-k}$ with $k\ge2$. The carry lemma above gives $\nu(a_r)=\nu(a_{r-1})+\nu(a_{r-k})-c$, and the count of carries limits $\nu(a_{r-1})$ and forces the four cases. The remaining cases of the book (which use the six types and exercise 4.6.3-14) are not repeated here. The chapter checked the statement by program in two ways. First, for every chain with exactly two small steps and length at most $9$ ($12036$ chains) and at most $11$ ($41228$ chains), the last entry has $\nu\le3$ or is one of the four special forms. Second, the search values $l(n)$ for $n\le1200$ agree with the theorem (see the table of $l$ below).

**Theorem C4.4.6.3.13 (Brauer's asymptotic value, TAOCP Theorem 4.6.3D, eqs. 4.6.3-(23), (24), (25)).** $\lim_{n\to\infty}l^*(n)/\lambda(n)=\lim_{n\to\infty}l(n)/\lambda(n)=1$. More exactly, for every $k\ge1$ and every $n\ge2^k$ there is a star chain for $n$ of length at most $(1+1/k)\lg n+2^k-2$.

Node: Theorem 4.6.3D · Lean: not yet stated

The method is the $2^k$-ary method written as an addition chain. Put $m=2^k$ and write $n=d_0m^t+d_1m^{t-1}+\dots+d_t$ with $0<d_0<m$ and $0\le d_j<m$. The chain starts with $1,2,\dots,m-1$. Then it doubles $d_0$ exactly $k$ times and adds $d_1$, doubles the result $k$ times and adds $d_2$, and so on up to $d_t$. A digit $d_j=0$ saves its addition. Every addition has a summand $d_j<m$ that is in the first row. So the chain is valid and has at most $m-2+(k+1)t$ steps.

Proof of the bound. The number $n$ has $t+1$ digits in base $m$, so $m^t\le n$ and $t\le\lg n/k$. Hence $m-2+(k+1)t\le 2^k-2+(1+1/k)\lg n$. The limit follows by the choice $k=\lfloor\frac12\lg\lambda(n)\rfloor$: then $2^k\le\sqrt{\lambda(n)}$, so $l(n)\le\lambda(n)+\lambda(n)/k+\sqrt{\lambda(n)}$ and $l(n)/\lambda(n)\le1+1/k+\lambda(n)^{-1/2}\to1$. The lower bound $l(n)\ge\lceil\lg n\rceil\ge\lambda(n)$ comes from the lemma on lower bounds, and $l\le l^*$. $\blacksquare$ (for $l$)

What is checked and what is quoted. The chain is a star chain once the repeated entries are deleted. This is the book's claim. The handbook argues for it only by program: for $k=1,2,3,4$ and every $n$ with $2^k\le n<6000$, the chain of the method (repeats deleted) is a valid star chain, and its length is at most $(1+1/k)\lg n+2^k-2$. The stronger form (25), $l(n)\le\lambda(n)+\lambda(n)/\lambda\lambda(n)+O(\lambda(n)\lambda\lambda\lambda(n)/\lambda\lambda(n)^2)$ with $k=\lambda\lambda(n)-2\lambda\lambda\lambda(n)$, is quoted from the book and not reproved.

Example. Let $n=1000$. For $k=2$ ($m=4$) the base-$4$ digits are $3,3,2,2,0$, so $t=4$ and the bound $m-2+(k+1)t$ is $2+12=14$. The chain is $1,2,3,6,12,15,30,60,62,124,248,250,500,1000$ with $13$ steps, because the digit $0$ saves one addition. For $k=3$ ($m=8$) the digits are $1,7,5,0$ and the bound is $6+12=18$; the chain, after the repeated entries are deleted, has $15$ steps. The binary method gives $9+6-1=14$. The method with $k=2$ is one step better than binary here.

The bound (24) is weak for small $n$. With the best $k$ the bound $(1+1/k)\lg n+2^k-2$ is far above $\lambda+\lambda/\lambda\lambda$ at every practical size:

| $\lg n$ | best $k$ | bound $(1+1/k)\lg n+2^k-2$ | $\lambda+\lambda/\lg\lambda$ |
|---|---|---|---|
| 64 | 3 | 91.3 | 74.7 |
| 256 | 4 | 334.0 | 288.0 |
| 1024 | 6 | 1256.7 | 1126.4 |
| 4096 | 7 | 4807.1 | 4437.3 |
| $2^{20}$ | 13 | 1137425.7 | 1101004.8 |

**Lemma C4.4.6.3.14 (ministeps, TAOCP Lemma 4.6.3P and eq. 4.6.3-(27)).** Fix $\delta$ with $0<\delta<\sqrt2-1$ and define $\theta$ by $(1+\delta)^2=2^\theta$. Call step $i$ of an ascending chain a ministep if it is not a doubling and $a_i<a_j(1+\delta)^{i-j}$ for some $j<i$. If the chain has $s$ small steps and $t$ ministeps then $t\le s/(1-\theta)$.

Node: Lemma 4.6.3P · Lean: not yet stated

A ministep is a step where the chain grows slowly over a stretch that ends at it. Over such a stretch the chain loses against doubling, and the lost factor must be paid by small steps. The lemma bounds the number of slow steps by the number of small steps. It is the tool that lets the counting proof of the next theorem treat ministeps separately.

Example of the constants. The condition $\delta<\sqrt2-1=0.41421\ldots$ is exactly $\theta<1$. For $\delta=0.1$ the lemma gives $\theta=0.2750$ and $t\le1.3793\,s$. For $\delta=0.2$ it gives $\theta=0.5261$ and $t\le2.1100\,s$. For $\delta=0.3$ it gives $\theta=0.7570$ and $t\le4.1156\,s$. For $\delta=0.4$ it gives $\theta=0.9709$ and $t\le34.3096\,s$.

What the handbook proves. The book's proof covers all ministeps by non-overlapping intervals that keep the growth property (this is exercise 4.6.3-17) and then multiplies the growth factors. The handbook does not repeat it. The lemma was checked by program on all $915369$ ascending chains of length at most $9$, for $\delta=0.1,0.2,0.3,0.4$: no chain has more ministeps than $s/(1-\theta)$. The largest numbers of ministeps seen were $5,6,7,7$.

**Theorem C4.4.6.3.15 (Erdős, TAOCP Theorem 4.6.3E, eq. 4.6.3-(26)).** Let $\epsilon>0$. The number of addition chains with $\lambda(n)=m$ and length $r\le m+(1-\epsilon)m/\lambda(m)$ is less than $\alpha^m$ for some $\alpha<2$, for all large $m$.

Node: Theorem 4.6.3E · Lean: not yet stated

There are $2^m$ integers $n$ with $\lambda(n)=m$. A chain reaches one integer, so fewer than $\alpha^m$ chains of that length can reach fewer than $\alpha^m$ integers. So all but an exponentially small fraction of the $n$ with $\lambda(n)=m$ need more than $m+(1-\epsilon)m/\lambda(m)$ steps.

Proof idea, not reproduced. A chain with few small steps is described by the positions of its doublings, its ministeps and its other steps, and by the choice of the two summands at each step that is not a doubling. Corollary A and Lemma P bound the number of small steps and ministeps when the length is below the stated limit, and a count of the descriptions then gives fewer than $\alpha^m$ chains. The book leaves the final estimate to exercise 4.6.3-18. The handbook states the theorem on the book's authority and does not check it by program.

Numbers for scale. For $m=1024$ one has $\lambda(m)=10$, and the typical value $m+m/\lambda(m)$ is $1126.4$. The theorem says that, up to the factor $1-\epsilon$ on the second term, a chain shorter than this reaches only an exponentially small part of the numbers with $1024$ bits.

**Corollary C4.4.6.3.16 (almost all numbers, TAOCP Corollary 4.6.3E, eq. 4.6.3-(34)).** For almost all $n$, $l(n)=\lambda(n)+\lambda(n)/\lambda\lambda(n)+o(\lambda(n)/\lambda\lambda(n))$.

Node: Corollary 4.6.3E · Lean: not yet stated

Proof idea, not reproduced. The upper bound is (25), which holds for all $n$. The lower bound follows from Theorem E: the numbers of $n$ with $\lambda(n)=m$ that have a chain of length at most $m+(1-\epsilon)m/\lambda(m)$ is below $\alpha^m$, which is a vanishing share of the $2^m$ numbers. Letting $\epsilon$ fall slowly with $m$ gives the corollary.

**Definition C4.4.6.3.17 (the multisets of a star chain, TAOCP eqs. 4.6.3-(35) to (41)).** Let $n=2^{e_0}+\dots+2^{e_t}$ with $e_0>\dots>e_t\ge0$ and let $1=a_0<\dots<a_s=n$ be a star chain with $d$ doublings. Let $d_i$ be the number of doublings among steps $1,\dots,i$. The multisets $S_i$ of exponents are defined by $S_0=\{0\}$, $S_{i+1}=\{x+1:x\in S_i\}$ if step $i+1$ is a doubling, and $S_{i+1}=S_i\uplus S_k$ if $a_{i+1}=a_i+a_k$ with $k<i$. Then $a_i=\sum_{x\in S_i}2^x$ and $n=\sum_{x\in S_s}2^x$. Cut the multiset $S_s$, sorted by size, into pieces $M_0,\dots,M_t$ with $\sum_{x\in M_j}2^x=2^{e_j}$: $M_t$ takes the smallest elements until their sum reaches $2^{e_t}$, then $M_{t-1}$ takes the next ones, and so on. (The book proves that the cut exists; the program found it for every chain tested.) Let $m_j=|M_j|$. Put $M_{sj}=M_j$ and pass down the chain. For $i<s$ the piece $M_{ij}$ comes from $M_{(i+1)j}$ by subtracting $1$ from every element if step $i+1$ is a doubling. If step $i+1$ is $a_{i+1}=a_i+a_k$, remove from the pieces the elements of $S_k$, one by one: each element is taken from the piece with the largest $j$ that holds it.

The multiset $S_i$ records which powers of two the number $a_i$ is made of when the chain is read as a sum with no carries. A doubling shifts every power up by one. An addition joins two multisets. The pieces $M_{ij}$ follow the $t+1$ one bits of $n$ back down the chain.

Example. Take the star chain $1,2,3,6,12,24,27$ for $n=27=2^4+2^3+2^1+2^0$, so $t=3$ and $(e_0,e_1,e_2,e_3)=(4,3,1,0)$. Steps $1,3,4,5$ are doublings and step $2$ ($3=2+1$) and step $6$ ($27=24+3$) are additions, so $d=4$ and $(d_0,\dots,d_6)=(0,1,1,2,3,4,4)$. The multisets are $S_0=\{0\}$, $S_1=\{1\}$, $S_2=\{1,0\}$, $S_3=\{2,1\}$, $S_4=\{3,2\}$, $S_5=\{4,3\}$ and $S_6=S_5\uplus S_2=\{4,3,1,0\}$. The pieces are single elements, $M_0=\{4\}$, $M_1=\{3\}$, $M_2=\{1\}$, $M_3=\{0\}$, so $m_j=1$ for all $j$. Passing down:

| $i$ | $a_i$ | $d_i$ | $M_{i0}$ | $M_{i1}$ | $M_{i2}$ | $M_{i3}$ |
|---|---|---|---|---|---|---|
| 6 | 27 | 4 | {4} | {3} | {1} | {0} |
| 5 | 24 | 4 | {4} | {3} | empty | empty |
| 4 | 12 | 3 | {3} | {2} | empty | empty |
| 3 | 6 | 2 | {2} | {1} | empty | empty |
| 2 | 3 | 1 | {1} | {0} | empty | empty |
| 1 | 2 | 1 | {1} | empty | empty | empty |
| 0 | 1 | 0 | {0} | empty | empty | empty |

Step $6$ is the addition $27=24+3$, so it removes the elements of $S_2=\{1,0\}$ from the pieces $M_{62}$ and $M_{63}$. Step $2$ is $3=2+1$, so it removes $S_0=\{0\}$ from $M_{21}$.

**Lemma C4.4.6.3.18 (the position of the pieces, TAOCP eqs. 4.6.3-(39), (40) and Lemma 4.6.3K).** With the notation above, every $x\in M_{ij}$ satisfies $e_j+d_i-d\ge x>e_j+d_i-d-m_j$ (eq. (40)). Consequently, if an integer $x$ lies in both $M_{ij}$ and $M_{uv}$, then $-m_v<(e_j-e_v)-(d_u-d_i)<m_j$ (Lemma K, eq. (42)).

Node: Lemma 4.6.3K · Lean: not yet stated

Proof. First a fact on powers of two. If $m$ powers of two have the sum $2^e$ and the smallest of them is $2^x$, then $e-x\le m-1$. For $m=1$ the element is $2^e$. For $m>1$ the smallest exponent $x$ occurs an even number of times, because $2^e$ is a multiple of $2^{x+1}$. Replace two copies of $2^x$ by $2^{x+1}$. This leaves $m-1$ elements with the same sum and a smallest exponent $x'$ with $x\le x'\le x+1$. By induction $e-x'\le m-2$, so $e-x\le m-2+(x'-x)\le m-1$. Now let $x\in M_{sj}=M_j$. No element exceeds $e_j$, and the fact gives $x\ge e_j-m_j+1$. So $e_j\ge x>e_j-m_j$, which is (40) for $i=s$ because $d_s=d$. Now go down. If step $i+1$ is a doubling, the elements of $M_{ij}$ are those of $M_{(i+1)j}$ minus $1$ and $d_i=d_{i+1}-1$, so both bounds drop by $1$ together. If step $i+1$ is an addition, then $d_i=d_{i+1}$ and $M_{ij}\subseteq M_{(i+1)j}$, so the bounds stay. This proves (40). For Lemma K, take $x$ in both $M_{ij}$ and $M_{uv}$. From $x\le e_v+d_u-d$ and $x>e_j+d_i-d-m_j$ we get $(e_j-e_v)-(d_u-d_i)<m_j$. From $x\le e_j+d_i-d$ and $x>e_v+d_u-d-m_v$ we get $-m_v<(e_j-e_v)-(d_u-d_i)$. $\blacksquare$

Check. The program built the pieces by the rule of the definition for all star chains of length at most $9$ and tested (40), the property $d_i\in M_{i0}$ (eq. (41)) and Lemma K. Every chain passed, with no violation. In the example, $x=3$ lies in $M_{51}$ and $M_{61}$ and nowhere else, with $(e_1-e_1)-(d_6-d_5)=0$, inside $(-1,1)$.

**Theorem C4.4.6.3.19 (Hansen's theorem on star chains, TAOCP Theorem 4.6.3H, eq. 4.6.3-(43)).** Let $n=2^{e_0}+\dots+2^{e_t}$ with $e_0>\dots>e_t\ge0$ and $t\ge1$. Put $m=2^{\lfloor3.271(t-1)\rfloor}-t$. If $e_0>2e_1+2.271(t-1)$ and $e_{i-1}\ge e_i+2m$ for $1\le i\le t$, then $l^*(n)=e_0+t$.

Node: Theorem 4.6.3H · Lean: not yet stated

The binary chain has $e_0+t$ steps, so only the bound $l^*(n)\ge e_0+t$ is at stake. The conditions say that the one bits are far apart. The idea of the book's proof is that Lemma K then keeps the pieces $M_{ij}$ of different one bits apart, so that each low bit of $n$ must be brought in by a step of its own that is not a doubling, and a star chain with fewer than $e_0+t$ steps would not have enough such steps. The proof uses Corollary A and Lemma K together. The handbook does not reproduce it and has not checked the theorem by program.

Example. Take $x=2^{1100}+1$, $y=2^{2300}+1$ and $A=6807$. Then $n=2^{6807}+xy=2^{6807}+2^{3400}+2^{2300}+2^{1100}+1$, with $t=4$ and exponents $6807,3400,2300,1100,0$. Here $m=2^{\lfloor3.271\cdot3\rfloor}-4=2^9-4=508$, so $2m=1016$. The gaps $3407,1100,1200,1100$ are all at least $1016$, and $e_0=6807>2\cdot3400+2.271\cdot3=6806.813$. So $l^*(n)=6807+4=6811$. The next theorem gives a chain for the same $n$ with only $6810$ steps, so $l(n)<l^*(n)$.

**Theorem C4.4.6.3.20 (Hansen's product construction, TAOCP Theorem 4.6.3F, eq. 4.6.3-(47)).** If $x,y\ge1$, $\lambda(x)+\lambda(y)\le A$, then $l(2^A+xy)\le A+\nu(x)+\nu(y)-1$.

Node: Theorem 4.6.3F · Lean: not yet stated

The chain mixes the binary method for $x$ with a factor-style use of $x$ to build $xy$ from the one bits of $y$. Write $x=2^{x_1}+\dots+2^{x_u}$ and $y=2^{y_1}+\dots+2^{y_v}$ with $x_1>\dots>x_u\ge0$, $y_1>\dots>y_v\ge0$, and put $y_{v+1}=0$.

Proof. Build the chain in two stages. Stage 1: write $2^1,2^2,\dots,2^{A-y_1}$. After each power $2^{x_i}$ with $i\ge1$, $i<u$, insert the partial sum of $x$ taken from the low end, $2^{x_u}+2^{x_{u-1}}+\dots+2^{x_i}$. This needs the powers up to $2^{x_1}$ only, and $x_1\le A-y_1$ because $\lambda(x)+\lambda(y)\le A$. Each inserted partial sum is the previous partial sum plus a power of two already written, so it is a legal step. The last partial sum is $x$. Stage 1 has $(A-y_1)+(u-1)$ steps. Stage 2 has $v$ rounds. Let $c$ be the last entry of stage 1, which is $2^{A-y_1}$. In round $i$ add $x$ to $c$, then double the result $y_i-y_{i+1}$ times. Claim: after round $i$ the value is $2^{A-y_{i+1}}+x\sum_{j\le i}2^{y_j-y_{i+1}}$. For $i=1$: $(2^{A-y_1}+x)2^{y_1-y_2}=2^{A-y_2}+x2^{y_1-y_2}$. From round $i-1$ to $i$: $\bigl(2^{A-y_i}+x\sum_{j<i}2^{y_j-y_i}+x\bigr)2^{y_i-y_{i+1}}$, which is the claim because the added $x$ is the term $j=i$. After round $v$ the value is $2^A+x\sum_j2^{y_j}=2^A+xy$. Each round has $1+(y_i-y_{i+1})$ steps, so stage 2 has $v+y_1$ steps. The total is $(A-y_1)+(u-1)+v+y_1=A+\nu(x)+\nu(y)-1$. The chain is valid but may not be ascending; sorting and deleting repeats gives an ascending chain that is not longer. $\blacksquare$

Example. Take $x=5$, $y=6$, $A=6$, so $x=2^2+2^0$ and $y=2^2+2^1$. Stage 1 writes $2,4,8,16$ ($A-y_1=4$) and inserts the partial sum $5=4+1$ after $4$. Stage 2: round $1$ adds $5$ to $16$ to get $21$ and doubles once to $42$ ($y_1-y_2=1$). Round $2$ adds $5$ to get $47$ and doubles once ($y_2-y_3=1$) to $94$. The chain, sorted, is $1,2,4,5,8,16,21,42,47,94$. It has length $9=6+2+2-1$. Indeed $2^6+5\cdot6=94$. The binary method needs $\lambda(94)+\nu(94)-1=6+5-1=10$ steps. A computer check of the construction on $2000$ random triples $(x,y,A)$ gave a valid chain ending at $2^A+xy$, always of length exactly $A+\nu(x)+\nu(y)-1$.

For the number of the previous example, $x=2^{1100}+1$, $y=2^{2300}+1$, $A=6807$ satisfy $\lambda(x)+\lambda(y)=3400\le A$, so $l(n)\le6807+2+2-1=6810$. The chain built by the construction was checked by program: it is valid, ends at $n$, and has exactly $6810$ steps. Together with the previous theorem, $l(n)\le6810<6811=l^*(n)$. A star chain cannot be as short as the best chain here.

**Definition C4.4.6.3.21 (the $l^0$-chains, TAOCP text before Theorem 4.6.3G).** An $l^0$-chain is an addition chain in which some entries are marked (underlined) and each entry $a_i$ is $a_j+a_k$ where $a_j$ is the largest marked entry less than $a_i$. The least length of an $l^0$-chain for $n$ is $l^0(n)$. Every star chain is an $l^0$-chain with all entries marked, and every $l^0$-chain is a chain, so $l(n)\le l^0(n)\le l^*(n)$.

Example. The chain $1,2,4,5,8,13$ with marks on $1,2,4,8,13$ is an $l^0$-chain: $2=1+1$, $4=2+2$, $5=4+1$ (largest mark below $5$ is $4$), $8=4+4$ (largest mark below $8$ is $4$), $13=8+5$ (largest mark below $13$ is $8$). So $l^0(13)\le5$.

**Theorem C4.4.6.3.22 (Hansen, TAOCP Theorem 4.6.3G).** $l^0(2^n-1)\le n-1+l^0(n)$.

Node: Theorem 4.6.3G · Lean: not yet stated

The book proves the weaker statement (50), $l^*(2^n-1)\le n-1+l^*(n)$, by Brauer. Theorem G has the same shape with $l^0$ in place of $l^*$. Since $l\le l^0$, the conjecture (49) follows for every $n$ with $l^0(n)=l(n)$.

Proof. Let $1=a_0,\dots,a_r=n$ be an $l^0$-chain of length $l^0(n)$, and let $1=b_0<b_1<\dots<b_t=n$ be its marked entries (the last entry may be marked). Build a list of two families. Family (a): the $r+1$ numbers $2^{a_i}-1$, marked exactly when $a_i$ is marked. Family (b): the numbers $2^h(2^{b_j}-1)$ for $0\le j<t$ and $1\le h\le b_{j+1}-b_j$, all marked. Family (b) has $\sum_j(b_{j+1}-b_j)=n-1$ numbers. Sort the union in ascending order. The first entry is $1=2^{a_0}-1$ and the list has $r+n$ entries, so its length is $r+n-1=n-1+l^0(n)$. It remains to show that each entry is the sum of two earlier ones, one of them the largest marked entry below it. A number $2^h(2^{b_j}-1)$ of family (b) with $h=1$ is twice $2^{b_j}-1$, which is marked and is the largest marked entry below it. With $h>1$ it is twice the number with $h-1$ of the same family, which is marked and just below it. Now let $a_i=b_\mu+a_k$ in family (a), where $b_\mu$ is the largest marked entry below $a_i$. Then $a_k=a_i-b_\mu\le b_{\mu+1}-b_\mu$, so $2^{a_k}(2^{b_\mu}-1)=2^{a_i}-2^{a_k}$ lies in family (b). It is marked, and it is the largest marked entry below $2^{a_i}-1$. Also $2^{a_i}-1=(2^{a_i}-2^{a_k})+(2^{a_k}-1)$, and $2^{a_k}-1$ is in family (a) because $a_k$ is an earlier entry of the chain. $\blacksquare$ (the argument is the book's, with the indices written out)

Example. The $l^0$-chain of the previous example has $n=13$ and marks $b=(1,2,4,8,13)$. So $l^0(2^{13}-1)\le12+5=17$. The two families give (a) $1,3,15,31,255,8191$, and (b) $2\cdot1=2$ for $j=0$, then $2\cdot3=6$ and $4\cdot3=12$ for $j=1$ ($b_2-b_1=2$), then $2\cdot15,\dots,16\cdot15$ for $j=2$ ($b_3-b_2=4$), then $2\cdot255,\dots,32\cdot255$ for $j=3$ ($b_4-b_3=5$). Sorted, the list is $1,2,3,6,12,15,30,31,60,120,240,255,510,1020,2040,4080,8160,8191$. It has $17$ steps and the program verified that it is a valid chain for $8191$. The binary method for $8191=2^{13}-1$ needs $12+13-1=24$ steps.

**Definition C4.4.6.3.23 (the graph of a chain and its reduced form, TAOCP eqs. 4.6.3-(52), (53)).** The graph of an addition chain has a vertex for each entry $a_i$ and, for each step $a_i=a_j+a_k$ (one fixed choice of $j,k$ per step), an arc from $a_j$ to $a_i$ and an arc from $a_k$ to $a_i$. If $j=k$ the two arcs are parallel. The reduced graph is obtained by repeating two rules: delete a vertex of out-degree $0$ other than the last (a useless step), and delete a vertex $v$ of out-degree $1$ by joining each of its incoming arcs directly to the successor of $v$. Two chains are equivalent if they have the same reduced graph.

Example. Take the chain $1,2,4,6,10,20,26,52,78$. Choose $2=1+1$, $4=2+2$, $6=4+2$, $10=6+4$, $20=10+10$, $26=20+6$, $52=26+26$, $78=52+26$. Out-degrees: the vertex $20$ has one outgoing arc (to $26$) and $52$ has one (to $78$). Deleting them gives the reduced graph with vertices $1,2,4,6,10,26,78$ and arcs: $1\to2$ twice, $2\to4$ twice, $4\to6$, $2\to6$, $6\to10$, $4\to10$, $10\to26$ twice (from $20=10+10$), $6\to26$, and $26\to78$ three times (from $52=26+26$ and the direct arc). That is $14$ arcs and $7$ vertices.

**Theorem C4.4.6.3.24 (length, paths and duality, TAOCP eq. 4.6.3-(53) and the text after it).** (a) In the reduced graph every vertex except the source $1$ has in-degree at least $2$ and every vertex except the sink has out-degree at least $2$. (b) The label of each vertex equals the number of directed paths from the source to it, and the length of the chain, with useless steps removed, is (number of arcs) $-$ (number of vertices) $+1$. (c) Reverse all arcs and label each vertex by the number of directed paths from the old sink. The result is the reduced graph of a chain for the same $n$, of the same length. It is called a dual of the original chain.

The graph forgets the order of the additions inside a sum with several terms: a vertex with three incoming arcs may be computed as $(a+b)+c$, $(a+c)+b$ or $(b+c)+a$, and each choice is a different chain with the same graph.

Proof. (b) The source has label $1$ and one path. For a vertex $v=a_i$ with the fixed step $a_i=a_j+a_k$ the paths into $v$ are the paths into $a_j$ followed by one arc, and the paths into $a_k$ followed by one arc, so the number of paths is $a_j+a_k=a_i$ by induction on $i$. Deleting a vertex of out-degree $1$ with its incoming arcs joined to its successor keeps the number of paths between any two other vertices. Deleting a useless vertex keeps them too. So the labels still count the paths. For the length: a vertex with in-degree $p$ is built by $p-1$ additions, and the source has no addition. The sum of $p_v-1$ over the vertices other than the source is (arcs) $-$ (vertices) $+1$. (a) A vertex of out-degree $1$ or $0$ was deleted, except the sink, and a vertex that stays other than the source has in-degree at least $2$, because each step has two summands. (c) The reversed graph has one source (the old sink) and one sink (the old source), no cycle, and the degree conditions of (a) swapped. A topological order of it lists the vertices so that a vertex with in-degree $p$ can be expanded into $p-1$ additions. This is an addition chain. The number of paths from the new source to the new sink is the number of paths in the original graph, that is $n$. The numbers of arcs and vertices do not change, so by (b) the length is the same. $\blacksquare$

Example. In the graph above the path counts from the old sink $78$ are $78\mapsto1$, $26\mapsto3$, $10\mapsto6$, $6\mapsto9$, $4\mapsto15$, $2\mapsto39$, $1\mapsto78$. The reversed graph is a graph for $78$ again. One chain for it, with each vertex expanded in topological order, is $1,2,3,6,9,15,30,39,78$: it is a star chain of length $8$, equal to the length $14-7+1=8$ of the original. A second chain, $1,2,3,6,9,18,27,29,58$, has a reduced graph with vertices $1,2,3,9,29,58$ and $13$ arcs. Its path counts from the sink are $58\mapsto1$, $29\mapsto2$, $9\mapsto6$, $3\mapsto18$, $2\mapsto20$, $1\mapsto58$, and a dual chain is $1,2,4,6,12,18,20,40,58$, of length $13-6+1=8$.

**Definition C4.4.6.3.25 (the numbers c(r) and d(r), TAOCP text after eq. 4.6.3-(47)).** For $r\ge0$ let $c(r)$ be the smallest $n$ with $l(n)=r$ and let $d(r)$ be the number of $n$ with $l(n)=r$.

The function $l$ has no simple formula, and these two sequences are the plain record of it. This chapter computed $l(n)$ for every $n\le1200$ by the search of the section on algorithms, with the pruning rule given there. The first values of $c$ are in the table below. The values $c(r)$ for $r\le14$ all lie below $1200$, so the search finds them with certainty. The values $d(r)$ for $r\le10$ are exact too, because every $n$ with $l(n)\le10$ is at most $2^{10}=1024$ (the lemma on lower bounds).

| $r$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $c(r)$ | 2 | 3 | 5 | 7 | 11 | 19 | 29 | 47 | 71 | 127 | 191 | 379 | 607 | 1087 |
| $d(r)$ | 1 | 2 | 3 | 5 | 9 | 15 | 26 | 44 | 78 | 136 | | | | |

The ratios $c(r)/c(r-1)$ for $r=2,\dots,14$ are $1.5,1.67,1.4,1.57,1.73,1.53,1.62,1.51,1.79,1.5,1.98,1.6,1.79$. The sequence $c$ does not follow $c(r-1)+c(r-2)$ closely: $c(12)=379$ but $c(11)+c(10)=318$. Since Theorem D gives $r/\lg c(r)\to1$, the ratio of consecutive terms tends to $2$ in the long run. The value $c(15)$ is beyond the range searched here.

Check by program. For all $n\le1200$ the search gave: $l(n)=\lambda(n)+\nu(n)-1$ for every $n\le1200$ with $\nu(n)\le2$; $l(n)=\lambda(n)+2$ for all $147$ numbers with $\nu(n)=3$ (Theorem B); for the $260$ numbers with $\nu(n)=4$, $l(n)=\lambda(n)+2$ exactly in the four cases of Theorem C and never more than $\lambda(n)+3$; and $l(n)\ge\lambda(n)+3$ for all $729$ numbers with $\nu(n)\ge5$. The inequality $\nu(n)\le2^{l(n)-\lambda(n)}$, asked in exercise 4.6.3-29, holds for every $n\le1200$. The values of $l(n)-\lambda(n)$ occur $11,53,268,677,191$ times for $0,1,2,3,4$.

**Definition C4.4.6.3.26 (the formula for a table of l(n), TAOCP eq. 4.6.3-(48)).** For $n\ge2$ put $l_n=\infty$ if $n$ is prime, and $l_n=l(p)+l(n/p)$ if $p$ is the smallest prime that divides $n$. Define $\delta_n=\min(l(n-1)+1,l_n)-l(n)$. The book states that $\delta_n\in\{0,1\}$ for $2\le n\le1000$ and that the numbers with $\delta_n=1$ form a table of $105$ entries.

Example. For $n=23$: $23$ is prime, so $l_{23}=\infty$ and the minimum is $l(22)+1=7$. Since $l(23)=6$, $\delta_{23}=1$, and $23$ is the least $n$ with $\delta_n=1$. For $n=45$: $p=3$, $l_{45}=l(3)+l(15)=2+5=7=l(45)$, and $l(44)+1=8$, so $\delta_{45}=0$. This chapter computed $\delta_n$ for all $2\le n\le1000$ from its own values of $l$. The value is $0$ or $1$ every time, and it is $1$ for exactly $105$ numbers: $23, 43, 59, 77, 83, 107, 149, 163, 165, 179, 203, 211, 213, 227, 229, 233, 281, 283, 293, 311, 317, 319, 323, 347, 349, 355, 359, 367, 371, 373, 377, 381, 382, 395, 403, 413, 419, 421, 423, 429, 437, 451, 453, 455, 457, 479, 503, 509, 551, 553, 557, 561, 569, 571, 573, 581, 599, 611, 619, 623, 631, 637, 643, 645, 659, 667, 669, 677, 683, 691, 707, 709, 711, 713, 715, 717, 739, 741, 749, 759, 779, 787, 803, 809, 813, 825, 835, 837, 839, 841, 845, 849, 863, 869, 887, 893, 899, 901, 903, 905, 923, 941, 947, 955, 983$. This agrees with the numbers of the book's Table 1, read on the printed page. The check is not a proof that no larger $n$ breaks the pattern.

**What the search shows about l(n).** The function is not monotone: the first $n$ with $l(n)<l(n-1)$ are $8,12,16,20,24,30,32,\dots$ (for example $l(7)=4$ and $l(8)=3$). It is smooth in a wide range: $l(n)=13$ for every $n$ with $1125\le n\le1148$, while $l(1124)=12$ and $l(1149)=14$. It is not always true that $l(2n)=l(n)+1$: for $n=191$ one finds $l(191)=11=l(382)$. The star chain $1,2,4,5,9,14,23,46,92,184,198,382$ has $11$ steps, and it is a star chain, so $l^*(382)=11$ as well. The smallest $n$ with $l(2n)=l(n)$ is $191$ among the $n\le600$ tested here.

**The Scholz-Brauer question.** The statement (49), $l(2^n-1)\le n-1+l(n)$, is open for all $n$. It is true for $n\le10$, and in fact $l(2^n-1)=n-1+l(n)$ there, as the table shows.

| $n$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| $l(2^n-1)$ | 2 | 4 | 5 | 7 | 8 | 10 | 10 | 12 | 13 |
| $n-1+l(n)$ | 2 | 4 | 5 | 7 | 8 | 10 | 10 | 12 | 13 |

Theorem G proves $l^0(2^n-1)\le n-1+l^0(n)$. Hence (49) holds for every $n$ with $l^0(n)=l(n)$, by the chain $l(2^n-1)\le l^0(2^n-1)\le n-1+l^0(n)=n-1+l(n)$. The inequality (50) of Brauer, $l^*(2^n-1)\le n-1+l^*(n)$, is the same statement for star chains. It is exercise 4.6.3-23, and this chapter does not prove it. The smallest $n$ with $l(n)<l^0(n)$ that the book reports is $5784689$; this chapter does not repeat that search.

### Algorithms and programs

**Algorithm C4.4.6.3.27 (the right-to-left binary method, TAOCP Algorithm 4.6.3A).** Input: an element $x$ of a set with an associative product, and an integer $n\ge1$. Output: $x^n$.

Node: Algorithm 4.6.3A · Lean: not yet stated

The method reads the bits of $n$ from the low end. It keeps a running square $z=x^{2^i}$ and a partial answer $y$ that is the product of the squares at the one bits seen so far. In words: set $y$ to nothing and $z$ to $x$. While $m>0$: if $m$ is odd, replace $y$ by $y\cdot z$ (or by $z$ when $y$ is still nothing); replace $m$ by $\lfloor m/2\rfloor$; if $m>0$ replace $z$ by $z\cdot z$. Return $y$.

Invariant. Write $y_e$ and $z_e$ for the exponents of $x$ held in $y$ and $z$, with $y_e=0$ while $y$ is nothing. Before each test of $m$, $n=y_e+m\,z_e$. It holds at the start since $y_e=0$, $z_e=1$, $m=n$. If $m$ is odd the update $y_e\mapsto y_e+z_e$, $m\mapsto(m-1)/2$, $z_e\mapsto2z_e$ keeps $y_e+mz_e$ equal to $n$, because $(y_e+z_e)+\frac{m-1}2\cdot2z_e=y_e+mz_e$. If $m$ is even the update $m\mapsto m/2$, $z_e\mapsto2z_e$ keeps it. The value $m$ falls to $0$ after $\lambda(n)+1$ rounds, and then $y_e=n$.

Hand run for $n=45$:

| $m$ before | bit | $y_e$ after | $z_e$ after |
|---|---|---|---|
| 45 | 1 | 1 | 2 |
| 22 | 0 | 1 | 4 |
| 11 | 1 | 5 | 8 |
| 5 | 1 | 13 | 16 |
| 2 | 0 | 13 | 32 |
| 1 | 1 | 45 | (not formed) |

Cost. The value $z$ is squared once per round except the last, which is $\lambda(n)$ products. The partial answer is multiplied once per one bit, except the first one bit, where $y$ is assigned and no product is made. That is $\nu(n)-1$ products. The total is $\lambda(n)+\nu(n)-1$. For $n=45$: $5+4-1=8$, as the table shows: five squarings (the $z_e$ values $2,4,8,16,32$) and three products ($1\to5$, $5\to13$, $13\to45$). If $y$ starts as $1$ and the first product is made, the count is $\lambda(n)+\nu(n)=9$.

**Algorithm C4.4.6.3.28 (the left-to-right binary method, added by C4).** Input and output as above.

Node: 4.6.3-alg-left-right · Lean: not yet stated

Read the bits of $n$ from the high end. Set $y=x$. For each bit after the leading one: replace $y$ by $y\cdot y$, and if the bit is $1$ replace $y$ by $y\cdot x$. Return $y$. The extra factor $x$ is a small value, which is an advantage when $x$ is a large number and when a multiplication by a small base is cheap.

Invariant. After the bits $b_1b_2\dots b_j$ of $n$ (with $b_1=1$) have been read, $y=x^{v_j}$ with $v_j=(b_1\dots b_j)_2$. The step $v_{j+1}=2v_j+b_{j+1}$ is exactly the squaring followed by the optional product by $x$. After the last bit $v=n$. The loop has $\lambda(n)$ rounds, so it stops.

Hand run for $n=45=(101101)_2$, with the exponent of $x$ held in $y$:

| bit read | after squaring | after product by $x$ |
|---|---|---|
| 0 | 2 | 2 |
| 1 | 4 | 5 |
| 1 | 10 | 11 |
| 0 | 22 | 22 |
| 1 | 44 | 45 |

Cost. There are $\lambda(n)$ squarings and $\nu(n)-1$ products by $x$, so $\lambda(n)+\nu(n)-1$ products. For $45$ this is $5+3=8$. The two binary methods have the same cost, and the sequence of exponents differs: $1,2,4,5,10,11,22,44,45$ here, a star chain, against the exponents $1,2,4,8,16,32$ and $1,5,13,45$ of the right-to-left method.

**Algorithm C4.4.6.3.29 (the factor method, TAOCP text before Theorem 4.6.3A).** Input: $n\ge1$. Output: a number $F(n)$ of products and, by the recursion, a chain.

Node: 4.6.3-alg-factor · Lean: not yet stated

Set $F(1)=0$. If $n$ is prime, $F(n)=F(n-1)+1$: compute $x^{n-1}$ and multiply by $x$. If $n$ is not prime, let $p$ be its least prime factor and put $F(n)=F(p)+F(n/p)$: compute $y=x^p$ and then raise $y$ to the power $n/p$ by the same method. The chain of $F(n)$ steps is the chain of $p$ followed by the chain of $n/p$ with each entry multiplied by $p$.

Invariant. $F(n)\ge l(n)$ for every $n$, because the method builds a chain (by the factor inequality, $l(pq)\le l(p)+l(q)$, and the step $n-1\to n$). The recursion stops since the arguments fall.

Hand run for $n=45$:

| call | rule | value |
|---|---|---|
| $F(2)$ | prime, $F(1)+1$ | 1 |
| $F(3)$ | prime, $F(2)+1$ | 2 |
| $F(4)$ | $2\cdot2$, $F(2)+F(2)$ | 2 |
| $F(5)$ | prime, $F(4)+1$ | 3 |
| $F(15)$ | $3\cdot5$, $F(3)+F(5)$ | 5 |
| $F(45)$ | $3\cdot15$, $F(3)+F(15)$ | 7 |

The chain is the chain $1,2,3$ of $3$ followed by $3\times(1,2,4,5,10,15)$: $1,2,3,6,12,15,30,45$. It has $7$ steps. The binary methods need $8$ for $45$, so the factor method gains one product.

Cost and limit. The recursion has at most $\lambda(n)$ levels and does one prime test or one least-factor search per call. The method is not optimal. For $n=23$ the recursion gives $F(23)=F(22)+1$, $F(22)=F(2)+F(11)=1+5$ and $F(23)=7$, while $l(23)=6$ (the chain $1,2,4,5,9,18,23$ has no factor structure). Among $n\le50$ the factor method is worse than $l(n)$ exactly for $n=23,43,46,47$ (the table below).

**Algorithm C4.4.6.3.30 (the $2^k$-ary chain, TAOCP eq. 4.6.3-(4)).** Input: $n\ge2^k$ and $k\ge1$. Output: an addition chain for $n$ of length at most $2^k-2+(k+1)t$, where $t+1$ is the number of base-$2^k$ digits of $n$.

Write $n$ in base $m=2^k$ as digits $g_0g_1\dots g_t$ with $g_0\ne0$. Start the chain with $1,2,\dots,m-1$. Put $c=g_0$. For each later digit $g$: double $c$ exactly $k$ times, appending each result, and then, if $g\ne0$, replace $c$ by $c+g$ and append it. At the end $c=n$. Sort the list and delete repeats.

Invariant. Before the digit $g_j$ is read, $c=(g_0\dots g_{j-1})_m$. Doubling $k$ times multiplies by $2^k=m$, and adding $g_j<m$ gives $(g_0\dots g_j)_m$. The summand $g_j$ is in the first row, so each added entry is a sum of two earlier ones. The chain stops after $t$ digits.

Hand run for $n=1000$, $k=2$, $m=4$: the digits are $3,3,2,2,0$ since $1000=3\cdot256+3\cdot64+2\cdot16+2\cdot4+0$. The first row is $1,2,3$ and $c=3$. Digit $3$: $6,12$, then $15$. Digit $2$: $30,60$, then $62$. Digit $2$: $124,248$, then $250$. Digit $0$: $500,1000$. The chain is $1,2,3,6,12,15,30,60,62,124,248,250,500,1000$ with $13$ steps; the bound is $2+3\cdot4=14$, and the missing addition for the digit $0$ saves one. The binary method needs $9+6-1=14$. For $k=3$ the digits are $1,7,5,0$ and the chain has $15$ steps.

Cost. The first row has $m-2$ steps. Each later digit costs $k$ doublings and at most one addition. So the length is at most $m-2+(k+1)t$. It was checked by program that the chain is valid and that its length is within $(1+1/k)\lg n+2^k-2$ for $k=1,2,3,4$ and $2^k\le n<6000$.

**Algorithm C4.4.6.3.31 (the power tree, TAOCP text after eq. 4.6.3-(4)).** Input: $N$. Output: a rooted tree on $1,\dots,N$ in which the path from the root $1$ to $n$ is an addition chain for $n$.

Build the tree level by level. Level $0$ is the node $1$. To build level $k+1$: take the nodes of level $k$ from left to right. For a node $n$ with path $1=a_0,a_1,\dots,a_k=n$, take the numbers $n+a_0,n+a_1,\dots,n+a_k$ in this order. Each number that does not occur in the tree yet becomes a child of $n$, appended at the right end of level $k+1$.

Invariant. The path from $1$ to any node is a chain, because a child $n+a_i$ is the sum of its parent and an entry of the parent's path. Each integer enters the tree once, at the first level where it can be reached by this rule.

Hand run, levels $0$ to $5$:

| level | nodes, left to right |
|---|---|
| 0 | 1 |
| 1 | 2 |
| 2 | 3, 4 |
| 3 | 5, 6, 8 |
| 4 | 7, 10, 9, 12, 16 |
| 5 | 14, 11, 13, 15, 20, 18, 24, 17, 32 |

At level 3, node $3$ (path $1,2,3$) gives $4$ (already present), $5$ and $6$; node $4$ (path $1,2,4$) gives $5,6$ (present) and $8$. The path to $23$ is $1,2,3,5,10,13,23$, with $6$ steps. The level sizes are $1,1,2,3,5,9,15,26,43$ for levels $0$ to $8$.

Cost. The number of steps for $n$ is the level of $n$. The cost of building the tree is the sum, over the nodes, of the length of the path. For $n\le50$ the level of $n$ equals $l(n)$ for every $n$ (table below). The tree is not optimal for all $n$: the first failures are $77$, $154$ and $233$, where the chain from the tree is one step longer than $l$. Compared with the factor method on $1\le n\le100000$, the tree has fewer steps $88803$ times, the same number $11191$ times and more steps $6$ times. The first $n$ where the factor method is strictly better than the tree is $19879$, with $18$ steps against $19$.

**Algorithm C4.4.6.3.32 (Hansen's product chain, from the proof of Theorem 4.6.3F).** Input: $x,y\ge1$ and $A\ge\lambda(x)+\lambda(y)$. Output: a chain for $n=2^A+xy$ of length $A+\nu(x)+\nu(y)-1$.

Let $x=2^{x_1}+\dots+2^{x_u}$ with $x_1>\dots>x_u$ and $y=2^{y_1}+\dots+2^{y_v}$ with $y_1>\dots>y_v$, and $y_{v+1}=0$. First write the powers $1,2,4,\dots,2^{A-y_1}$, and after $2^{x_i}$ for $1\le i<u$ also write the number $2^{x_i}+2^{x_{i+1}}+\dots+2^{x_u}$. The last of these is $x$. Then put $c=2^{A-y_1}$, and for $i=1,\dots,v$: replace $c$ by $c+x$ and write it, then double $c$ exactly $y_i-y_{i+1}$ times and write each result. Return the sorted list.

Invariant. After round $i$, $c=2^{A-y_{i+1}}+x\sum_{j\le i}2^{y_j-y_{i+1}}$. This is proved in Theorem F. After round $v$ it is $2^A+xy$.

Hand run for $x=3$, $y=5$, $A=5$: here $x=2^1+2^0$ and $y=2^2+2^0$, so $n=32+15=47$. The powers up to $2^{A-y_1}=2^3$ are $1,2,4,8$, and after $2^{x_1}=2$ the number $2+1=3$ is written. Then $c=8$. Round $1$: $c=8+3=11$, then double $y_1-y_2=2$ times: $22,44$. Round $2$: $c=44+3=47$, and $y_2-y_3=0$ doublings. The sorted chain is $1,2,3,4,8,11,22,44,47$ with $8=5+2+2-1$ steps. The program checked it is a valid chain. The binary methods use $5+5-1=9$ steps for $47$, and $l(47)=8$, so this chain is a shortest one.

Cost. $(A-y_1)+(u-1)+\sum_i(1+y_i-y_{i+1})=A+u+v-1$.

**Algorithm C4.4.6.3.33 (the dual of a chain, from the text on the graph of a chain).** Input: an addition chain $a_0,\dots,a_r$ for $n$. Output: a chain for $n$ of the same length, with the reduced graph reversed.

Pick, for each step $a_i=a_j+a_k$, the pair with the largest $j$. Add the arcs $a_j\to a_i$ and $a_k\to a_i$. Reduce: delete a vertex of out-degree $0$ (not the last), and delete a vertex of out-degree $1$ by sending its incoming arcs to its successor. Reverse all arcs. List the vertices in a topological order of the reversed graph, that is by decreasing original label. For each vertex with incoming arcs from the vertices $u_1,\dots,u_p$ (repeated by multiplicity), write the partial sums of their new labels one after the other. The new label of a vertex is its number of paths from the old last vertex.

Invariant. The label of each vertex equals the number of paths to it from the new source. The partial sums are legal steps since each is a sum of two earlier values.

Hand run for the chain $1,2,4,6,10,20,26,52,78$. The reduced graph and its $14$ arcs are in the example of the theorem on length and duality. The new labels from the sink $78$ are $78:1$, $26:3$, $10:6$, $6:9$, $4:15$, $2:39$, $1:78$. Vertex $26$ takes $78\to26$ three times: partial sums $2$ and $3$. Vertex $10$ takes $26\to10$ twice: $6$. Vertex $6$ takes $10$ and $26$: $9$. Vertex $4$ takes $6$ and $10$: $15$. Vertex $2$ takes $4$ twice and $6$: $30$ and $39$. Vertex $1$ takes $2$ twice: $78$. The output is $1,2,3,6,9,15,30,39,78$ with $8$ steps, like the input.

Cost. One pass over the arcs after sorting, so linear in the number of arcs, which is at most $2r$.

**Algorithm C4.4.6.3.34 (an exhaustive search for $l(n)$, used for the tables of this chapter).** Input: $n$. Output: $l(n)$ and a shortest chain.

Set $r=\lambda(n)$. Search for an ascending chain $1=a_0<a_1<\dots$ of length $r$ ending in $n$: at depth $i$ with last value $a_i$, stop with failure if $i=r$ and $a_i\ne n$, or if $a_i\cdot2^{r-i}<n$; otherwise try each value $a_j+a_k$ ($k\le j\le i$) that is larger than $a_i$ and at most $n$, the largest first. If the search for $r$ fails, replace $r$ by $r+1$ and start again.

Invariant. A failed search for length $r$ proves $l(n)>r$, because the search visits every ascending chain, and the cut $a_i2^{r-i}<n$ removes only chains that cannot reach $n$ (each step at most doubles the last value). The search stops since $l(n)\le\lambda(n)+\nu(n)-1$.

Hand run for $n=7$: $\lambda(7)=2$. With $r=2$ the cut fires at the start, since $a_0\cdot2^2=4<7$. With $r=3$ the only value at depth $1$ is $2$. At depth $2$ the values are $4$ and $3$; the value $3$ is cut because $3\cdot2^1=6<7$. From $1,2,4$ the candidates at depth $3$ are $6$ and $5$ (the value $8$ exceeds $n$), and neither is $7$, so the search for $r=3$ fails and $l(7)>3$. With $r=4$ the search takes $1,2,4$, then $6$, then $6+1=7$. The chain $1,2,4,6,7$ has $4$ steps, so $l(7)=4$.

Cost. The cost grows fast with $r$ (the number of ascending chains of length $r$ has no good bound). The search gave $l(n)$ for all $n\le1200$. It reproduces the values of $l$ for $n\le50$ below. No cost formula is claimed.

**Analysis C4.4.6.3.35 (the shortest chains for $n$ up to 50, added by C4, computed by a program).** For each $n\le50$: $l(n)$ from the search above, the costs of the left-to-right binary method, of the factor method and of the power tree, and a shortest chain found by the search.

Node: 4.6.3-ex-table · Lean: not yet stated

The columns "binary", "factor" and "power tree" are $\lambda(n)+\nu(n)-1$, $F(n)$ and the level of $n$ in the tree.

| $n$ | $l(n)$ | binary | factor | power tree | a shortest chain |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 | 1 |
| 2 | 1 | 1 | 1 | 1 | 1, 2 |
| 3 | 2 | 2 | 2 | 2 | 1, 2, 3 |
| 4 | 2 | 2 | 2 | 2 | 1, 2, 4 |
| 5 | 3 | 3 | 3 | 3 | 1, 2, 4, 5 |
| 6 | 3 | 3 | 3 | 3 | 1, 2, 4, 6 |
| 7 | 4 | 4 | 4 | 4 | 1, 2, 4, 6, 7 |
| 8 | 3 | 3 | 3 | 3 | 1, 2, 4, 8 |
| 9 | 4 | 4 | 4 | 4 | 1, 2, 4, 8, 9 |
| 10 | 4 | 4 | 4 | 4 | 1, 2, 4, 8, 10 |
| 11 | 5 | 5 | 5 | 5 | 1, 2, 4, 8, 10, 11 |
| 12 | 4 | 4 | 4 | 4 | 1, 2, 4, 8, 12 |
| 13 | 5 | 5 | 5 | 5 | 1, 2, 4, 8, 12, 13 |
| 14 | 5 | 5 | 5 | 5 | 1, 2, 4, 8, 12, 14 |
| 15 | 5 | 6 | 5 | 5 | 1, 2, 4, 5, 10, 15 |
| 16 | 4 | 4 | 4 | 4 | 1, 2, 4, 8, 16 |
| 17 | 5 | 5 | 5 | 5 | 1, 2, 4, 8, 16, 17 |
| 18 | 5 | 5 | 5 | 5 | 1, 2, 4, 8, 16, 18 |
| 19 | 6 | 6 | 6 | 6 | 1, 2, 4, 8, 16, 18, 19 |
| 20 | 5 | 5 | 5 | 5 | 1, 2, 4, 8, 16, 20 |
| 21 | 6 | 6 | 6 | 6 | 1, 2, 4, 8, 16, 20, 21 |
| 22 | 6 | 6 | 6 | 6 | 1, 2, 4, 8, 16, 20, 22 |
| 23 | 6 | 7 | 7 | 6 | 1, 2, 4, 5, 9, 18, 23 |
| 24 | 5 | 5 | 5 | 5 | 1, 2, 4, 8, 16, 24 |
| 25 | 6 | 6 | 6 | 6 | 1, 2, 4, 8, 16, 24, 25 |
| 26 | 6 | 6 | 6 | 6 | 1, 2, 4, 8, 16, 24, 26 |
| 27 | 6 | 7 | 6 | 6 | 1, 2, 4, 8, 9, 18, 27 |
| 28 | 6 | 6 | 6 | 6 | 1, 2, 4, 8, 16, 24, 28 |
| 29 | 7 | 7 | 7 | 7 | 1, 2, 4, 8, 16, 24, 28, 29 |
| 30 | 6 | 7 | 6 | 6 | 1, 2, 4, 8, 10, 20, 30 |
| 31 | 7 | 8 | 7 | 7 | 1, 2, 4, 8, 10, 20, 30, 31 |
| 32 | 5 | 5 | 5 | 5 | 1, 2, 4, 8, 16, 32 |
| 33 | 6 | 6 | 6 | 6 | 1, 2, 4, 8, 16, 32, 33 |
| 34 | 6 | 6 | 6 | 6 | 1, 2, 4, 8, 16, 32, 34 |
| 35 | 7 | 7 | 7 | 7 | 1, 2, 4, 8, 16, 32, 34, 35 |
| 36 | 6 | 6 | 6 | 6 | 1, 2, 4, 8, 16, 32, 36 |
| 37 | 7 | 7 | 7 | 7 | 1, 2, 4, 8, 16, 32, 36, 37 |
| 38 | 7 | 7 | 7 | 7 | 1, 2, 4, 8, 16, 32, 36, 38 |
| 39 | 7 | 8 | 7 | 7 | 1, 2, 4, 8, 12, 13, 26, 39 |
| 40 | 6 | 6 | 6 | 6 | 1, 2, 4, 8, 16, 32, 40 |
| 41 | 7 | 7 | 7 | 7 | 1, 2, 4, 8, 16, 32, 40, 41 |
| 42 | 7 | 7 | 7 | 7 | 1, 2, 4, 8, 16, 32, 40, 42 |
| 43 | 7 | 8 | 8 | 7 | 1, 2, 4, 8, 9, 17, 34, 43 |
| 44 | 7 | 7 | 7 | 7 | 1, 2, 4, 8, 16, 32, 40, 44 |
| 45 | 7 | 8 | 7 | 7 | 1, 2, 4, 8, 9, 18, 36, 45 |
| 46 | 7 | 8 | 8 | 7 | 1, 2, 4, 8, 10, 18, 36, 46 |
| 47 | 8 | 9 | 9 | 8 | 1, 2, 4, 8, 12, 13, 26, 39, 47 |
| 48 | 6 | 6 | 6 | 6 | 1, 2, 4, 8, 16, 32, 48 |
| 49 | 7 | 7 | 7 | 7 | 1, 2, 4, 8, 16, 32, 48, 49 |
| 50 | 7 | 7 | 7 | 7 | 1, 2, 4, 8, 16, 32, 48, 50 |

What the table shows. The power tree equals $l(n)$ for every $n\le50$. The binary method is longer than $l(n)$ exactly for $n=15,23,27,30,31,39,43,45,46,47$ (ten numbers) and never shorter. The factor method is longer than $l(n)$ exactly for $n=23,43,46,47$ and never shorter. The number $15$ is the first where the binary method fails, and $23$ the first where the factor method fails.

### The exercises

The table lists the 43 exercises of Section 4.6.3. The ratings and the marks are those of the printed book. The marker "▶" is the book's mark for an exercise that is especially instructive, and "M" and "HM" mark the mathematical and the higher mathematical exercises.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 4.6.3-1 | 15 |  | K3 | not yet stated | X2, Exercise 4.6.3-1 |
| 4.6.3-2 | 24 |  | K6 | not yet stated | X2, Exercise 4.6.3-2 |
| 4.6.3-3 | 22 | ▶ | K3 | not yet stated | X2, Exercise 4.6.3-3 |
| 4.6.3-4 | 20 | M | K3 | not yet stated | X2, Exercise 4.6.3-4 |
| 4.6.3-5 | 24 | ▶ | K5 | not yet stated | X2, Exercise 4.6.3-5 |
| 4.6.3-6 | 26 | M | K1 | not yet stated | X2, Exercise 4.6.3-6 |
| 4.6.3-7 | 21 | M | K1 | not yet stated | X2, Exercise 4.6.3-7 |
| 4.6.3-8 | 21 | M | K1 | not yet stated | X2, Exercise 4.6.3-8 |
| 4.6.3-9 | 25 | ▶ | K5 | not yet stated | X2, Exercise 4.6.3-9 |
| 4.6.3-10 | 10 |  | K5 | not yet stated | X2, Exercise 4.6.3-10 |
| 4.6.3-11 | 26 | ▶ M | K3 | not yet stated | X2, Exercise 4.6.3-11 |
| 4.6.3-12 | 10 | M | K2 | not yet stated | X2, Exercise 4.6.3-12 |
| 4.6.3-13 | 21 | M | K3 | not yet stated | X2, Exercise 4.6.3-13 |
| 4.6.3-14 | 29 | M | K1 | not yet stated | X2, Exercise 4.6.3-14 |
| 4.6.3-15 | 43 | M | K8 | not yet stated | X2, Exercise 4.6.3-15 |
| 4.6.3-16 | 15 | HM | K1 | not yet stated | X2, Exercise 4.6.3-16 |
| 4.6.3-17 | 25 | M | K5 | not yet stated | X2, Exercise 4.6.3-17 |
| 4.6.3-18 | 24 | HM | K1 | not yet stated | X2, Exercise 4.6.3-18 |
| 4.6.3-19 | 23 | M | K3 | not yet stated | X2, Exercise 4.6.3-19 |
| 4.6.3-20 | 20 | M | K3 | not yet stated | X2, Exercise 4.6.3-20 |
| 4.6.3-21 | 26 | ▶ M | K3 | not yet stated | X2, Exercise 4.6.3-21 |
| 4.6.3-22 | 20 | M | K1 | not yet stated | X2, Exercise 4.6.3-22 |
| 4.6.3-23 | 20 | M | K1 | not yet stated | X2, Exercise 4.6.3-23 |
| 4.6.3-24 | 22 | ▶ M | K1 | not yet stated | X2, Exercise 4.6.3-24 |
| 4.6.3-25 | 20 |  | K5 | not yet stated | X2, Exercise 4.6.3-25 |
| 4.6.3-26 | 25 | ▶ M | K5 | not yet stated | X2, Exercise 4.6.3-26 |
| 4.6.3-27 | 23 | M | K8 | not yet stated | X2, Exercise 4.6.3-27 |
| 4.6.3-28 | 33 | HM | K1 | not yet stated | X2, Exercise 4.6.3-28 |
| 4.6.3-29 | 49 | M | K9 | not yet stated | X2, Exercise 4.6.3-29 |
| 4.6.3-30 | 20 |  | K3 | not yet stated | X2, Exercise 4.6.3-30 |
| 4.6.3-31 | 46 | M | K9 | not yet stated | X2, Exercise 4.6.3-31 |
| 4.6.3-32 | 30 | M | K1 | not yet stated | X2, Exercise 4.6.3-32 |
| 4.6.3-33 | 15 |  | K3 | not yet stated | X2, Exercise 4.6.3-33 |
| 4.6.3-34 | 23 | M | K2 | not yet stated | X2, Exercise 4.6.3-34 |
| 4.6.3-35 | 27 | M | K3 | not yet stated | X2, Exercise 4.6.3-35 |
| 4.6.3-36 | 25 | ▶ | K5 | not yet stated | X2, Exercise 4.6.3-36 |
| 4.6.3-37 | 30 | HM | K1 | not yet stated | X2, Exercise 4.6.3-37 |
| 4.6.3-38 | 47 | M | K9 | not yet stated | X2, Exercise 4.6.3-38 |
| 4.6.3-39 | 25 | ▶ M | K1 | not yet stated | X2, Exercise 4.6.3-39 |
| 4.6.3-40 | 21 | ▶ M | K1 | not yet stated | X2, Exercise 4.6.3-40 |
| 4.6.3-41 | 40 | M | K1 | not yet stated | X2, Exercise 4.6.3-41 |
| 4.6.3-42 | 22 |  | K1 | not yet stated | X2, Exercise 4.6.3-42 |
| 4.6.3-43 | 50 | M | K9 | not yet stated | X2, Exercise 4.6.3-43 |

How to work through them. Start with the exercises that run the methods of the section on a fresh input: the value of a short program fragment (1), a binary power program for a machine (2), the powers of $x^{975}$ by several methods (3), the octal method against the binary method (4), the construction of the power tree and its properties (5, 6, 7, 8), a right-to-left $m$-ary method (9) and a compact picture of the tree (10). Then do the exercises on chains: the chains with $l(a_i)=i$ for two numbers (11), the question whether the tree can be infinite (12), star chains for the four special cases of the theorem on four one bits (13), the end of the proof of that theorem (14), a program that decides when $l(n)=\lambda(n)+3$ (15), and the intervals of the lemma on ministeps and the estimate of Erdős's theorem (16, 17, 18). The block on star chains and multisets follows: counting multisets (19, 20), Hansen's inequality (21), the check that the chain of Theorem F is an $l^0$-chain (22), Brauer's inequality (23), the generalisation of Theorem G (24). Exercises 25 and 26 apply chains to the computation of $x^y$ by square roots and to Fibonacci numbers modulo $m$, and exercise 27 asks for the least $n$ that needs eight small steps. Exercises 28 to 35 take up Schönhage's lower bound, an open question of Stolarsky, addition-subtraction chains, a weighted problem of Lehmer (open), the cost of the product $a_j\cdot a_k$, counts of chains for a given reduced graph, the dual of the binary chains and equivalent chains. Exercises 36 to 41 extend the subject to several powers at once and to related chain problems: Straus monomials, Yao's bound, the asymptotics of $l(1,4,9,\dots)$, the equivalences of Olivos and a generalisation, and a vertex-cover problem. The last two exercises are Clift's counterexample to the $l^0$ property (42) and the Scholz-Brauer question itself (43, rated 50 and open). The exercises with a rating of 40 or more (15, 29, 31, 38, 41, 43) are research level. Exercises 29 (Stolarsky), 31 (Lehmer) and 43 (Scholz-Brauer) are open questions. The exercises 29, 31, 38 and 43 have the kind K9, so the solutions chapter states the state of the problem and what is known, and claims no solution.

### Lean

The project tamnd/taocp-lean has no file for Section 4.6.3, so every Lean status in this chapter is "not yet stated". Mathlib has no addition chains and no function $l(n)$, so none of the theorems of the chapter has a Mathlib statement. Mathlib has the pieces that match the first part of the section. Each name below was found by `grep` in the Mathlib source and has not been compiled by this chapter.

The right-to-left binary method exists as a definition: `npowBinRec` takes an exponent `k` and a base and runs a tail-recursive loop (`npowBinRec.go`) that keeps an accumulator and a repeated square, as the algorithm of this chapter does. The lemma `npowBinRec.go_spec` relates the loop to the plain recursion `npowRec'`, and `npowRec_eq_npowBinRec` states that the two ways of computing a power in a semigroup with a one are equal. These statements are about the value of the power, not about the number of products, so the cost $\lambda(n)+\nu(n)-1$ has no Lean statement.

The bit length and the binary digits are in `Nat.log` with `Nat.pow_log_le_self` and `Nat.lt_pow_succ_log_self`, which give $2^{\lfloor\lg n\rfloor}\le n<2^{\lfloor\lg n\rfloor+1}$ when the base is $2$ (so $\lambda(n)=$ `Nat.log 2 n`), together with `Nat.log_pow` and `Nat.log_eq_iff`. The bits of a number are `Nat.bits`, and `Nat.digits` with `Nat.ofDigits_digits` gives the digits in a base and the sum back to the number, which is what the $2^k$-ary method uses. The Fibonacci numbers of Theorem A are `Nat.fib`, with `Nat.fib_add_two` for the recurrence and `Nat.fib_two_mul` for the doubling formula.

### Notes and history

What the handbook proves. The binary methods and their cost, the lemmas on ascending chains and on the step types, the factor inequality, Theorem A and its corollary, Theorem B in its statement with the list of six types (the six types are checked by program, not proved), Theorem C, Brauer's bound of Theorem D, Lemma K, Hansen's construction of Theorem F and Theorem G, and the graph of a chain with its duality. What the handbook only states or sketches. The proof of the six types of Theorem B, the details of Theorem C, the estimate of Erdős's theorem and Lemma P, Theorem H and Brauer's inequality (50), which is an exercise. The program checks are listed under each statement: all ascending chains of length at most $9$ for Corollary A, Lemma P and Lemma K, the $2^k$-ary chains for $n<6000$, the numbers $n\le1200$ for the exact values of $l$ and Theorems B and C, and $n\le100000$ for the comparison of the power tree with the factor method. The chapter does not repeat the book's long case analysis for Theorem B or its search for $12509$, and it does not use any search beyond $n=1200$ for $l$.

What is known and open. The search of this chapter reaches $n=1200$. The conjecture that $l(n)=l^*(n)$ is false. The Scholz-Brauer conjecture (49) is open, and it is the main open problem of the section. The question whether $\nu(n)\le2^{l(n)-\lambda(n)}$ (exercise 4.6.3-29) is open, and it holds for every $n\le1200$. No formula is known for $l(n)$, and no algorithm is known that finds it without a search of exponential size.
