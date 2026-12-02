---
title: Evaluation of powers
follows: "4.6.3"
nodes: [4.6.3-def-addition-chain, Algorithm 4.6.3A, 4.6.3-alg-left-right, 4.6.3-thm-binary-cost, 4.6.3-alg-factor, Theorem 4.6.3A, Corollary 4.6.3A, Theorem 4.6.3B, Theorem 4.6.3C, Theorem 4.6.3D, Theorem 4.6.3E, Lemma 4.6.3P, Corollary 4.6.3E, Lemma 4.6.3K, Theorem 4.6.3H, Theorem 4.6.3F, Theorem 4.6.3G, 4.6.3-ex-table]
sources: [Knu97]
reads_with: []
requires: [P2, P5, P6]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Evaluation of powers

### Overview

To compute $x^n$ for a known positive integer $n$ in a system that has only an associative product, one multiplies powers of $x$ already formed, and the question is how few multiplications suffice. Multiplication adds exponents, so the question is really about sequences of integers in which each entry is the sum of two earlier ones, the addition chains. The obvious method, which squares and multiplies by $x$ along the bits of $n$, uses $\lambda(n)+\nu(n)-1$ products, yet it is not always best: $n=15$ is the first failure. The factor method, the $m$-ary method and the power tree do better in some cases, and all of them are measured against $l(n)$, the length of a shortest chain. What is known about $l(n)$ is a mixture of exact answers and bounds. The values are exact for numbers with at most four one bits, they grow like $\lambda(n)+\lambda(n)/\lambda\lambda(n)$ for almost every $n$, and the natural guess $l(n)=l^*(n)$, that nothing is lost by adding the previous entry at every step, is false. Whether $l(2^n-1)=n-1+l(n)$, the Scholz-Brauer conjecture, is still open. The reader needs the binary notation and the carry rule of Sections 4.1 and 4.3.1, the Fibonacci numbers of Section 1.2.8, and the sums and estimates of P2 and P5. Powers modulo a polynomial, the main use of the binary method, occur in the polynomial arithmetic of Sections 4.6.1 and 4.6.2.

### The ideas

A product $x^a\cdot x^b$ is $x^{a+b}$, so a program that forms $x^n$ by products is a list of exponents that starts with the exponent $1$ of $x$ itself and in which each entry is the sum of two earlier entries. The number of products is the length of the list minus one, and the task of computing $x^n$ with few products becomes the task of reaching $n$ from $1$ by few additions of earlier results.

The cheapest step is a doubling, because a square $x^{2a}$ needs only one stored value. Write $n$ in binary and read the bits from the left: each bit gives a squaring, and each one bit gives one more product by $x$. For $n=45=(101101)_2$ the exponents are $1,2,4,5,10,11,22,44,45$, eight products for a number with six bits. Reading from the right gives the same count, with one product saved because the first product would only multiply by $1$.

This binary method is not optimal. The exponent $45$ has the shorter route $1,2,4,8,9,18,36,45$ with seven products: it builds $9$, doubles it twice and adds $9$ once more. The factor method finds a seven-step route as well, from $45=3\cdot15$ and $15=3\cdot5$, at a cost of $2+2+3$ products. These two devices, using the factors of $n$ and building a base that is added many times, lie behind most of the short chains met below.

To see why some chains cannot be short, sort the steps by type. A step that doubles the previous entry keeps the bit length growing as fast as possible. A step that adds a smaller number multiplies the value by less than $2$, and a step that does not raise the bit length at all is a small step. The length of a chain is the bit length of $n$ minus one, plus the number of small steps, so a short chain has few small steps, and few small steps force many doublings. This is the content of the Fibonacci bound of Theorem A, and a finite case analysis of chains with one or two small steps turns it into the exact values of $l(n)$ for $\nu(n)\le4$.

For most $n$ the truth lies about $\lambda(n)/\lambda\lambda(n)$ steps above the bit length. The $2^k$-ary method, which needs about $(1+1/k)\lg n+2^k$ products, gives the upper bound once $k$ is chosen well. For the lower bound, count: there are too few chains of shorter length to reach all the $n$ of a given size. The exact value of $l(n)$ for one given $n$ is a much harder question, and no formula for it is known.

Star chains, which always add the previous entry, are easier to analyse, and it is tempting to guess that they lose nothing. Hansen's theorems show that the guess fails for large $n$ whose one bits are far apart, by following the powers of two that make up each entry through the chain. The smallest $n$ for which it fails is $12509$, a fact that rests on a large computer search.

A chain is also a graph. Draw an arc from each summand to the sum and label each vertex by the number of paths from the source; reverse all arcs and relabel by paths from the old sink, and the length does not change. So every chain has a dual of the same length for the same $n$.

### Definitions, results and proofs

Everything below depends on a precise notion of a computation by products, and that notion is the addition chain.

**Definition C4.4.6.3.1 (addition chain and its length, TAOCP eqs. 4.6.3-(1), (2) and the text after them).** An addition chain for a positive integer $n$ is a sequence of integers $1=a_0,a_1,\dots,a_r=n$ such that each $a_i$ with $i\ge1$ is a sum $a_j+a_k$ with $k\le j<i$. The number $r$ is the length of the chain. The least length of a chain for $n$ is written $l(n)$.

Node: 4.6.3-def-addition-chain · Lean: `TAOCP.S4_6_3.IsAddChain`, `TAOCP.S4_6_3.HasChain`, `TAOCP.S4_6_3.ell`

A chain describes a computation of $x^n$: the entry $a_i$ stands for the power $x^{a_i}$, and the step $a_i=a_j+a_k$ is the product $x^{a_j}\cdot x^{a_k}$. A chain of length $r$ is a computation with $r$ products, and every computation by products of powers of $x$ is a chain, so $l(n)$ is the least number of products that give $x^n$ in this way. The first values are $l(1)=0$, $l(2)=1$ and $l(3)=l(4)=2$. The entry $a_1$ is always $2$, and in a chain without repeated entries $a_2$ is $3$ or $4$.

A chain may contain repeated entries or entries that are never used. The sequence $1,2,4,3,7,7,14$ is a chain for $14$ of length $6$: $2=1+1$, $4=2+2$, $3=2+1$, $7=4+3$, $7=4+3$, $14=7+7$. Sorting it and dropping the repeated entry gives $1,2,3,4,7,14$, which is again a chain, of length $5$. The next lemma says that this clean-up always works, so that only ascending chains need to be considered.

**Lemma C4.4.6.3.2 (ascending chains).** Every $n$ has a shortest chain with $1=a_0<a_1<\dots<a_r=n$. Such a chain is called ascending, and only ascending chains are used from here on.

*Proof.* Take any chain for $n$, remove every entry larger than $n$, keep one copy of each repeated entry, and sort what is left. Each remaining entry $v\ne1$ was a sum $a_j+a_k$ of two entries before it in the old order. Both summands are smaller than $v$, so both are still present and both come before $v$ in the sorted list. The entry $1$ is present and first, and $n$ is present and last, because $n$ is the largest entry that was kept. The new chain is strictly ascending and has at most as many entries. $\blacksquare$

A chain cannot grow faster than by doubling, and that gives the first lower bound.

**Lemma C4.4.6.3.3 (a lower bound).** Every chain of length $r$ has $a_i\le 2^i$ for all $i$. So $l(n)\ge\lceil\lg n\rceil$, $l(2^A)=A$ and $l(2^A+2^B)=A+1$ for $A>B\ge0$.

*Proof.* The claim holds for $i=0$. If $a_j,a_k\le 2^{i-1}$ for all indices below $i$, then $a_i=a_j+a_k\le 2^i$. Hence $n=a_r\le 2^r$ and $r\ge\lg n$. The chain $1,2,4,\dots,2^A$ has length $A$, and the chain $1,2,\dots,2^A,2^A+2^B$ has length $A+1$. The latter meets the lower bound $\lceil\lg(2^A+2^B)\rceil=A+1$, so it is optimal, and the same holds for the former. $\blacksquare$

The binary method gives a general upper bound, and it is the standard against which the other methods are judged.

**Theorem C4.4.6.3.4 (cost of the binary method, TAOCP eqs. 4.6.3-(5), (10)).** For every $n\ge1$, $l(n)\le\lambda(n)+\nu(n)-1$, where $\lambda(n)=\lfloor\lg n\rfloor$ and $\nu(n)$ is the number of one bits of $n$. The left-to-right binary method computes $x^n$ with exactly $\lambda(n)+\nu(n)-1$ products.

Node: 4.6.3-thm-binary-cost · Lean: `TAOCP.S4_6_3.binChain`, `TAOCP.S4_6_3.hasChain_binChain`, `TAOCP.S4_6_3.ell_le`

Removing the last bit of $n$ halves it, and a one bit costs one extra step, so the chain can be defined by recursion on $n$. The recursion matches the three rules $\lambda(1)=0$, $\lambda(2m)=\lambda(2m+1)=\lambda(m)+1$ and $\nu(1)=1$, $\nu(2m)=\nu(m)$, $\nu(2m+1)=\nu(m)+1$.

*Proof.* Define a chain $B(n)$ by $B(1)=(1)$, $B(2m)=B(m)$ followed by $2m$, and $B(2m+1)=B(2m)$ followed by $2m+1$. The new entry $2m=m+m$ and the new entry $2m+1=2m+1$ are sums of earlier entries, so $B(n)$ is a chain for every $n$. The length $\beta(n)$ of $B(n)$ is $0$ for $n=1$, $\beta(2m)=\beta(m)+1$, and $\beta(2m+1)=\beta(m)+2$. The quantity $\lambda(n)+\nu(n)-1$ is $0$ for $n=1$, and it grows by $1+0$ from $m$ to $2m$ and by $1+1$ from $m$ to $2m+1$. So $\beta(n)=\lambda(n)+\nu(n)-1$ by induction on $n$. $\blacksquare$

For $n=100=(1100100)_2$ the rules give $B(100)=1,2,3,6,12,24,25,50,100$, of length $8=6+3-1$. This is optimal, as the theorem on three one bits below shows, since $\nu(100)=3$ and $\lambda(100)=6$. For $n=45$ the binary chain has length $5+4-1=8$ while $l(45)=7$, by the chain $1,2,4,8,9,18,36,45$, so the bound can be strict.

To say where a chain wastes steps, the steps have to be classified, and the classification is used by almost everything that follows.

**Definition C4.4.6.3.5 (doubling, star step, small step, star chain, TAOCP text after eq. 4.6.3-(11)).** Let $a_0<\dots<a_r$ be an ascending chain. For each step $i\ge1$ choose a representation $a_i=a_j+a_k$ with $k\le j<i$ and $j$ as large as possible. Step $i$ is a doubling if $j=k=i-1$. It is a star step if $j=i-1$. It is a small step if $\lambda(a_i)=\lambda(a_{i-1})$. A star chain is a chain in which every step is a star step. The least length of a star chain for $n$ is $l^*(n)$, and $l(n)\le l^*(n)$.

The chain $1,2,4,5,8,10,18$ shows all the types at once. The table gives the largest $j$ for each entry and the type of each step.

| $i$ | $a_i$ | sum used | doubling | star | small |
|---|---|---|---|---|---|
| 1 | 2 | $1+1$ | yes | yes | no |
| 2 | 4 | $2+2$ | yes | yes | no |
| 3 | 5 | $4+1$ | no | yes | yes |
| 4 | 8 | $4+4$ | no | no | no |
| 5 | 10 | $8+2$ | no | yes | yes |
| 6 | 18 | $10+8$ | no | yes | no |

The chain has $d=2$ doublings, $f=4$ nondoublings and $s=2$ small steps. It is not a star chain, because step $4$ is not a star step: the doubling $8=4+4$ skips the previous entry $5$. The length is $6$, which is $\lambda(18)+s=4+2$, and the lemma below says this is no accident.

**Lemma C4.4.6.3.6 (step types).** In an ascending chain: (a) the length is $r=\lambda(n)+s$, where $s$ is the number of small steps; (b) step $1$ is a doubling, a doubling is never a small step, and a step after a doubling is a star step; (c) if step $i$ is not small, then step $i+1$ is small or a star step.

*Proof.* (a) Since $a_{i-1}<a_i\le 2a_{i-1}$, the value $\lambda(a_i)$ is $\lambda(a_{i-1})$ or $\lambda(a_{i-1})+1$. The value $\lambda$ rises from $0$ to $\lambda(n)$ in $r$ steps, so exactly $\lambda(n)$ steps are not small. (b) A doubling has $a_i=2a_{i-1}$, so $\lambda$ rises. For the third claim let $a_i=2a_{i-1}$ and $a_{i+1}=a_j+a_k$ with $j<i$. Then $a_{i+1}\le 2a_{i-1}=a_i$, which contradicts $a_{i+1}>a_i$. So $j=i$. (c) Suppose step $i$ is not small, so $\lambda(a_i)=\lambda(a_{i-1})+1$. Suppose also that step $i+1$ is neither small nor a star step. Then $a_{i+1}=a_j+a_k$ with $j\le i-1$, so $a_{i+1}\le 2a_{i-1}<2^{\lambda(a_{i-1})+2}$. But $\lambda(a_{i+1})=\lambda(a_{i-1})+2$ forces $a_{i+1}\ge 2^{\lambda(a_{i-1})+2}$. This is a contradiction. $\blacksquare$

The factor method rests on one inequality, which says that chains can be composed.

**Lemma C4.4.6.3.7 (the factor inequality, TAOCP eq. 4.6.3-(3)).** $l(mn)\le l(m)+l(n)$ for all positive integers $m,n$.

*Proof.* Multiply a chain for $n$ by $m$ and append it to a chain for $m$. Precisely, let $1=a_0,\dots,a_r=m$ and $1=b_0,\dots,b_s=n$ be chains. The sequence $a_0,\dots,a_r,a_rb_1,\dots,a_rb_s$ is a chain: for $i\ge1$ the entry $a_rb_i$ is $a_rb_j+a_rb_k$ whenever $b_i=b_j+b_k$, and $a_rb_0=a_r$ is already present. Its last entry is $mn$ and its length is $r+s$. $\blacksquare$

With $45=3\cdot15$ the lemma gives $l(45)\le l(3)+l(15)=2+5=7$, one better than the binary chain of length $8$. The table of $l(n)$ below gives $l(45)=7$, so the factor chain is optimal here.

The lower bounds need a sharper tool than the doubling bound of Lemma C4.4.6.3.3. It counts how much the nondoublings can contribute.

**Theorem C4.4.6.3.8 (Fibonacci bound, TAOCP Theorem 4.6.3A).** Let an ascending chain have $d$ doublings and $f=r-d$ nondoublings. Then $a_r\le 2^{d-1}F_{f+3}$.

Node: Theorem 4.6.3A · Lean: not yet stated

Here $F_k$ are the Fibonacci numbers, $F_1=F_2=1$, $F_{k+2}=F_{k+1}+F_k$. A doubling multiplies the value by $2$, while a nondoubling can at best add the last two entries, which is Fibonacci growth. The proof is an induction on the length that looks at the last two steps.

*Proof.* Induction on $r$. For $r=1$ the chain is $1,2$ with $d=1$, $f=0$ and $a_1=2=2^0F_3$. For $r=2$ the chains are $1,2,3$ ($d=1,f=1$, bound $F_4=3$) and $1,2,4$ ($d=2$, $f=0$, bound $2F_3=4$), and both meet the bound. Let $r\ge3$. Step $1$ is a doubling, so $d\ge1$.

Case 1: step $r$ is a doubling. Steps $1$ and $r$ are two different doublings, so the prefix up to $a_{r-1}$ has $d-1\ge1$ doublings and $f$ nondoublings. By induction $a_{r-1}\le 2^{d-2}F_{f+3}$, so $a_r=2a_{r-1}\le 2^{d-1}F_{f+3}$.

Case 2: steps $r-1$ and $r$ are both nondoublings. A step that is not a doubling has $a_r\le a_{r-1}+a_{r-2}$, because the only larger sum $a_j+a_k$ with $j,k\le r-1$ is $2a_{r-1}$. The prefix up to $a_{r-1}$ has $d$ doublings and $f-1$ nondoublings, and the prefix up to $a_{r-2}$ has $d$ doublings and $f-2$ nondoublings. Then $a_r\le 2^{d-1}(F_{f+2}+F_{f+1})=2^{d-1}F_{f+3}$.

Case 3: step $r$ is a nondoubling and step $r-1$ is a doubling. Then $a_{r-1}=2a_{r-2}$ and $a_r\le a_{r-1}+a_{r-2}=3a_{r-2}$. The prefix up to $a_{r-2}$ has $d-1$ doublings and $f-1$ nondoublings, so $a_{r-2}\le 2^{d-2}F_{f+2}$ and $a_r\le 3\cdot2^{d-2}F_{f+2}$. The claim follows from $2F_{f+3}-3F_{f+2}=2F_{f+1}-F_{f+2}=F_{f+1}-F_f\ge0$. $\blacksquare$

The bound cannot be improved: the chain $1,2,\dots,2^{d-1},2^{d-1}F_3,2^{d-1}F_4,\dots,2^{d-1}F_{f+3}$ has $d$ doublings and $f$ nondoublings and meets it. For $d=3$ and $f=2$ it is $1,2,4,8,12,20$, and $20=2^2F_5=4\cdot5$. The chain $1,2,4,5,8,10,18$ of the example above has $d=2$, $f=4$ and $18\le 2F_7=26$, so it is far from extremal.

Since the bound ties the number of nondoublings to the value, it ties the number of small steps to the number of nondoublings.

**Corollary C4.4.6.3.9 (small steps and nondoublings, TAOCP Corollary 4.6.3A).** An ascending chain with $f$ nondoublings and $s$ small steps has $s\le f\le 3.271\,s$.

Node: Corollary 4.6.3A · Lean: not yet stated

*Proof.* A small step is not a doubling, so $s\le f$. For the other inequality, first $F_{f+3}\le 2\varphi^f$ for $f\ge0$ with $\varphi=(1+\sqrt5)/2$: it holds for $f=0$ ($2\le2$) and $f=1$ ($3\le 3.23$), and $F_{f+3}=F_{f+2}+F_{f+1}\le2\varphi^{f-1}+2\varphi^{f-2}=2\varphi^{f-2}(\varphi+1)=2\varphi^f$. Now $2^{\lambda(n)}\le n\le 2^{d-1}F_{f+3}\le 2^d\varphi^f$. By the Lemma on step types, $d+f=r=\lambda(n)+s$, so $2^d=2^{\lambda(n)+s-f}$. Taking logarithms gives $0\le s\ln2-f\ln2+f\ln\varphi=s\ln2-f\ln(2/\varphi)$. So $f\le s\ln2/\ln(2/\varphi)$, and $\ln2/\ln(2/\varphi)=3.27056\ldots<3.271$. $\blacksquare$

A short program can test the corollary. Listing all $915369$ ascending chains of length at most $9$ finds none that breaks the bound of Theorem C4.4.6.3.8, $s\le f$ or $f\le3.271s$. The largest ratio $f/s$ that occurs is $3$, for $1,2,3,5,8$, where $f=3$ and $s=1$.

The exact values of $l(n)$ for numbers with few one bits need to know how the number of one bits can change in a sum, and that is a statement about carries.

**Lemma C4.4.6.3.10 (carries in a sum).** If $x,y\ge1$ and $c$ is the number of carries when $x$ and $y$ are added in binary, then $\nu(x+y)=\nu(x)+\nu(y)-c$.

*Proof.* Each carry removes two ones from a column and puts one into the next, and summing the column equations makes this precise. Let $x_i,y_i$ be the bits, $c_i\in\{0,1\}$ the carry into position $i$ (with $c_0=0$), and $z_i$ the bit of the sum. Each position satisfies $x_i+y_i+c_i=z_i+2c_{i+1}$. Add these equations over all positions. The carries contribute $\sum c_i$ on the left and $2\sum c_{i+1}=2c$ on the right, where $c=\sum c_i$ counts all carries. So $\nu(x)+\nu(y)+c=\nu(x+y)+2c$. $\blacksquare$

For $45=(101101)_2$ and $27=(11011)_2$ the sum is $72=(1001000)_2$. The numbers of one bits are $4,4,2$, so the lemma predicts $4+4-2=6$ carries, and adding the columns from the right by hand gives six.

**Theorem C4.4.6.3.11 (numbers with three one bits, TAOCP Theorem 4.6.3B).** $l(2^A+2^B+2^C)=A+2$ for $A>B>C\ge0$.

Node: Theorem 4.6.3B · Lean: not yet stated

The binary method gives $l\le A+2$, so the point is the lower bound: no chain for such a number has only one small step. By Lemma C4.4.6.3.6(a) a chain of length $A+1$ has exactly one small step, so it is enough to describe all chains with exactly one small step and observe that the last entry of each has at most two one bits. Write $P(A)$ for the doublings $1,2,\dots,2^A$.

The description is a claim with a finite answer: every ascending chain with exactly one small step is one of six types, and every entry of such a chain has at most two one bits.

- Type 1: $P(A)$, then $2^A+2^B$, then $C$ doublings, with $A>B\ge0$, $C\ge0$.
- Type 2: $P(A)$, then $2^A+2^B$, $2^{A+1}+2^B$, then $C$ doublings, with $A>B\ge0$, $C\ge0$.
- Type 3: $P(A)$, then $2^A+2^{A-1}$, $2^{A+1}+2^{A-1}$, $2^{A+2}$, then doublings up to $2^{A+C}$, with $A>0$, $C\ge2$.
- Type 4: $P(A)$, then $2^A+2^{A-1}$, $2^{A+1}+2^A$, $2^{A+2}$, then doublings up to $2^{A+C}$, with $A>0$, $C\ge2$.
- Type 5: $P(A)$, then $2^A+2^{A-1}$ and $C$ doublings (ending at $2^{A+C}+2^{A+C-1}$), then $2^{A+C+1}+2^{A+C-2}$, then $D$ doublings, with $A>0$, $C>0$, $D\ge0$.
- Type 6: $P(A)$, then $2^A+2^B$, then $2^{A+1}$ and doublings up to $2^{A+C}$, with $A>B\ge0$, $C\ge1$.

To prove the claim, let step $i$ be the only small step and put $A=i-1$. Every step before $i$ raises $\lambda$, so $\lambda(a_j)=j$ for $j<i$. With $a_j\le2^j$ from the lemma on lower bounds this gives $a_j=2^j$ for $j\le A$. The entry $a_i$ is a sum of two of the powers $1,2,\dots,2^A$ and lies strictly between $2^A$ and $2^{A+1}$. A sum of two powers below $2^A$ is at most $2^A$, so $a_i=2^A+2^B$ with $A>B\ge0$. All later steps are not small, so by part (c) of the lemma on step types every step $p+1$ with $p\ge i+1$ is a star step.

Step $i+1$ comes first. Its value is at least $2^{A+1}$ and it is a sum of two entries among $1,2,\dots,2^A,a_i$. Two powers give at most $2^{A+1}$. A sum $a_i+2^c$ with $c<A$ reaches $2^{A+1}$ only for $B=c=A-1$, and then it equals $2^{A+1}$. So $a_{i+1}$ is one of $2^{A+1}+2^{B+1}$ (the doubling of $a_i$), $2^{A+1}+2^B$ (that is $a_i+2^A$) and $2^{A+1}$.

For the later steps a test is needed. Write $a_p=2^e(1+\varepsilon)$ with $e=\lambda(a_p)$ and $0\le\varepsilon<1$. A star step $a_{p+1}=a_p+a_k$ that is not small has $a_{p+1}\ge2^{e+1}$, so it needs an entry $a_k\ge2^e(1-\varepsilon)$, and it is not a doubling exactly when $a_k<a_p$. Four cases remain.

(i) If $a_p$ is a power of two, then $\varepsilon=0$ and $a_k\ge a_p$, so only doublings follow. With $a_{i+1}=2^{A+1}$ this is Type 6.

(ii) Let $a_p$ come from $a_i$ by $h\ge1$ doublings, so $a_p=2^{A+h}+2^{B+h}$ and $\varepsilon=2^{-g}$ with $g=A-B$. The largest entry below $a_p$ is $a_p/2=2^e(1+\varepsilon)/2$, and $(1+\varepsilon)/2\ge1-\varepsilon$ holds only for $\varepsilon\ge1/3$, that is $g=1$. So for $g\ge2$ only doublings follow, which is Type 1. For $g=1$ the value is $a_p=3\cdot2^{A+h-1}$ and an entry $a_k\ge2^{A+h-1}$ below it is either $a_{p-1}=3\cdot2^{A+h-2}$ or, when $h=1$, the power $2^A$. The first choice gives $a_{p+1}=9\cdot2^{A+h-2}=2^{A+h+1}+2^{A+h-2}$, which is Type 5 with $C=h$. The second gives $3\cdot2^A+2^A=2^{A+2}$, which is Type 4, and (i) applies after it.

(iii) After the step of Type 5 the value is $v=2^e\cdot9/8$. A non-doubling needs an entry of at least $(7/8)2^e$ below the current value. Directly after the step the largest earlier entry is $(3/4)2^e$, and after further doublings it is half the current value, $(9/16)$ of its power of two. Neither is enough, so only doublings follow.

(iv) Let $a_{i+1}=2^{A+1}+2^B$, so $\varepsilon=2^{B-A-1}\le1/4$. After a doubling the largest earlier entry is half the current value, and $(1+\varepsilon)/2<1-\varepsilon$. At $p=i+1$ itself the earlier entries are $a_i=2^{A+1}(1/2+\varepsilon)$ and powers at most $2^A$. Only $a_i$ can qualify, and only if $1/2+\varepsilon\ge1-\varepsilon$, that is $B=A-1$. Then $a_{i+2}=a_{i+1}+a_i=2^{A+2}$, which is Type 3, and (i) applies after it. In all other cases only doublings follow, which is Type 2.

The cases cover every continuation, so the six types are all, and each entry of each type has one or two one bits. This proves the claim.

Generating the six families from these formulas gives exactly the ascending chains with one small step and length at most $11$: $742$ chains, of which $386$ have length at most $9$, and no chain occurs twice.

*Proof of the theorem.* A chain of length $A+1$ for a number with $\nu(n)=3$ and $\lambda(n)=A$ has exactly one small step, since zero small steps give only powers of two. By the claim its last entry has at most two one bits, which is a contradiction. So $l(n)\ge A+2$, and the binary chain gives equality. $\blacksquare$

For $74=2^6+2^3+2^1$ the theorem gives $l(74)=8$, attained by $1,2,4,8,16,32,64,72,74$. The binary chain has length $6+3-1=8$ as well.

With a fourth one bit the answer is no longer uniform, and the cases that save a step can be listed.

**Theorem C4.4.6.3.12 (numbers with four one bits, TAOCP Theorem 4.6.3C).** If $\nu(n)\ge4$ then $l(n)\ge\lambda(n)+3$, with these exceptions. Let $n=2^A+2^B+2^C+2^D$ with $A>B>C>D\ge0$. Then $l(n)=A+2$ exactly in four cases: (1) $A-B=C-D$; (2) $A-B=C-D+1$; (3) $A-B=3$ and $C-D=1$; (4) $A-B=5$ and $B-C=C-D=1$.

Node: Theorem 4.6.3C · Lean: not yet stated

If $\nu(n)=4$ then the binary method gives $l(n)\le\lambda(n)+3$, so the theorem decides every number with four one bits: $l(n)=\lambda(n)+2$ in the four cases and $\lambda(n)+3$ otherwise. It also says that every number with $\nu(n)>4$ needs at least $\lambda(n)+3$.

Each case has an instance. The number $27=2^4+2^3+2^1+2^0$ is case (1), since $A-B=1=C-D$, and $l(27)=6=\lambda+2$. The number $43=2^5+2^3+2^1+2^0$ is case (2), since $A-B=2=C-D+1$, and $l(43)=7$. The number $147=2^7+2^4+2^1+2^0$ is case (3), with the chain $1,2,4,8,16,32,48,49,98,147$ and $l(147)=9$. Case (4) forces $n=2^D(2^7+2^2+2^1+2^0)=135\cdot2^D$; for $D=1$ it is $270$, with $l(270)=10=\lambda+2$. The number $29=2^4+2^3+2^2+2^0$ satisfies none of the four, and $l(29)=7=\lambda+3$. All of these values come from the exhaustive search of Algorithm C4.4.6.3.34.

The proof is not carried out in full here. Section 4.6.3 proves the theorem in its text and leaves two pieces to exercises: the chains of length $A+2$ for the four cases are exercise 4.6.3-13, and the steps that rule out the remaining configurations are exercise 4.6.3-14 (X2 has both). The argument takes a shortest counterexample, a chain with exactly two small steps. Such a chain starts with one of the six types of Theorem C4.4.6.3.11, then has one more small step, then only steps that are not small. A shortest chain with two small steps whose last entry has $\nu\ge4$ and is not of the four forms ends with a star step $a_r=a_{r-1}+a_{r-k}$ with $k\ge2$ that is not a doubling. The carry lemma gives $\nu(a_r)=\nu(a_{r-1})+\nu(a_{r-k})-c$, and a case analysis on the carries $c$ and on the step before shows that $a_r$ falls in the four cases after all. The statement itself can be tested. For every chain with exactly two small steps and length at most $9$ ($12036$ chains) or at most $11$ ($41228$ chains), the last entry has $\nu\le3$ or is one of the four special forms. The values $l(n)$ for $n\le1200$ also agree with the theorem, as the check after the table of $c(r)$ below shows.

Now the other direction: how large can $l(n)$ be, compared with $\lambda(n)$? Brauer's method answers with an explicit chain.

**Theorem C4.4.6.3.13 (Brauer's asymptotic value, TAOCP Theorem 4.6.3D, eqs. 4.6.3-(23), (24), (25)).** $\lim_{n\to\infty}l^*(n)/\lambda(n)=\lim_{n\to\infty}l(n)/\lambda(n)=1$. More exactly, for every $k\ge1$ and every $n\ge2^k$ there is a star chain for $n$ of length at most $(1+1/k)\lg n+2^k-2$. With $k=\lambda\lambda(n)-2\lambda\lambda\lambda(n)$ this gives (25): $l(n)\le l^*(n)\le\lambda(n)+\lambda(n)/\lambda\lambda(n)+O\bigl(\lambda(n)\lambda\lambda\lambda(n)/\lambda\lambda(n)^2\bigr)$, where $\lambda\lambda(n)=\lambda(\lambda(n))$.

Node: Theorem 4.6.3D · Lean: not yet stated

The method is the $2^k$-ary method written as an addition chain. Put $m=2^k$ and write $n=d_0m^t+d_1m^{t-1}+\dots+d_t$ with $0<d_0<m$ and $0\le d_j<m$. The chain starts with $1,2,\dots,m-1$. Then it doubles $d_0$ exactly $k$ times and adds $d_1$, doubles the result $k$ times and adds $d_2$, and so on up to $d_t$. A digit $d_j=0$ saves its addition. Every addition has a summand $d_j<m$ that is in the first row, so the chain is valid, and it has at most $m-2+(k+1)t$ steps. Three things remain to prove: that this chain is a star chain, that its length is at most the stated bound, and that the choice of $k$ gives the limit and (25).

*Proof that the chain is a star chain.* Delete the repeated entries. Each entry $2,\dots,m-1$ of the first row is the previous entry plus $1$. In the later part an addition $c+g$ adds the first-row entry $g$ to the entry $c$ just before it, and a doubling of the entry just before it is a star step too. The only step that needs a check is the first doubling of $d_0$ that is at least $m$, since the doublings of $d_0$ below $m$ are repeats of first-row entries and are deleted. That value $v=2^hd_0$ follows $m-1$ in the list, and $v\le2(m-1)$ because $2^{h-1}d_0\le m-1$. So $v=(m-1)+(v-m+1)$ with $1\le v-m+1\le m-1$, a star step. The values after the first row grow at every step, so the list is ascending.

*Proof of the bound.* The number $n$ has $t+1$ digits in base $m$, so $m^t\le n$ and $t\le\lg n/k$. Hence $m-2+(k+1)t\le 2^k-2+(1+1/k)\lg n$. The limit follows by the choice $k=\lfloor\frac12\lg\lambda(n)\rfloor$: then $2^k\le\sqrt{\lambda(n)}$ and $\lg n<\lambda(n)+1$, so $l^*(n)<(1+1/k)(\lambda(n)+1)+\sqrt{\lambda(n)}$ and $l^*(n)/\lambda(n)<(1+1/k)(1+1/\lambda(n))+\lambda(n)^{-1/2}\to1$. The lower bound $l(n)\ge\lceil\lg n\rceil\ge\lambda(n)$ comes from the lemma on lower bounds, and $l\le l^*$. $\blacksquare$

*Proof of (25).* Write $L=\lambda(n)$, $K=\lambda(L)$ and $\kappa=\lambda(K)$, so that $2^K\le L$ and $2^{\kappa+1}>K$. Take $k=K-2\kappa$, which is at least $1$ for large $n$. Then $2^k=2^K/4^\kappa<4L/K^2$. Also $L/k=(L/K)/(1-2\kappa/K)=L/K+2L\kappa/K^2+O(L\kappa^2/K^3)$, and $\kappa/K\to0$. So the bound $(1+1/k)(L+1)+2^k-2$ is $L+L/K+O(L\kappa/K^2)$. $\blacksquare$

The star property and the bound can be tested directly: for $k=1,2,3,4$ and every $n$ with $2^k\le n<6000$, the chain of the method with repeats deleted is an ascending star chain for $n$, and its length is at most $(1+1/k)\lg n+2^k-2$.

For $n=1000$ and $k=2$ ($m=4$) the base-$4$ digits are $3,3,2,2,0$, so $t=4$ and the bound $m-2+(k+1)t$ is $2+12=14$. The chain is $1,2,3,6,12,15,30,60,62,124,248,250,500,1000$ with $13$ steps, because the digit $0$ saves one addition. For $k=3$ ($m=8$) the digits are $1,7,5,0$ and the bound is $6+12=18$; after the repeated entries are deleted the chain has $15$ steps. The binary method gives $9+6-1=14$, so $k=2$ is one step better than binary here, while $k=3$ is worse.

For small $n$ the bound is weak. Even with the best $k$, the bound $(1+1/k)\lg n+2^k-2$ stays far above $\lambda+\lambda/\lg\lambda$ at every practical size, because the term $2^k$ and the $1/k$ in the factor $1+1/k$ pull in opposite directions:

| $\lg n$ | best $k$ | bound $(1+1/k)\lg n+2^k-2$ | $\lambda+\lambda/\lg\lambda$ |
|---|---|---|---|
| 64 | 3 | 91.3 | 74.7 |
| 256 | 4 | 334.0 | 288.0 |
| 1024 | 6 | 1256.7 | 1126.4 |
| 4096 | 7 | 4807.1 | 4437.3 |
| $2^{20}$ | 13 | 1137425.7 | 1101004.8 |

A matching lower bound for almost all $n$ needs a count of chains, and the count needs control of the steps that grow slowly. The next lemma supplies it.

**Lemma C4.4.6.3.14 (ministeps, TAOCP Lemma 4.6.3P and eq. 4.6.3-(27)).** Fix $\delta$ with $0<\delta<\sqrt2-1$ and define $\theta$ by $(1+\delta)^2=2^\theta$. Call step $i$ of an ascending chain a ministep if it is not a doubling and $a_i<a_j(1+\delta)^{i-j}$ for some $j<i$. If the chain has $s$ small steps and $t$ ministeps then $t\le s/(1-\theta)$.

Node: Lemma 4.6.3P · Lean: not yet stated

A ministep ends a stretch over which the chain grows slowly. Over such a stretch the chain falls behind doubling, and the factor it has lost must be paid for by small steps. So slow steps cannot outnumber small steps by more than a constant factor, which is what the counting proof of the next theorem needs in order to treat ministeps separately.

The condition $\delta<\sqrt2-1=0.41421\ldots$ is exactly $\theta<1$. The constants grow quickly as $\delta$ approaches this limit. For $\delta=0.1$ the lemma gives $\theta=0.2750$ and $t\le1.3793\,s$. For $\delta=0.2$ it gives $\theta=0.5261$ and $t\le2.1100\,s$. For $\delta=0.3$ it gives $\theta=0.7570$ and $t\le4.1156\,s$. For $\delta=0.4$ it gives $\theta=0.9709$ and $t\le34.3096\,s$.

*Proof.* The idea is to cover the ministeps by stretches of the chain, no integer lying in more than two stretches, and to compare the growth over the covered part with doubling. For each ministep $i$ pick $j<i$ with $a_i<a_j(1+\delta)^{i-j}$, and let $I$ be the set of integers $h$ with $j<h\le i$. A set of the form $\{j+1,\dots,i\}$ with this growth property is called good here. The union $U$ of the $t$ good sets contains every ministep, so $t\le|U|$.

First comes a covering step (exercise 4.6.3-17). Choose good sets $I_1,I_2,\dots$ greedily: $I_1$ has the least left end and, among those, the largest right end; each next set is, among the good sets that start at or before the right end of the last one chosen, the one with the largest right end, provided that this right end is larger. When no set qualifies, the chosen sets cover a run of consecutive integers, and the process starts again with the good sets beyond that run. The chosen sets have the same union $U$. Their left ends and their right ends increase. No integer lies in three chosen sets: if it lay in $I_a,I_b,I_c$ with $a<b<c$, then $I_c$ starts before the right end of $I_a$, so it was a candidate when $I_b$ was chosen, and its right end exceeds that of $I_b$, against the choice of $I_b$.

Now take one run $\{j'+1,\dots,i'\}$ of $U$ and the chosen sets $\{j_1+1,\dots,i_1\},\dots,\{j_p+1,\dots,i_p\}$ inside it, in order, with $j_1=j'$, $i_p=i'$ and $j_{h+1}\le i_h$. Since the chain increases, $a_{j_{h+1}}\le a_{i_h}$, and so
$$a_{i'}<a_{j_p}(1+\delta)^{i_p-j_p}\le a_{i_{p-1}}(1+\delta)^{i_p-j_p}<\dots<a_{j'}(1+\delta)^{\sum_h(i_h-j_h)}\le a_{j'}(1+\delta)^{2(i'-j')},$$
because every integer of the run lies in at most two of the sets. With $(1+\delta)^2=2^\theta$ the run of length $q_1=i'-j'$ multiplies the chain by less than $2^{\theta q_1}$. Every step outside $U$ multiplies it by at most $2$. If $q=|U|$, then $2^{\lambda(n)}\le n<2^{(r-q)+\theta q}$ when $q>0$. With $r=\lambda(n)+s$ this gives $(1-\theta)q<s$. So $t\le q\le s/(1-\theta)$. $\blacksquare$

The lemma can be tested on all $915369$ ascending chains of length at most $9$ for $\delta=0.1,0.2,0.3,0.4$. No chain has more ministeps than $s/(1-\theta)$, and the largest numbers of ministeps that occur are $5,6,7,7$.

**Theorem C4.4.6.3.15 (Erdős, TAOCP Theorem 4.6.3E, eq. 4.6.3-(26)).** Let $\epsilon>0$. The number of addition chains with $\lambda(n)=m$ and length $r\le m+(1-\epsilon)m/\lambda(m)$ is less than $\alpha^m$ for some $\alpha<2$, for all large $m$.

Node: Theorem 4.6.3E · Lean: not yet stated

There are $2^m$ integers $n$ with $\lambda(n)=m$, and a chain reaches only one integer. So fewer than $\alpha^m$ chains of that length can reach fewer than $\alpha^m$ integers, and all but an exponentially small fraction of the $n$ with $\lambda(n)=m$ need more than $m+(1-\epsilon)m/\lambda(m)$ steps.

The proof codes each chain by the types of its steps and by the summands of the steps that are hard to guess, and then counts the codes. Corollary A and Lemma P bound how many steps fall in each class. Section 4.6.3 gives this plan and leaves the final estimate to exercise 4.6.3-18; the estimate is carried out below.

*Proof.* Choose $\delta$ with $(1+\delta)^2=2^{\varepsilon/2}$, so $\theta=\varepsilon/2$ in Lemma P. Let $M=m/\lambda(m)$ and fix a chain with $\lambda(n)=m$ and $r\le m+(1-\varepsilon)M$. It has $s=r-m\le(1-\varepsilon)M$ small steps. Split its steps into $t$ ministeps, $u$ doublings and $v$ other steps. The ministeps and the other steps are the nondoublings, so $t+v=f\le3.271s$ by Corollary A, and $t\le s/(1-\varepsilon/2)$ by Lemma P.

Other steps. If step $i$ is neither a doubling nor a ministep, then $a_i\ge a_h(1+\delta)^{i-h}$ for every $h<i$, in particular $a_i\ge(1+\delta)a_{i-1}$. Let $a_i=a_j+a_k$ with $k\le j<i$. Then $a_k\ge a_i-a_{i-1}\ge\delta a_{i-1}$, and $a_j\ge a_k$. Also $a_j\le a_i(1+\delta)^{-(i-j)}\le2a_{i-1}(1+\delta)^{-(i-j)}$, so $\delta\le2(1+\delta)^{-(i-j)}$. The same holds for $k$. So $i-j$ and $i-k$ are at most $\beta=\lfloor\log(2/\delta)/\log(1+\delta)\rfloor$, and each other step has at most $\beta^2$ choices of its pair.

Ministeps. Code the ministeps by the set of their $t$ pairs $(j,k)$, $0\le k\le j<r$. The pairs are distinct, because the sums $a_i$ are distinct. The chain is rebuilt step by step: a doubling and an other step are known; at a ministep $i$ take, among the pairs of the set not used yet with $j<i$, the one with the least sum. The pairs of later ministeps that are available at step $i$ have sums $a_{i'}>a_i$, so the rule picks the right pair. There are at most $\binom{r(r+1)/2}{t}<r^{2t}/t!$ such sets.

Count. The number of chains is at most the sum, over the admissible $s,t,v$ (with $u=r-t-v$), of
$$\binom{r}{t+v}\binom{t+v}{v}\,\beta^{2v}\binom{r(r+1)/2}{t}.$$
There are $O(m^3)$ triples $(s,t,v)$. Put $f_0=3.271M$ and $\gamma=(1-\varepsilon)/(1-\varepsilon/2)<1$, so $f\le f_0$ and $t\le\gamma M$. Use $\binom yx\le(ey/x)^x$ and the fact that $(ey/x)^x$ grows with $x$ for $0<x\le y$. The first factor is at most $(er/f_0)^{f_0}=2^{O(M\lg\lambda(m))}$, the second at most $2^{f_0}$ and the third at most $\beta^{2f_0}$. All three are $2^{o(m)}$, since $M\lg\lambda(m)=m\lg\lambda(m)/\lambda(m)=o(m)$. The last factor is at most $(er^2/t)^t\le(er^2/(\gamma M))^{\gamma M}$, and its binary logarithm is $\gamma M(2\lg r-\lg M+O(1))=\gamma M(\lg m+\lg\lambda(m)+O(1))=\gamma m(1+o(1))$, because $r=m(1+o(1))$ and $\lg m/\lambda(m)\to1$. So the number of chains is at most $2^{\gamma m+o(m)}$, and every $\alpha$ with $2^\gamma<\alpha<2$ works for all large $m$. $\blacksquare$

To see the scale, take $m=1024$. Then $\lambda(m)=10$, and the typical value $m+m/\lambda(m)$ is $1126.4$. Up to the factor $1-\epsilon$ on the second term, a chain shorter than this reaches only an exponentially small part of the numbers with $1024$ bits.

Counting chains gives a statement about numbers, once the exceptional numbers are shown to be few, and then the two bounds meet.

**Corollary C4.4.6.3.16 (almost all numbers, TAOCP Corollary 4.6.3E, eq. 4.6.3-(34)).** For almost all $n$, $l(n)=\lambda(n)+\lambda(n)/\lambda\lambda(n)+o(\lambda(n)/\lambda\lambda(n))$.

Node: Corollary 4.6.3E · Lean: not yet stated

*Proof.* Write $L=\lambda(n)$ and $K=\lambda\lambda(n)$. The upper bound (25) gives $l(n)-L-L/K\le C\,(L/K)\,\lambda\lambda\lambda(n)/K$ for a constant $C$ and all large $n$, and the factor $C\lambda\lambda\lambda(n)/K$ tends to $0$. For the lower bound fix $\varepsilon>0$. Each $n$ with $\lambda(n)=m$ and $l(n)\le m+(1-\varepsilon)m/\lambda(m)$ is the last entry of a chain counted in Theorem E, so there are fewer than $\alpha^m$ such $n$ for $m\ge m_0$. Summed over $m\le\lg N$, at most $O(\alpha^{\lg N})+2^{m_0}=O(N^{\lg\alpha})$ numbers $n\le N$ have $l(n)\le L+(1-\varepsilon)L/K$, and $N^{\lg\alpha}=o(N)$ since $\alpha<2$. So for each $\varepsilon>0$ the numbers $n\le N$ with $|l(n)-L-L/K|\ge\varepsilon L/K$ are $o(N)$. A diagonal choice gives one function $f(n)\to0$ for all $\varepsilon$ at once: pick $N_1<N_2<\dots$ such that for $N\ge N_q$ at most $N/q$ of the $n\le N$ violate the bound with $\varepsilon=1/q$, and put $f(n)=1/q$ for $N_q\le n<N_{q+1}$. For $N_q\le N<N_{q+1}$ every $n\le N$ has $f(n)\ge1/q$, so at most $N/q$ of them violate the bound with $f(n)$. $\blacksquare$

The remaining results are about star chains. The guess $l=l^*$ fails, and to prove that it fails one must follow each one bit of $n$ through a star chain. The bookkeeping is done with multisets of exponents.

**Definition C4.4.6.3.17 (the multisets of a star chain, TAOCP eqs. 4.6.3-(35) to (41)).** Let $n=2^{e_0}+\dots+2^{e_t}$ with $e_0>\dots>e_t\ge0$ and let $1=a_0<\dots<a_r=n$ be a star chain with $d$ doublings. Let $d_i$ be the number of doublings among steps $1,\dots,i$. The multisets $S_i$ of exponents are defined by $S_0=\{0\}$, $S_{i+1}=\{x+1:x\in S_i\}$ if step $i+1$ is a doubling, and $S_{i+1}=S_i\uplus S_k$ if $a_{i+1}=a_i+a_k$ with $k<i$. Then $a_i=\sum_{x\in S_i}2^x$ and $n=\sum_{x\in S_r}2^x$. Cut the multiset $S_r$, sorted by size, into pieces $M_0,\dots,M_t$ with $\sum_{x\in M_j}2^x=2^{e_j}$: $M_t$ takes the smallest elements until their sum reaches $2^{e_t}$, then $M_{t-1}$ takes the next ones, and so on. Let $m_j=|M_j|$, counted with multiplicity. Put $M_{rj}=M_j$ and pass down the chain. For $i<r$ the piece $M_{ij}$ comes from $M_{(i+1)j}$ by subtracting $1$ from every element if step $i+1$ is a doubling. If step $i+1$ is $a_{i+1}=a_i+a_k$, remove from the pieces the elements of $S_k$, one by one: each element is taken from the piece with the largest $j$ that holds it.

The multiset $S_i$ records which powers of two the number $a_i$ is made of when the chain is read as a sum with no carries. A doubling shifts every power up by one, and an addition joins two multisets. The pieces $M_{ij}$ follow the $t+1$ one bits of $n$ back down the chain. First the cut itself has to exist. Sort $S_r$ as $x_1\le x_2\le\cdots$ and let $P_q$ be the sum of $2^{x_1},\dots,2^{x_q}$. For $y\le e_t$ the elements below $y$ have a sum $\equiv n\equiv0$ modulo $2^y$. Suppose $P_q<2^{e_t}$. If $x_{q+1}>e_t$, then $P_q\equiv n\equiv2^{e_t}$ modulo $2^{e_t+1}$, which is false. So $x_{q+1}\le e_t$, and $P_q$ is the sum of the elements below $x_{q+1}$ plus some copies of $2^{x_{q+1}}$, a multiple of $2^{x_{q+1}}$. Hence $P_q+2^{x_{q+1}}\le2^{e_t}$, and the partial sums reach $2^{e_t}$ exactly. Remove $M_t$ and repeat with $n-2^{e_t}$. Each step of the chain at most doubles the size of the multiset, so $|S_r|\le2^f$ with $f=r-d$, and every piece has $m_j\le2^f-t$.

Take the star chain $1,2,3,6,12,24,27$ for $n=27=2^4+2^3+2^1+2^0$, so $t=3$ and $(e_0,e_1,e_2,e_3)=(4,3,1,0)$. Steps $1,3,4,5$ are doublings and step $2$ ($3=2+1$) and step $6$ ($27=24+3$) are additions, so $d=4$ and $(d_0,\dots,d_6)=(0,1,1,2,3,4,4)$. The multisets are $S_0=\{0\}$, $S_1=\{1\}$, $S_2=\{1,0\}$, $S_3=\{2,1\}$, $S_4=\{3,2\}$, $S_5=\{4,3\}$ and $S_6=S_5\uplus S_2=\{4,3,1,0\}$. The pieces are single elements, $M_0=\{4\}$, $M_1=\{3\}$, $M_2=\{1\}$, $M_3=\{0\}$, so $m_j=1$ for all $j$. Passing down the chain gives the table.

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

The pieces cannot wander: where an element can sit is controlled by the number of doublings so far and by the size of its piece.

**Lemma C4.4.6.3.18 (the position of the pieces, TAOCP eqs. 4.6.3-(39) to (42) and Lemma 4.6.3K).** With the notation above, every $x\in M_{ij}$ satisfies $e_j+d_i-d\ge x>e_j+d_i-d-m_j$ (eq. (40)). The number $d_i$ is the largest element of $S_i$, and it lies in $M_{i0}$ (eq. (41)). Consequently, if an integer $x$ lies in both $M_{ij}$ and $M_{uv}$, then $-m_v<(e_j-e_v)-(d_u-d_i)<m_j$ (Lemma K, eq. (42)).

Node: Lemma 4.6.3K · Lean: not yet stated

*Proof.* The proof starts from a fact about powers of two and then goes down the chain, since doublings shift an entire piece and additions only remove elements. The fact: if $m$ powers of two have the sum $2^e$ and the smallest of them is $2^x$, then $e-x\le m-1$. For $m=1$ the element is $2^e$. For $m>1$ the smallest exponent $x$ occurs an even number of times, because $2^e$ is a multiple of $2^{x+1}$. Replace two copies of $2^x$ by $2^{x+1}$. This leaves $m-1$ elements with the same sum and a smallest exponent $x'$ with $x\le x'\le x+1$. By induction $e-x'\le m-2$, so $e-x\le m-2+(x'-x)\le m-1$. Now let $x\in M_{rj}=M_j$. No element exceeds $e_j$, and the fact gives $x\ge e_j-m_j+1$. So $e_j\ge x>e_j-m_j$, which is (39), and it is (40) for $i=r$ because $d_r=d$. Now go down. If step $i+1$ is a doubling, the elements of $M_{ij}$ are those of $M_{(i+1)j}$ minus $1$ and $d_i=d_{i+1}-1$, so both bounds drop by $1$ together. If step $i+1$ is an addition, then $d_i=d_{i+1}$ and $M_{ij}\subseteq M_{(i+1)j}$, so the bounds stay. This proves (40). For Lemma K, take $x$ in both $M_{ij}$ and $M_{uv}$. From $x\le e_v+d_u-d$ and $x>e_j+d_i-d-m_j$ it follows that $(e_j-e_v)-(d_u-d_i)<m_j$. From $x\le e_j+d_i-d$ and $x>e_v+d_u-d-m_v$ it follows that $-m_v<(e_j-e_v)-(d_u-d_i)$. For (41): a doubling raises every element and $d_i$ by $1$, and an addition $S_{i+1}=S_i\uplus S_k$ adds elements at most $d_k\le d_i$, so $d_i=\max S_i$ by induction. The largest element $d$ of $S_r$ lies in $M_0$, which takes the largest elements. Going down, a doubling keeps the claim. At an addition $a_{i+1}=a_i+a_k$, let $c_i\ge1$ and $c_k$ be the numbers of copies of $d_i$ in $S_i$ and $S_k$, and let the piece $M_{(i+1)0}$ hold $c_0$ of the $c_i+c_k$ copies. The removal takes $c_k$ copies, from the other pieces first, so $M_{i0}$ keeps $c_0-\max(0,c_k-(c_i+c_k-c_0))=\min(c_0,c_i)\ge1$ copies. $\blacksquare$

In the example, $x=3$ lies in $M_{51}$ and $M_{61}$ and nowhere else, with $(e_1-e_1)-(d_6-d_5)=0$, which lies inside $(-1,1)$ as Lemma K requires. A program that builds the pieces by the rule of the definition for all $409113$ star chains of length $1$ to $9$ finds that every chain satisfies the cut, (40), (41) and Lemma K.

With the position of the pieces under control, a number whose one bits are far apart cannot have a short star chain.

**Theorem C4.4.6.3.19 (Hansen's theorem on star chains, TAOCP Theorem 4.6.3H, eq. 4.6.3-(43)).** Let $n=2^{e_0}+\dots+2^{e_t}$ with $e_0>\dots>e_t\ge0$ and $t\ge1$. Put $m=2^{\lfloor3.271(t-1)\rfloor}-t$. If $e_0>2e_1+2.271(t-1)$ and $e_{i-1}\ge e_i+2m$ for $1\le i\le t$, then $l^*(n)=e_0+t$.

Node: Theorem 4.6.3H · Lean: not yet stated

The binary chain is a star chain with $e_0+t$ steps, so only the bound $l^*(n)\ge e_0+t$ is at stake. The conditions say that the one bits are far apart. Then Lemma K keeps the pieces of different one bits apart, and each of the $t$ lower bits must enter the chain at a small step of its own. A chain with at most $t-1$ small steps cannot do that.

*Proof.* For $t\le2$ the claim holds with no condition on the gaps, by the lemma on lower bounds and by Theorem B, since the binary chain is a star chain. Let $t\ge3$, so $m\ge2^6-3$, and suppose that a star chain for $n$ has length $r\le e_0+t-1$. Use the notation of the definition above. The chain has $s=r-e_0\le t-1$ small steps, so $f\le\lfloor3.271(t-1)\rfloor$ by Corollary A, and $m_j\le2^f-t\le m$ for every $j$.

Step 1 (no carry into the top piece). By (40) every element of $M_{i0}$ exceeds $e_0+d_i-d-m$, and the pieces with $j\ge1$ add up to at most $\sum_{j\ge1}2^{e_j+d_i-d}<2^{e_1+d_i-d+1}$, which is at most $2^{e_0+d_i-d-m+1}$ since $e_0\ge e_1+2m$. The sum over $M_{i0}$ is positive by (41), and it is a multiple of that power, or the power is at most $1$ and the other pieces are empty. In both cases the sum over $M_{i0}$ has the same leading bit as $a_i$, and
$$a_i\ge\sum_{x\in M_{i0}}2^x\ge2^{\lambda(a_i)}.\qquad(44)$$

Step 2 (where bit $j$ enters). Fix $j$ with $1\le j\le t$. The piece $M_{0j}$ is empty and $M_{rj}=M_j$ is not, so there is a first step $i$ with $M_{ij}$ not empty. Step $i$ is not a doubling, since a doubling would make $M_{(i-1)j}$ not empty. So $a_i=a_{i-1}+a_u$ with $u<i-1$, and every element of $M_{ij}$ was removed when passing to $M_{(i-1)j}$, so it lies in $S_u$. Take $x_j\in M_{ij}$. It lies in some $M_{uv}$.

Step 3. $d_i-d_u>m$ (eq. (45)). Otherwise Lemma K for $x_j$ in $M_{ij}$ and $M_{uv}$ gives $-2m<e_j-e_v<m$, so $|e_j-e_v|<2m$ and $v=j$, because distinct exponents differ by at least $2m$. But $M_{uj}$ is empty since $u<i$.

Step 4 (step $i$ is small). No element $x$ of $S_u$ lies in $M_{i0}$: if it did, with $x\in M_{uv}$, Lemma K would give $(e_0-e_v)+(d_i-d_u)<m_0\le m$, which is false since $e_0\ge e_v$ and $d_i-d_u>m$. So the passage from $M_{i0}$ to $M_{(i-1)0}$ removes nothing, $M_{(i-1)0}=M_{i0}$, and by (44) $a_{i-1}\ge\sum_{x\in M_{i0}}2^x\ge2^{\lambda(a_i)}$. So $\lambda(a_{i-1})=\lambda(a_i)$. The same argument shows that every $x\in S_u$ has $x\le e_1+d_i-d$: such an $x$ lies in some $M_{ij'}$ with $j'\ge1$, so (40) bounds it.

Step 5 (all of $S_u$ is in the top piece). Suppose $x\in S_u$ lies in $M_{uv}$ with $v\ge1$. Since $x\ge0$, (40) gives $e_1\ge e_v\ge d-d_u$. Now $e_0=\lambda(n)=r-s=d+f-s\le d+2.271s\le d+2.271(t-1)\le e_1+d_u+2.271(t-1)$. The hypothesis $e_0>2e_1+2.271(t-1)$ then gives $d_u>e_1$. But $d_u\in S_u$ by (41), and Step 4 gives $d_u\le e_1+d_i-d\le e_1$. This is a contradiction. So $v=0$, and (40) for $M_{u0}$ gives
$$e_0+d_u-d\ge x_j>e_0+d_u-d-m_0.\qquad(46)$$

Step 6 (different bits, different steps). Suppose two bits $j<j'$ enter at the same step $i$. Both $x_j$ and $x_{j'}$ satisfy (46) with the same $u$, so $|x_j-x_{j'}|<m$. But (40) for $M_{ij}$ and $M_{ij'}$ gives $x_j-x_{j'}>(e_j-e_{j'})-m_j\ge2m-m=m$. This is a contradiction.

So the $t$ bits enter at $t$ different small steps, while the chain has at most $t-1$ small steps. $\blacksquare$

No search can test this theorem, because the smallest numbers that satisfy its hypotheses with $t\ge3$ have $e_0=493$, hence about $500$ bits. A concrete number shows that the hypotheses can be met together with the conclusion of the next theorem. Take $x=2^{1100}+1$, $y=2^{2300}+1$ and $A=6807$. Then $n=2^{6807}+xy=2^{6807}+2^{3400}+2^{2300}+2^{1100}+1$, with $t=4$ and exponents $6807,3400,2300,1100,0$. Here $m=2^{\lfloor3.271\cdot3\rfloor}-4=2^9-4=508$, so $2m=1016$. The gaps $3407,1100,1200,1100$ are all at least $1016$, and $e_0=6807>2\cdot3400+2.271\cdot3=6806.813$. So $l^*(n)=6807+4=6811$. The next theorem gives a chain for the same $n$ with only $6810$ steps, so $l(n)<l^*(n)$.

**Theorem C4.4.6.3.20 (Hansen's product construction, TAOCP Theorem 4.6.3F, eq. 4.6.3-(47)).** If $x,y\ge1$, $\lambda(x)+\lambda(y)\le A$, then $l(2^A+xy)\le A+\nu(x)+\nu(y)-1$.

Node: Theorem 4.6.3F · Lean: not yet stated

The chain combines the binary method for $y$ with a factor-style use of $x$: one builds $x$ once, early, from partial sums of its bits, and then adds it once for each one bit of $y$. Write $x=2^{x_1}+\dots+2^{x_u}$ and $y=2^{y_1}+\dots+2^{y_v}$ with $x_1>\dots>x_u\ge0$, $y_1>\dots>y_v\ge0$, and put $y_{v+1}=0$.

*Proof.* The chain has two stages. Stage 1: write $2^1,2^2,\dots,2^{A-y_1}$. After each power $2^{x_i}$ with $i\ge1$, $i<u$, insert the partial sum of $x$ taken from the low end, $2^{x_u}+2^{x_{u-1}}+\dots+2^{x_i}$. This needs the powers up to $2^{x_1}$ only, and $x_1\le A-y_1$ because $\lambda(x)+\lambda(y)\le A$. Each inserted partial sum is the previous partial sum plus a power of two already written, so it is a legal step. The last partial sum is $x$. Stage 1 has $(A-y_1)+(u-1)$ steps. Stage 2 has $v$ rounds. Let $c$ be the last entry of stage 1, which is $2^{A-y_1}$. In round $i$ add $x$ to $c$, then double the result $y_i-y_{i+1}$ times. The claim is that after round $i$ the value is $2^{A-y_{i+1}}+x\sum_{j\le i}2^{y_j-y_{i+1}}$. For $i=1$: $(2^{A-y_1}+x)2^{y_1-y_2}=2^{A-y_2}+x2^{y_1-y_2}$. From round $i-1$ to $i$: $\bigl(2^{A-y_i}+x\sum_{j<i}2^{y_j-y_i}+x\bigr)2^{y_i-y_{i+1}}$, which is the claim because the added $x$ is the term $j=i$. After round $v$ the value is $2^A+x\sum_j2^{y_j}=2^A+xy$. Each round has $1+(y_i-y_{i+1})$ steps, so stage 2 has $v+y_1$ steps. The total is $(A-y_1)+(u-1)+v+y_1=A+\nu(x)+\nu(y)-1$. The chain is valid but may not be ascending; sorting and deleting repeats gives an ascending chain that is not longer. $\blacksquare$

Take $x=5$, $y=6$, $A=6$, so $x=2^2+2^0$ and $y=2^2+2^1$. Stage 1 writes $2,4,8,16$ ($A-y_1=4$) and inserts the partial sum $5=4+1$ after $4$. In stage 2, round $1$ adds $5$ to $16$ to get $21$ and doubles once to $42$ ($y_1-y_2=1$), and round $2$ adds $5$ to get $47$ and doubles once ($y_2-y_3=1$) to $94$. The chain, sorted, is $1,2,4,5,8,16,21,42,47,94$. It has length $9=6+2+2-1$, and indeed $2^6+5\cdot6=94$. The binary method needs $\lambda(94)+\nu(94)-1=6+5-1=10$ steps, so the construction saves one product.

For the number of the previous example, $x=2^{1100}+1$, $y=2^{2300}+1$ and $A=6807$ satisfy $\lambda(x)+\lambda(y)=3400\le A$, so $l(n)\le6807+2+2-1=6810$. Building the chain by the construction gives a valid chain that ends at $n$ and has exactly $6810$ steps. Together with the previous theorem, $l(n)\le6810<6811=l^*(n)$, so a star chain cannot be as short as the best chain for this $n$.

Theorem F beats star chains by a margin that comes from a different kind of structure, in which a summand is allowed to be an older marked entry. The next definition names the class.

**Definition C4.4.6.3.21 (the $l^0$-chains, TAOCP text before Theorem 4.6.3G).** An $l^0$-chain is an addition chain in which some entries are marked (underlined) and each entry $a_i$ is $a_j+a_k$ where $a_j$ is the largest marked entry less than $a_i$. The least length of an $l^0$-chain for $n$ is $l^0(n)$. Every star chain is an $l^0$-chain with all entries marked, and every $l^0$-chain is a chain, so $l(n)\le l^0(n)\le l^*(n)$.

The chain $1,2,4,5,8,13$ with marks on $1,2,4,8,13$ is an $l^0$-chain: $2=1+1$, $4=2+2$, $5=4+1$ (largest mark below $5$ is $4$), $8=4+4$ (largest mark below $8$ is $4$), $13=8+5$ (largest mark below $13$ is $8$). So $l^0(13)\le5$.

The $l^0$-chains are what makes Mersenne numbers manageable.

**Theorem C4.4.6.3.22 (Hansen, TAOCP Theorem 4.6.3G).** $l^0(2^n-1)\le n-1+l^0(n)$.

Node: Theorem 4.6.3G · Lean: not yet stated

Brauer proved in 1939 the bound (50), $l^*(2^n-1)\le n-1+l^*(n)$. Theorem G is the same bound with $l^0$ in place of $l^*$ on both sides, and it reaches further toward the conjecture (49): since $l\le l^0$, the conjecture follows for every $n$ with $l^0(n)=l(n)$, and since $l^0\le l^*$, this covers every $n$ with $l^*(n)=l(n)$ and possibly more. Section 4.6.3 leaves the proof of (50) to exercise 4.6.3-23. The proof below builds a chain for $2^n-1$ from a chain for $n$ in two families: the numbers $2^{a_i}-1$, which mirror the chain for $n$, and the shifts that fill the gaps between marked entries.

*Proof.* Let $1=a_0,\dots,a_r=n$ be an $l^0$-chain of length $l^0(n)$, and let $1=b_0<b_1<\dots<b_t=n$ be its marked entries (the last entry may be marked). Build a list of two families. Family (a): the $r+1$ numbers $2^{a_i}-1$, marked exactly when $a_i$ is marked. Family (b): the numbers $2^h(2^{b_j}-1)$ for $0\le j<t$ and $1\le h\le b_{j+1}-b_j$, all marked. Family (b) has $\sum_j(b_{j+1}-b_j)=n-1$ numbers. Sort the union in ascending order. The first entry is $1=2^{a_0}-1$ and the list has $r+n$ entries, so its length is $r+n-1=n-1+l^0(n)$. It remains to show that each entry is the sum of two earlier ones, one of them the largest marked entry below it. A number $2^h(2^{b_j}-1)$ of family (b) with $h=1$ is twice $2^{b_j}-1$, which is marked and is the largest marked entry below it. With $h>1$ it is twice the number with $h-1$ of the same family, which is marked and just below it. Now let $a_i=b_\mu+a_k$ in family (a), where $b_\mu$ is the largest marked entry below $a_i$. Then $a_k=a_i-b_\mu\le b_{\mu+1}-b_\mu$, so $2^{a_k}(2^{b_\mu}-1)=2^{a_i}-2^{a_k}$ lies in family (b). It is marked, and it is the largest marked entry below $2^{a_i}-1$. Also $2^{a_i}-1=(2^{a_i}-2^{a_k})+(2^{a_k}-1)$, and $2^{a_k}-1$ is in family (a) because $a_k$ is an earlier entry of the chain. $\blacksquare$

For the $l^0$-chain of the previous example, $n=13$ and the marks are $b=(1,2,4,8,13)$, so $l^0(2^{13}-1)\le12+5=17$. The two families give (a) $1,3,15,31,255,8191$, and (b) $2\cdot1=2$ for $j=0$, then $2\cdot3=6$ and $4\cdot3=12$ for $j=1$ ($b_2-b_1=2$), then $2\cdot15,\dots,16\cdot15$ for $j=2$ ($b_3-b_2=4$), then $2\cdot255,\dots,32\cdot255$ for $j=3$ ($b_4-b_3=5$). Sorted, the list is $1,2,3,6,12,15,30,31,60,120,240,255,510,1020,2040,4080,8160,8191$. It has $17$ steps, and each entry is the sum of two earlier ones, so it is a valid chain for $8191$. The binary method for $8191=2^{13}-1$ needs $12+13-1=24$ steps.

One last point of view on chains is a graph one, and it explains why some chains of the same length come in pairs.

**Definition C4.4.6.3.23 (the graph of a chain and its reduced form, TAOCP eqs. 4.6.3-(52), (53)).** The graph of an addition chain has a vertex for each entry $a_i$ and, for each step $a_i=a_j+a_k$ (one fixed choice of $j,k$ per step), an arc from $a_j$ to $a_i$ and an arc from $a_k$ to $a_i$. If $j=k$ the two arcs are parallel. The reduced graph is obtained by repeating two rules: delete a vertex of out-degree $0$ other than the last (a useless step), and delete a vertex $v$ of out-degree $1$ by joining each of its incoming arcs directly to the successor of $v$. Two chains are equivalent if they have the same reduced graph.

Take the chain $1,2,4,6,10,20,26,52,78$ and choose $2=1+1$, $4=2+2$, $6=4+2$, $10=6+4$, $20=10+10$, $26=20+6$, $52=26+26$, $78=52+26$. The vertex $20$ has one outgoing arc (to $26$) and $52$ has one (to $78$). Deleting them gives the reduced graph with vertices $1,2,4,6,10,26,78$ and arcs: $1\to2$ twice, $2\to4$ twice, $4\to6$, $2\to6$, $6\to10$, $4\to10$, $10\to26$ twice (from $20=10+10$), $6\to26$, and $26\to78$ three times (from $52=26+26$ and the direct arc). That is $14$ arcs and $7$ vertices.

**Theorem C4.4.6.3.24 (length, paths and duality, TAOCP eq. 4.6.3-(53) and the text after it).** (a) In the reduced graph every vertex except the source $1$ has in-degree at least $2$ and every vertex except the sink has out-degree at least $2$. (b) The label of each vertex equals the number of directed paths from the source to it, and the length of the chain, with useless steps removed, is (number of arcs) $-$ (number of vertices) $+1$. (c) Reverse all arcs and label each vertex by the number of directed paths from the old sink. The result is the reduced graph of a chain for the same $n$, of the same length. It is called a dual of the original chain.

The graph forgets the order of the additions inside a sum with several terms: a vertex with three incoming arcs may be computed as $(a+b)+c$, $(a+c)+b$ or $(b+c)+a$, and each choice is a different chain with the same graph. Duality rests on counting paths, because the length is a function of the numbers of arcs and vertices, and reversal changes neither.

*Proof.* (b) The source has label $1$ and one path. For a vertex $v=a_i$ with the fixed step $a_i=a_j+a_k$ the paths into $v$ are the paths into $a_j$ followed by one arc, and the paths into $a_k$ followed by one arc, so the number of paths is $a_j+a_k=a_i$ by induction on $i$. Deleting a vertex of out-degree $1$ with its incoming arcs joined to its successor keeps the number of paths between any two other vertices. Deleting a useless vertex keeps them too. So the labels still count the paths. For the length: a vertex with in-degree $p$ is built by $p-1$ additions, and the source has no addition. The sum of $p_v-1$ over the vertices other than the source is (arcs) $-$ (vertices) $+1$. (a) A vertex of out-degree $1$ or $0$ was deleted, except the sink, and a vertex that stays other than the source has in-degree at least $2$, because each step has two summands. (c) The reversed graph has one source (the old sink) and one sink (the old source), no cycle, and the degree conditions of (a) swapped. A topological order of it lists the vertices so that a vertex with in-degree $p$ can be expanded into $p-1$ additions. This is an addition chain. The number of paths from the new source to the new sink is the number of paths in the original graph, that is $n$. The numbers of arcs and vertices do not change, so by (b) the length is the same. $\blacksquare$

In the graph above the path counts from the old sink $78$ are $78\mapsto1$, $26\mapsto3$, $10\mapsto6$, $6\mapsto9$, $4\mapsto15$, $2\mapsto39$, $1\mapsto78$. The reversed graph is a graph for $78$ again. One chain for it, with each vertex expanded in topological order, is $1,2,3,6,9,15,30,39,78$: it is a star chain of length $8$, equal to the length $14-7+1=8$ of the original. A second chain, $1,2,3,6,9,18,27,29,58$, has a reduced graph with vertices $1,2,3,9,29,58$ and $13$ arcs. Its path counts from the sink are $58\mapsto1$, $29\mapsto2$, $9\mapsto6$, $3\mapsto18$, $2\mapsto20$, $1\mapsto58$, and a dual chain is $1,2,4,6,12,18,20,40,58$, of length $13-6+1=8$.

All of these results describe $l(n)$ without giving a formula, and none is known, so the function is studied through tables; two sequences summarise them.

**Definition C4.4.6.3.25 (the numbers c(r) and d(r), TAOCP text after eq. 4.6.3-(47)).** For $r\ge0$ let $c(r)$ be the smallest $n$ with $l(n)=r$ and let $d(r)$ be the number of $n$ with $l(n)=r$.

Computing $l(n)$ for every $n\le1200$ by the search of Algorithm C4.4.6.3.34 gives the table below. The values $c(r)$ for $r\le14$ all lie below $1200$, so the search finds them with certainty. The values $d(r)$ for $r\le10$ are exact too, because every $n$ with $l(n)\le10$ is at most $2^{10}=1024$ (the lemma on lower bounds).

| $r$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $c(r)$ | 2 | 3 | 5 | 7 | 11 | 19 | 29 | 47 | 71 | 127 | 191 | 379 | 607 | 1087 |
| $d(r)$ | 1 | 2 | 3 | 5 | 9 | 15 | 26 | 44 | 78 | 136 | | | | |

The ratios $c(r)/c(r-1)$ for $r=2,\dots,14$ are $1.5,1.67,1.4,1.57,1.73,1.53,1.62,1.51,1.79,1.5,1.98,1.6,1.79$. The sequence $c$ does not follow $c(r-1)+c(r-2)$ closely: $c(12)=379$ but $c(11)+c(10)=318$. Theorem D applied to $n=c(r)$ gives $r/\lg c(r)\to1$, so $c(r)^{1/r}\to2$, which means that the Fibonacci-like growth of the first terms does not last. The value $c(15)$ lies beyond the range of $n\le1200$.

The same values confirm the theorems on few one bits. For all $n\le1200$: $l(n)=\lambda(n)+\nu(n)-1$ for every $n$ with $\nu(n)\le2$; $l(n)=\lambda(n)+2$ for all $147$ numbers with $\nu(n)=3$ (Theorem B); for the $260$ numbers with $\nu(n)=4$, $l(n)=\lambda(n)+2$ exactly in the four cases of Theorem C and never more than $\lambda(n)+3$; and $l(n)\ge\lambda(n)+3$ for all $729$ numbers with $\nu(n)\ge5$. The inequality $\nu(n)\le2^{l(n)-\lambda(n)}$ of exercise 4.6.3-29 also holds for every $n\le1200$. The values $0,1,2,3,4$ of $l(n)-\lambda(n)$ occur $11,53,268,677,191$ times.

A last formula arranges the table so that its exceptions stand out: it compares $l(n)$ with the two ways that the factor method and the step from $n-1$ could produce $n$.

**Definition C4.4.6.3.26 (the formula for a table of l(n), TAOCP eq. 4.6.3-(48)).** For $n\ge2$ put $l_n=\infty$ if $n$ is prime, and $l_n=l(p)+l(n/p)$ if $p$ is the smallest prime that divides $n$. Define $\delta_n=\min(l(n-1)+1,l_n)-l(n)$. For $2\le n\le1000$ the value $\delta_n$ is $0$ or $1$, and it is $1$ for $105$ numbers $n$.

For $n=23$: $23$ is prime, so $l_{23}=\infty$ and the minimum is $l(22)+1=7$. Since $l(23)=6$, $\delta_{23}=1$, and $23$ is the least $n$ with $\delta_n=1$. For $n=45$: $p=3$, $l_{45}=l(3)+l(15)=2+5=7=l(45)$, and $l(44)+1=8$, so $\delta_{45}=0$. The first five numbers with $\delta_n=1$ are $23,43,59,77,83$. The claim about $n\le1000$ rests on the values of $l$ found for all $n\le1000$ and says nothing about $n>1000$.

The table also shows the function in motion. It is not monotone: the first $n$ with $l(n)<l(n-1)$ are $8,12,16,20,24,30,32,\dots$ (for example $l(7)=4$ and $l(8)=3$). It is smooth over long runs: $l(n)=12$ for every $n$ with $705\le n\le718$, and the longest run of equal values below $1200$ has $24$ numbers, all with $l(n)=13$. It is not always true that $l(2n)=l(n)+1$: for $n=191$ one finds $l(191)=11=l(382)$, and among the $n\le600$, for which the table gives $l(2n)$, the number $191$ is the only $n$ with $l(2n)=l(n)$. The chain $1,2,4,8,16,17,33,50,83,166,332,382$ has $11$ steps and is a star chain, so $l^*(382)=11$ as well.

The most important open question about the function is the one about Mersenne numbers. The statement (49), $l(2^n-1)\le n-1+l(n)$ (the Scholz-Brauer conjecture), is open in general. By Theorem G it holds for every $n$ with $l^0(n)=l(n)$, through the chain $l(2^n-1)\le l^0(2^n-1)\le n-1+l^0(n)=n-1+l(n)$, and Section 4.6.3 reports a computation by Clift that gives $l(2^n-1)=n-1+l(n)$ for $1\le n\le64$. For $n\le10$ the equality can be read off from the search values:

| $n$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| $l(2^n-1)$ | 2 | 4 | 5 | 7 | 8 | 10 | 10 | 12 | 13 |
| $n-1+l(n)$ | 2 | 4 | 5 | 7 | 8 | 10 | 10 | 12 | 13 |

Brauer's inequality (50) for star chains is exercise 4.6.3-23. Clift also found that $l(n)<l^0(n)$ for $n=5784689$, so Theorem G does not settle (49) there, and this is the smallest $n$ for which (49) is still in doubt.

### Algorithms and programs

The methods of the section differ in which bits or factors of $n$ they use, and each one is a recipe for a chain. The first is the binary method, in the direction that reads the bits from the low end.

**Algorithm C4.4.6.3.27 (the right-to-left binary method, TAOCP Algorithm 4.6.3A).** Input: an element $x$ of a set with an associative product, and an integer $n\ge1$. Output: $x^n$.

Node: Algorithm 4.6.3A · Lean: `TAOCP.S4_6_3.algA`, `TAOCP.S4_6_3.algA_pow`, `TAOCP.S4_6_3.algA_count`, `TAOCP.S4_6_3.algA_final_z`

The method keeps a running square $z=x^{2^i}$ and a partial answer $y$ that is the product of the squares at the one bits seen so far, and it reads the bits of $n$ from the low end.

```text
m <- n; y <- none; z <- x
loop:
    if m is odd:
        y <- z if y = none, else y * z
    m <- floor(m / 2)
    if m = 0: return y
    z <- z * z
```

Write $y_e$ and $z_e$ for the exponents of $x$ held in $y$ and $z$, with $y_e=0$ while $y$ is nothing. The loop keeps the invariant that before each test of $m$, $n=y_e+m\,z_e$. It holds at the start since $y_e=0$, $z_e=1$, $m=n$. If $m$ is odd the update $y_e\mapsto y_e+z_e$, $m\mapsto(m-1)/2$, $z_e\mapsto2z_e$ keeps $y_e+mz_e$ equal to $n$, because $(y_e+z_e)+\frac{m-1}2\cdot2z_e=y_e+mz_e$. If $m$ is even the update $m\mapsto m/2$, $z_e\mapsto2z_e$ keeps it. The value $m$ falls to $0$ after $\lambda(n)+1$ rounds, and then $y_e=n$.

For $n=45$ the run is:

| $m$ before | bit | $y_e$ after | $z_e$ after |
|---|---|---|---|
| 45 | 1 | 1 | 2 |
| 22 | 0 | 1 | 4 |
| 11 | 1 | 5 | 8 |
| 5 | 1 | 13 | 16 |
| 2 | 0 | 13 | 32 |
| 1 | 1 | 45 | (not formed) |

The value $z$ is squared once per round except the last, which is $\lambda(n)$ products. The partial answer is multiplied once per one bit, except the first one bit, where $y$ is assigned and no product is made. That is $\nu(n)-1$ products, and the total is $\lambda(n)+\nu(n)-1$. For $n=45$ this is $5+4-1=8$, as the table shows: five squarings (the $z_e$ values $2,4,8,16,32$) and three products ($1\to5$, $5\to13$, $13\to45$). If $y$ starts as $1$ and the first product is made, the count is $\lambda(n)+\nu(n)=9$.

The same count arises from the opposite direction, and that direction has a practical advantage.

**Algorithm C4.4.6.3.28 (the left-to-right binary method, added by C4).** Input and output as above.

Node: 4.6.3-alg-left-right · Lean: not yet stated

The method reads the bits of $n$ from the high end. Every product that is not a squaring multiplies by the fixed element $x$, which helps when a product by $x$ is cheaper than a general product, for example when $x$ is a small integer in multiple-precision work.

```text
y <- x
for each bit b of n after the leading 1, from high to low:
    y <- y * y
    if b = 1: y <- y * x
return y
```

After the bits $b_1b_2\dots b_j$ of $n$ (with $b_1=1$) have been read, $y=x^{v_j}$ with $v_j=(b_1\dots b_j)_2$. This is the invariant: the step $v_{j+1}=2v_j+b_{j+1}$ is exactly the squaring followed by the optional product by $x$, and after the last bit $v=n$. The loop has $\lambda(n)$ rounds, so it stops.

For $n=45=(101101)_2$, with the exponent of $x$ held in $y$, the run is:

| bit read | after squaring | after product by $x$ |
|---|---|---|
| 0 | 2 | 2 |
| 1 | 4 | 5 |
| 1 | 10 | 11 |
| 0 | 22 | 22 |
| 1 | 44 | 45 |

There are $\lambda(n)$ squarings and $\nu(n)-1$ products by $x$, so $\lambda(n)+\nu(n)-1$ products. For $45$ this is $5+3=8$. The two binary methods have the same cost and different exponents: $1,2,4,5,10,11,22,44,45$ here, a star chain, against the exponents $1,2,4,8,16,32$ and $1,5,13,45$ of the right-to-left method.

The binary methods ignore the factors of $n$, and the next method uses them.

**Algorithm C4.4.6.3.29 (the factor method, TAOCP text before Theorem 4.6.3A).** Input: $n\ge1$. Output: a number $F(n)$ of products and, by the recursion, a chain.

Node: 4.6.3-alg-factor · Lean: not yet stated

Set $F(1)=0$. If $n$ is prime, $F(n)=F(n-1)+1$: compute $x^{n-1}$ and multiply by $x$. If $n$ is not prime, let $p$ be its least prime factor and put $F(n)=F(p)+F(n/p)$: compute $y=x^p$ and then raise $y$ to the power $n/p$ by the same method. The chain of $F(n)$ steps is the chain of $p$ followed by the chain of $n/p$ with each entry multiplied by $p$.

```text
factorchain(n):
    if n = 1: return [1]
    if n is prime: return factorchain(n - 1) followed by n
    p <- least prime factor of n
    return factorchain(p) followed by p * b for each b > 1 in factorchain(n / p)
```

Every call builds a chain, by the factor inequality $l(pq)\le l(p)+l(q)$ and the step from $n-1$ to $n$, so $F(n)\ge l(n)$ for every $n$. The recursion stops because the arguments fall.

For $n=45$ the calls are:

| call | rule | value |
|---|---|---|
| $F(2)$ | prime, $F(1)+1$ | 1 |
| $F(3)$ | prime, $F(2)+1$ | 2 |
| $F(4)$ | $2\cdot2$, $F(2)+F(2)$ | 2 |
| $F(5)$ | prime, $F(4)+1$ | 3 |
| $F(15)$ | $3\cdot5$, $F(3)+F(5)$ | 5 |
| $F(45)$ | $3\cdot15$, $F(3)+F(15)$ | 7 |

The chain of $15$ is $1,2,3$ followed by $3\times(2,4,5)$, that is $1,2,3,6,12,15$. The chain of $45$ is $1,2,3$ followed by $3\times(2,3,6,12,15)$: $1,2,3,6,9,18,36,45$. It has $7$ steps, so the factor method gains one product on the binary methods, which need $8$.

Each call does one prime test or one least-factor search. The recursion has at most $2\lambda(n)$ levels below the first call, by induction on $n$. The calls for $2$ and $3$ have depths $1$ and $2$. A composite $n$ calls on parts at most $n/2$, so its depth is at most $1+2(\lambda(n)-1)$. An odd prime $n\ge5$ calls on the even composite $n-1$, whose parts are at most $(n-1)/2$, so its depth is at most $2+2(\lambda(n)-1)=2\lambda(n)$. The bound is reached, for example at $n=7$ (calls $7,6,3,2,1$), so it cannot be lowered to $\lambda(n)$. The method is not optimal. For $n=23$ the recursion gives $F(23)=F(22)+1$, $F(22)=F(2)+F(11)=1+5$ and $F(23)=7$, while $l(23)=6$, by the chain $1,2,4,5,9,18,23$ that has no factor structure. Among $n\le50$ the factor method is worse than $l(n)$ exactly for $n=23,33,43,46,47,49$, as the table below shows.

Binary methods use the bits and the factor method uses the factors, and the $m$-ary method trades more stored values against fewer multiplications.

**Algorithm C4.4.6.3.30 (the $2^k$-ary chain, TAOCP eq. 4.6.3-(4)).** Input: $n\ge2^k$ and $k\ge1$. Output: an addition chain for $n$ of length at most $2^k-2+(k+1)t$, where $t+1$ is the number of base-$2^k$ digits of $n$.

Write $n$ in base $m=2^k$ as digits $g_0g_1\dots g_t$ with $g_0\ne0$.

```text
chain <- [1, 2, ..., m - 1]; c <- g_0
for j = 1 to t:
    repeat k times: c <- 2c; append c to chain
    if g_j != 0: c <- c + g_j; append c to chain
return chain, sorted, with repeats removed     # its last entry is c = n
```

Before the digit $g_j$ is read, $c=(g_0\dots g_{j-1})_m$. Doubling $k$ times multiplies by $2^k=m$, and adding $g_j<m$ gives $(g_0\dots g_j)_m$, so the invariant is kept. The summand $g_j$ is in the first row, so each added entry is a sum of two earlier ones, and the chain stops after $t$ digits.

For $n=1000$, $k=2$, $m=4$ the digits are $3,3,2,2,0$ since $1000=3\cdot256+3\cdot64+2\cdot16+2\cdot4+0$. The first row is $1,2,3$ and $c=3$. Digit $3$: $6,12$, then $15$. Digit $2$: $30,60$, then $62$. Digit $2$: $124,248$, then $250$. Digit $0$: $500,1000$. The chain is $1,2,3,6,12,15,30,60,62,124,248,250,500,1000$ with $13$ steps. The bound is $2+3\cdot4=14$, and the missing addition for the digit $0$ saves one. The binary method needs $9+6-1=14$. For $k=3$ the digits are $1,7,5,0$ and the chain has $15$ steps.

The first row has $m-2$ steps, and each later digit costs $k$ doublings and at most one addition, so the length is at most $m-2+(k+1)t$. For $k=1,2,3,4$ and $2^k\le n<6000$ the chain is valid and its length is within $(1+1/k)\lg n+2^k-2$.

The power tree builds one chain for every $n$ at once, by sharing prefixes.

**Algorithm C4.4.6.3.31 (the power tree, TAOCP text after eq. 4.6.3-(4)).** Input: $N$. Output: a rooted tree on $1,\dots,N$ in which the path from the root $1$ to $n$ is an addition chain for $n$.

Build the tree level by level. Level $0$ is the node $1$. To build level $k+1$, take the nodes of level $k$ from left to right. For a node $n$ with path $1=a_0,a_1,\dots,a_k=n$, take the numbers $n+a_0,n+a_1,\dots,n+a_k$ in this order. Each number that does not occur in the tree yet becomes a child of $n$, appended at the right end of level $k+1$.

```text
level[0] <- [1]; path(1) <- [1]; k <- 0
while some number up to N is not in the tree:
    level[k+1] <- empty list
    for each node v of level[k], left to right:
        for each a in path(v), in order:
            if v + a is not in the tree:
                path(v + a) <- path(v) followed by v + a
                append v + a to level[k+1]
    k <- k + 1
```

The path from $1$ to any node is a chain, because a child $n+a_i$ is the sum of its parent and an entry of the parent's path. Each integer enters the tree once, at the first level where it can be reached by this rule.

Levels $0$ to $5$ are:

| level | nodes, left to right |
|---|---|
| 0 | 1 |
| 1 | 2 |
| 2 | 3, 4 |
| 3 | 5, 6, 8 |
| 4 | 7, 10, 9, 12, 16 |
| 5 | 14, 11, 13, 15, 20, 18, 24, 17, 32 |

At level 3, node $3$ (path $1,2,3$) gives $4$ (already present), $5$ and $6$; node $4$ (path $1,2,4$) gives $5,6$ (present) and $8$. The path to $23$ is $1,2,3,5,10,13,23$, with $6$ steps. The level sizes are $1,1,2,3,5,9,15,26,43$ for levels $0$ to $8$.

The number of steps for $n$ is the level of $n$, and the cost of building the tree is the sum, over the nodes, of the length of the path. For $n\le50$ the level of $n$ equals $l(n)$ for every $n$ (table below). The tree is not optimal for all $n$: the first failures are $77$, $154$ and $233$, where the chain from the tree is one step longer than $l$. Against the factor method on $1\le n\le100000$, the tree has fewer steps $88803$ times, the same number $11191$ times and more steps $6$ times. The first $n$ where the factor method is strictly better than the tree is $19879$, with $18$ steps against $19$.

Hansen's construction of Theorem F is also an algorithm, and it is the one that produces chains better than every star chain.

**Algorithm C4.4.6.3.32 (Hansen's product chain, from the proof of Theorem 4.6.3F).** Input: $x,y\ge1$ and $A\ge\lambda(x)+\lambda(y)$. Output: a chain for $n=2^A+xy$ of length $A+\nu(x)+\nu(y)-1$.

Let $x=2^{x_1}+\dots+2^{x_u}$ with $x_1>\dots>x_u$ and $y=2^{y_1}+\dots+2^{y_v}$ with $y_1>\dots>y_v$, and $y_{v+1}=0$. Since $x_1\le A-y_1$, every power $2^{x_i}$ is among the first entries, and each partial sum $2^{x_i}+\dots+2^{x_u}$ is $2^{x_i}$ plus the next partial sum (or plus $2^{x_u}$ when $i=u-1$).

```text
chain <- [1, 2, 4, ..., 2^(A - y_1)]
for i = u - 1 down to 1:
    append 2^(x_i) + 2^(x_(i+1)) + ... + 2^(x_u) to chain    # i = 1 gives x
c <- 2^(A - y_1)
for i = 1 to v:
    c <- c + x; append c to chain
    repeat y_i - y_(i+1) times: c <- 2c; append c to chain
return chain, sorted                                         # ends with 2^A + xy
```

After round $i$, $c=2^{A-y_{i+1}}+x\sum_{j\le i}2^{y_j-y_{i+1}}$, as shown in the proof of Theorem F, and after round $v$ it is $2^A+xy$.

Take $x=3$, $y=5$, $A=5$, so that $x=2^1+2^0$ and $y=2^2+2^0$ and $n=32+15=47$. The powers up to $2^{A-y_1}=2^3$ are $1,2,4,8$, and after $2^{x_1}=2$ the number $2+1=3$ is written. Then $c=8$. Round $1$: $c=8+3=11$, then double $y_1-y_2=2$ times: $22,44$. Round $2$: $c=44+3=47$, and $y_2-y_3=0$ doublings. The sorted chain is $1,2,3,4,8,11,22,44,47$ with $8=5+2+2-1$ steps. The binary methods use $5+5-1=9$ steps for $47$, and $l(47)=8$, so this chain is a shortest one.

The cost is $(A-y_1)+(u-1)+\sum_i(1+y_i-y_{i+1})=A+u+v-1$.

Duality, too, is a procedure, and it can be written as one.

**Algorithm C4.4.6.3.33 (the dual of a chain, from the text on the graph of a chain).** Input: an addition chain $a_0,\dots,a_r$ for $n$. Output: a chain for $n$ of the same length, with the reduced graph reversed.

Pick, for each step $a_i=a_j+a_k$, the pair with the largest $j$. The new label of a vertex is its number of paths from the old last vertex.

```text
for i = 1 to r: add arcs a_j -> a_i and a_k -> a_i      # a_i = a_j + a_k, j largest
repeat until nothing changes:
    delete each vertex other than a_r with out-degree 0
    for a vertex w other than a_r with out-degree 1 and successor s:
        replace each arc u -> w by u -> s; delete w
reverse every arc
out <- [1]
for each vertex v by decreasing original label:          # a topological order
    if v = a_r: label(v) <- 1
    else:
        let u_1, ..., u_p be the tails of the arcs into v, with multiplicity
        append label(u_1) + label(u_2), ..., label(u_1) + ... + label(u_p) to out
        label(v) <- label(u_1) + ... + label(u_p)
return out, sorted
```

The label of each vertex equals the number of paths to it from the new source, and the partial sums are legal steps since each is a sum of two earlier values.

For the chain $1,2,4,6,10,20,26,52,78$ the reduced graph and its $14$ arcs are in the example of the theorem on length and duality. The new labels from the sink $78$ are $78:1$, $26:3$, $10:6$, $6:9$, $4:15$, $2:39$, $1:78$. Vertex $26$ takes $78\to26$ three times: partial sums $2$ and $3$. Vertex $10$ takes $26\to10$ twice: $6$. Vertex $6$ takes $10$ and $26$: $9$. Vertex $4$ takes $6$ and $10$: $15$. Vertex $2$ takes $4$ twice and $6$: $30$ and $39$. Vertex $1$ takes $2$ twice: $78$. The output is $1,2,3,6,9,15,30,39,78$ with $8$ steps, like the input.

The cost is one pass over the arcs after sorting, so linear in the number of arcs, which is at most $2r$.

All the tables of this section come from a search that tries every ascending chain, with one pruning rule.

**Algorithm C4.4.6.3.34 (an exhaustive search for $l(n)$, used for the tables of this chapter).** Input: $n$. Output: $l(n)$ and a shortest chain.

The search looks for an ascending chain $1=a_0<a_1<\dots<a_r=n$ for $r=\lambda(n),\lambda(n)+1,\dots$ in turn.

```text
search(a_0, ..., a_i; r):
    if i = r: return the chain if a_i = n, else failure
    if a_i * 2^(r - i) < n: return failure
    for each v = a_j + a_k with k <= j <= i and a_i < v <= n, largest first:
        if search(a_0, ..., a_i, v; r) succeeds: return its chain
    return failure

r <- lambda(n)
while search(1; r) fails: r <- r + 1
return r and the chain found
```

A failed search for length $r$ proves $l(n)>r$, because the search visits every ascending chain, and the cut $a_i2^{r-i}<n$ removes only chains that cannot reach $n$ (each step at most doubles the last value). The search stops since $l(n)\le\lambda(n)+\nu(n)-1$.

For $n=7$, $\lambda(7)=2$. With $r=2$ the cut fires at the start, since $a_0\cdot2^2=4<7$. With $r=3$ the only value at depth $1$ is $2$. At depth $2$ the values are $4$ and $3$; the value $3$ is cut because $3\cdot2^1=6<7$. From $1,2,4$ the candidates at depth $3$ are $6$ and $5$ (the value $8$ exceeds $n$), and neither is $7$, so the search for $r=3$ fails and $l(7)>3$. With $r=4$ the search takes $1,2,4$, then $6$, then $6+1=7$. The chain $1,2,4,6,7$ has $4$ steps, so $l(7)=4$.

The cost grows fast with $r$, and the number of ascending chains of length $r$ has no good bound, so no cost formula is claimed. The search gives $l(n)$ for all $n\le1200$, and it reproduces the values of $l$ for $n\le50$ in the table below.

**Analysis C4.4.6.3.35 (the shortest chains for $n$ up to 50, added by C4, computed by a program).** For each $n\le50$: $l(n)$ from the search above, the costs of the left-to-right binary method, of the factor method and of the power tree, and a shortest chain found by the search.

Node: 4.6.3-ex-table · Lean: `TAOCP.S4_6_3.ellTable`, `TAOCP.S4_6_3.ell_table`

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
| 33 | 6 | 6 | 7 | 6 | 1, 2, 4, 8, 16, 32, 33 |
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
| 49 | 7 | 7 | 8 | 7 | 1, 2, 4, 8, 16, 32, 48, 49 |
| 50 | 7 | 7 | 7 | 7 | 1, 2, 4, 8, 16, 32, 48, 50 |

Reading the table row by row compares the three methods with the truth. The power tree equals $l(n)$ for every $n\le50$. The binary method is longer than $l(n)$ exactly for $n=15,23,27,30,31,39,43,45,46,47$ (ten numbers) and never shorter. The factor method is longer than $l(n)$ exactly for $n=23,33,43,46,47,49$ and never shorter. The number $15$ is the first where the binary method fails, and $23$ the first where the factor method fails. The number $33$ is the first where the binary method beats the factor method, with $6$ steps against $7$.

### The exercises

Start with the exercises that run the methods on a fresh input: the value left in $z$ when the right-to-left method stops (1), a binary power program for a machine (2), the powers of $x^{975}$ by several methods (3), the octal method against the binary method (4), the construction of the power tree and its properties (5, 6, 7, 8), a right-to-left $m$-ary method (9) and a way to store a tree of shortest chains for all $n\le100$ in $100$ memory cells (10). Next come the exercises on chains: chains with $l(a_i)=i$ for two numbers (11), whether the tree can be infinite (12), star chains for the four special cases of the theorem on four one bits (13), the end of the proof of that theorem (14), a program that decides when $l(n)=\lambda(n)+3$ (15), a proof that Theorem D does not follow from the binary method alone, since its ratio to $\lambda(n)$ has no limit (16), and the two steps that Section 4.6.3 leaves to the reader in the proofs of Lemma P and Theorem E, the choice of intervals (17) and the final estimate (18). Exercises 13 and 14 are the best test of the proof of Theorem C, which is only outlined above, and 17 and 18 can be checked against the proofs carried out here.

The block on star chains and multisets follows: operations on multisets and their identities (19), the $S_i$ and $M_{ij}$ of star chains of Types 3 and 5 (20), a number $n$ with $l(n)\le l^*(n)-q$ for a given $q$ (21), the check that the chain of Theorem F is an $l^0$-chain (22), Brauer's inequality (23) and the generalisation of Theorem G (24). Exercises 25 and 26 apply chains to the computation of $x^y$ by square roots and to Fibonacci numbers modulo $m$, and exercise 27 asks for the least $n$ that needs eight small steps. Exercises 28 to 35 lead further: Schönhage's lower bound, an open question of Stolarsky, addition-subtraction chains, a weighted problem of Lehmer (open), the cost of the product $a_j\cdot a_k$, counts of chains for a given reduced graph, the dual of the binary chains and equivalent chains. Exercises 36 to 41 extend the subject to several powers at once: Straus monomials, Yao's bound, the asymptotics of $l(1,4,9,\dots)$, the equivalences of Olivos and a generalisation, and a vertex-cover problem. The last two are Clift's counterexample to the $l^0$ property (42) and the Scholz-Brauer question itself (43, rated 50 and open).

The exercises rated 40 or more (15, 29, 31, 38, 41, 43) are research problems, and 29 (Stolarsky), 31 (Lehmer) and 43 (Scholz-Brauer) are open; for these three and for 38 the solutions in X2 describe the state of the problem and what is known instead of claiming a solution.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 4.6.3-1 | 15 |  | K3 | `TAOCP.S4_6_3.Ex1.solved` | X2, Exercise 4.6.3-1 |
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
| 4.6.3-16 | 15 | HM | K1 | `TAOCP.S4_6_3.Ex16.solved` | X2, Exercise 4.6.3-16 |
| 4.6.3-17 | 25 | M | K5 | not yet stated | X2, Exercise 4.6.3-17 |
| 4.6.3-18 | 24 | HM | K4 | not yet stated | X2, Exercise 4.6.3-18 |
| 4.6.3-19 | 23 | M | K1 | not yet stated | X2, Exercise 4.6.3-19 |
| 4.6.3-20 | 20 | M | K3 | not yet stated | X2, Exercise 4.6.3-20 |
| 4.6.3-21 | 26 | ▶ M | K3 | not yet stated | X2, Exercise 4.6.3-21 |
| 4.6.3-22 | 20 | M | K1 | not yet stated | X2, Exercise 4.6.3-22 |
| 4.6.3-23 | 20 | M | K1 | not yet stated | X2, Exercise 4.6.3-23 |
| 4.6.3-24 | 22 | ▶ M | K1 | not yet stated | X2, Exercise 4.6.3-24 |
| 4.6.3-25 | 20 |  | K5 | not yet stated | X2, Exercise 4.6.3-25 |
| 4.6.3-26 | 25 | ▶ M | K5 | not yet stated | X2, Exercise 4.6.3-26 |
| 4.6.3-27 | 23 | M | K3 | not yet stated | X2, Exercise 4.6.3-27 |
| 4.6.3-28 | 33 | HM | K1 | not yet stated | X2, Exercise 4.6.3-28 |
| 4.6.3-29 | 49 | M | K9 | not yet stated | X2, Exercise 4.6.3-29 |
| 4.6.3-30 | 20 |  | K3 | `TAOCP.S4_6_3.Ex30.solved` | X2, Exercise 4.6.3-30 |
| 4.6.3-31 | 46 | M | K9 | not yet stated | X2, Exercise 4.6.3-31 |
| 4.6.3-32 | 30 | M | K1 | not yet stated | X2, Exercise 4.6.3-32 |
| 4.6.3-33 | 15 |  | K3 | not yet stated | X2, Exercise 4.6.3-33 |
| 4.6.3-34 | 23 | M | K1 | not yet stated | X2, Exercise 4.6.3-34 |
| 4.6.3-35 | 27 | M | K3 | not yet stated | X2, Exercise 4.6.3-35 |
| 4.6.3-36 | 25 | ▶ | K5 | not yet stated | X2, Exercise 4.6.3-36 |
| 4.6.3-37 | 30 | HM | K1 | not yet stated | X2, Exercise 4.6.3-37 |
| 4.6.3-38 | 47 | M | K9 | not yet stated | X2, Exercise 4.6.3-38 |
| 4.6.3-39 | 25 | ▶ M | K1 | not yet stated | X2, Exercise 4.6.3-39 |
| 4.6.3-40 | 21 | ▶ M | K1 | not yet stated | X2, Exercise 4.6.3-40 |
| 4.6.3-41 | 40 | M | K1 | not yet stated | X2, Exercise 4.6.3-41 |
| 4.6.3-42 | 22 |  | K1 | not yet stated | X2, Exercise 4.6.3-42 |
| 4.6.3-43 | 50 | M | K9 | not yet stated | X2, Exercise 4.6.3-43 |

### Lean

The Lean file for this section runs the right-to-left binary method in an arbitrary monoid, an associative product with a unit, and proves three facts about it: it computes $x^n$, its register $z$ ends as $x^{2^{\lambda(n)}}$, and it uses exactly $\lambda(n)+\nu(n)-1$ multiplications. As in the pseudocode above, the partial answer starts empty rather than at the unit, so the first one bit costs nothing, and the count is stated as the number of multiplications plus one being $\lambda(n)+\nu(n)$, which avoids subtraction on the natural numbers. A chain in Lean is a list with the newest entry first in which each entry is larger than the next, so it is an ascending chain read backwards, and the shortest length that the file defines is $l(n)$ only by Lemma C4.4.6.3.2, which the file does not prove. For this length it proves the lower bound $\lceil\lg n\rceil$, the upper bound $\lambda(n)+\nu(n)-1$ through the binary chain $B(n)$ of Theorem C4.4.6.3.4, and $l(2^A)=A$. The values of $l(n)$ for $1\le n\le32$ are proved by listing every chain of at most seven steps inside the Lean kernel, so the table of this chapter, which runs to $n=50$ and adds the costs of three methods, goes beyond what is proved. Exercises 4.6.3-1, 4.6.3-16 and 4.6.3-30 are stated and solved, the last with a definition of addition-subtraction chains. The left-to-right, factor and $2^k$-ary methods, the power tree, star chains, the Fibonacci bound and Theorems B to H are not stated, and Mathlib has no addition chains and no function $l(n)$. A reader who wants a machine-checked account of the section therefore has the two first bounds on $l(n)$, the exact cost of the binary method and a table of small values, but none of the theorems on few one bits, on the asymptotic value or on star chains.

### Notes and history

Every theorem and lemma of the chapter is proved above except Theorem C, whose case analysis is long; only its plan is given, with the places where Section 4.6.3 carries it out (the text, with exercises 4.6.3-13 and 4.6.3-14). Brauer's inequality (50), quoted with Theorem G, is left to exercise 4.6.3-23. The proofs given in full include the six types of Theorem B, Brauer's bounds (24) and (25), Lemma P, Erdős's Theorem E and its corollary, Lemma K with (39) to (42), and Hansen's Theorems F, G and H. The numerical claims can be tested by a short program. All ascending chains of length at most $9$ test Corollary A, Lemma P and Lemma K, the $2^k$-ary chains test the bound of Theorem D for $n<6000$, the values of $l(n)$ for $n\le1200$ test Theorems B and C, and the range $n\le100000$ gives the comparison of the power tree with the factor method. The smallest number for which $l(n)\ne l^*(n)$ is $12509$, a fact established by a large computer search.

The first published proof of Theorem B is by A. A. Gioia, M. V. Subbarao and M. Sugunamma, Duke Math. J. 29 (1962), 481-487.

The central open problem is the Scholz-Brauer conjecture (49). The conjecture $l(n)=l^*(n)$ is false, as Theorem F and Theorem H together show. Whether $\nu(n)\le2^{l(n)-\lambda(n)}$ (exercise 4.6.3-29) is open, and it holds for every $n\le1200$. No formula is known for $l(n)$, and no algorithm is known that finds it without a search of exponential size.
