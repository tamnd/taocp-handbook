---
title: Three products and the method of Toom and Cook
follows: "4.3.3"
nodes: [4.3.3-alg-split, 4.3.3-thm-split-cost, Theorem 4.3.3A, 4.3.3-thm-newton-interp, 4.3.3-alg-toom, Theorem 4.3.3B]
sources: [Knu97]
reads_with: []
requires: [P2, P5, C4.4.3.1, C4.4.3.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Three products and the method of Toom and Cook

### Overview

The product of two $2n$-bit numbers can be built from three products of $n$-bit numbers and a few additions and shifts. Used again and again, this gives a time of order $n^{\lg3}$. Cutting each number into more pieces and evaluating a polynomial at more points lowers the exponent as close to 1 as one wants (TAOCP Theorem 4.3.3A), and letting the number of pieces grow with $n$ gives a bound just above $n$ (TAOCP Theorem 4.3.3B).

### The ideas

**Fewer products by a better identity.** A product of two numbers with two halves each looks like four products of halves. The identity below needs three.

**A product of numbers is a product of polynomials.** If $u=U(2^n)$ and $v=V(2^n)$ for polynomials $U,V$ with small coefficients, then $uv=W(2^n)$ for $W=UV$. The coefficients of $W$ are found from the values $W(0),\ldots,W(2r)$, and each value is one product of smaller numbers.

**Values to coefficients by differences.** The values at $0,1,\ldots,m-1$ of a polynomial of degree below $m$ give its coefficients by a table of divided differences and one Horner pass. For a polynomial with nonnegative coefficients all the numbers in this table are nonnegative integers, so no signs are needed.

### Definitions, results and proofs

Let $T(n)$ be the number of elementary operations that a method needs to multiply two $n$-bit numbers. A bit operation is the unit here, and the constants hidden in $O$ depend on the machine.

**Theorem C4.4.3.3.1 (the identity of three products, TAOCP Section 4.3.3, eq. (2)).** Let $u=2^nU_1+U_0$ and $v=2^nV_1+V_0$ with $0\le U_0,U_1,V_0,V_1<2^n$. Then $uv=(2^{2n}+2^n)U_1V_1+2^n(U_1-U_0)(V_0-V_1)+(2^n+1)U_0V_0$.

Node: 4.3.3-eq-three-products · Lean: `TAOCP.S4_3_3.karatsuba_identity`, `TAOCP.S4_3_3.karatsuba_ring`

*Proof.* The right side is $2^{2n}U_1V_1+2^n\bigl(U_1V_1+(U_1-U_0)(V_0-V_1)+U_0V_0\bigr)+U_0V_0$. The inner sum is $U_1V_1+U_1V_0-U_1V_1-U_0V_0+U_0V_1+U_0V_0=U_1V_0+U_0V_1$. So the right side is $2^{2n}U_1V_1+2^n(U_1V_0+U_0V_1)+U_0V_0=uv$. $\square$

*Example.* Take $n=4$, $u=181=(1011\,0101)_2$ and $v=219=(1101\,1011)_2$. Then $U_1=11$, $U_0=5$, $V_1=13$, $V_0=11$. The three products are $U_1V_1=143$, $(U_1-U_0)(V_0-V_1)=6\cdot(-2)=-12$ and $U_0V_0=55$. The identity gives $272\cdot143+16\cdot(-12)+17\cdot55=38896-192+935=39639=181\cdot219$.

**Theorem C4.4.3.3.2 (the cost of the three-product recursion, TAOCP Section 4.3.3, eqs. (3) to (5)).** Let $T$ be a nondecreasing function with $T(2n)\le3T(n)+cn$ for all $n\ge1$, where the constant $c$ satisfies $T(2)\le c$. Then $T(2^k)\le c(3^k-2^k)$ for $k\ge1$, and $T(n)<3c\,n^{\lg3}$ for every $n\ge2$.

Node: 4.3.3-thm-split-cost · Lean: `TAOCP.S4_3_3.costBound_succ`, `TAOCP.S4_3_3.costBound_closed`, `TAOCP.S4_3_3.kcost_le_rpow` (partial)

*Proof.* For $k=1$ the claim is $T(2)\le c(3-2)=c$. If it holds for $k$, then $T(2^{k+1})\le3c(3^k-2^k)+c2^k=c(3^{k+1}-2\cdot2^k)=c(3^{k+1}-2^{k+1})$. For $n\ge2$ let $k=\lceil\lg n\rceil$. Then $T(n)\le T(2^k)<c\,3^k$, and $3^k<3\cdot3^{\lg n}=3n^{\lg3}$ because $k<\lg n+1$. $\square$

*Explanation.* $\lg3\approx1.585$. The bound has the constant $3c$, so the method wins over the school method only when $n$ is large enough. The recursion needs the length to be a power of 2. A number of $n$ bits is padded with zeros to the next power of 2, which is less than $2n$, and this changes the constant by a factor $3$ at most.

**Theorem C4.4.3.3.3 (a fixed split into $r+1$ pieces, TAOCP Theorem 4.3.3A).** For every $\epsilon>0$ there is a multiplication algorithm with $T(n)<c(\epsilon)\,n^{1+\epsilon}$, where $c(\epsilon)$ does not depend on $n$.

Node: Theorem 4.3.3A · Lean: not yet stated

*Proof.* Fix $r\ge1$. Cut $u$ and $v$ into $r+1$ pieces of $n$ bits each, $u=U(2^n)$ and $v=V(2^n)$ with $U(x)=\sum_{i\le r}U_ix^i$ and $V(x)=\sum_{i\le r}V_ix^i$. The product $W=UV$ has degree $2r$, and $uv=W(2^n)$. The $2r+1$ values $W(j)=U(j)V(j)$, $j=0,\ldots,2r$, determine the coefficients of $W$ as a fixed linear combination with rational coefficients, since the Vandermonde matrix of the nodes $0,\ldots,2r$ is invertible. For fixed $r$ this combination, and the evaluation of $U(j)$ and $V(j)$, need a number of operations proportional to $n$. The values $U(j)$ and $V(j)$ have at most $n+t$ bits, where $t$ depends on $r$ only. A product of $(n+t)$-bit numbers is one product of $n$-bit numbers plus products of $t$-bit by $n$-bit numbers, which cost $O(n)$ for fixed $t$. So $T((r+1)n)\le(2r+1)T(n)+cn$ for a constant $c$ that depends on $r$. Put $s=r+1$ and $a=2r+1$. Then $T(s^k)\le C(a^k-s^k)$ with $C=\max(c/r,\ T(s)/(a-s))$, by induction: the step is $aC(a^{k-1}-s^{k-1})+cs^{k-1}\le C(a^k-s^k)$, which holds when $c\le Cr$. For $s^{k-1}<n\le s^k$ this gives, since $T$ is nondecreasing, $T(n)\le Ca^k=Ca\cdot a^{k-1}<Ca\,n^{\log_sa}$. Now $a=2r+1<2s$, so $\log_sa<1+\log_s2$, and $\log_{r+1}2\to0$ as $r\to\infty$. Choose $r$ with $\log_{r+1}2\le\epsilon$. $\square$

*Explanation.* The constant $c(\epsilon)$ grows quickly as $\epsilon\to0$, since $r$ must grow, so the theorem does not help for numbers of practical size. The proof fixes $r$ in advance. If $r$ may grow with $n$, one algorithm meets the bound $n^{1+\epsilon}$ for every $\epsilon$ at once, for $n$ large (TAOCP Theorem 4.3.3B, below).

**Theorem C4.4.3.3.4 (interpolation by differences, TAOCP Section 4.3.3, eqs. (14) to (19)).** Let $W(x)$ be a polynomial of degree less than $m$. Define the falling powers $x^{\underline k}=x(x-1)\cdots(x-k+1)$. Then $W(x)=\sum_{k<m}a_kx^{\underline k}$ with $a_k=\Delta^kW(0)/k!$, where $\Delta W(x)=W(x+1)-W(x)$. If the coefficients of $W$ are integers, then every $a_k$ is an integer, and if they are nonnegative, every $a_k$ is nonnegative.

Node: 4.3.3-thm-newton-interp · Lean: `TAOCP.S4_3_3.toom3_newton`, `TAOCP.S4_3_3.toom3_interpolation` (partial)

*Proof.* The falling powers form a basis of the polynomials of degree below $m$, since $x^{\underline k}$ has degree $k$ and leading coefficient 1. Next, $\Delta x^{\underline j}=j\,x^{\underline{j-1}}$, so $\Delta^kx^{\underline j}=j^{\underline k}x^{\underline{j-k}}$. At $x=0$ the value $0^{\underline{j-k}}$ is 0 unless $j=k$, and it is 1 for $j=k$. So $\Delta^kW(0)=k!\,a_k$. Write $W(x)=\sum_lW_lx^l$ and note $x^l=\sum_k{l\brace k}x^{\underline k}$ with the Stirling numbers of the second kind (Section 1.2.6 of TAOCP). Then $a_k=\sum_lW_l{l\brace k}$, an integer, and nonnegative when all $W_l\ge0$. $\square$

*Example.* Take $W(x)=2x^2+3x+1$. The values at $0,1,2$ are $1,6,15$. The differences $5,9$ divided by 1 give $5,9$, and the second difference $4$ divided by $2$ gives $a_2=2$. So $a_0=1$, $a_1=5$, $a_2=2$, and $W=1+5x+2x(x-1)$, which equals $2x^2+3x+1$.

**Theorem C4.4.3.3.5 (the Toom-Cook bound, TAOCP Theorem 4.3.3B).** There is a constant $c_0$ such that the multiplication of two $n$-bit numbers by the Toom-Cook algorithm (the third algorithm of the part Algorithms and programs below) takes less than $c_0\,n\,2^{3.5\sqrt{\lg n}}$ operations.

Node: Theorem 4.3.3B · Lean: not yet stated

*Proof.* First the claim $t_k\le C\,q_{k+1}2^{2.5\sqrt{\lg q_{k+1}}}$ for a constant $C>20c$. Choose $C$ so large that it holds for $k\le k_0$. For $k>k_0$ use induction. Write $\lg q_k=Q_k$ and $\lg r_k=R_k$. By the recurrence $t_k\le c\,r_k^2q_k\lg r_k+(2r_k+1)t_{k-1}$, derived in the cost analysis of the Toom-Cook algorithm below, and by the hypothesis for $k-1$,
$$\frac{t_k}{C\,q_{k+1}2^{2.5\sqrt{Q_{k+1}}}}\le\eta_1+\eta_2,\qquad\eta_1=\frac cC\,R_k\,2^{R_k-2.5\sqrt{Q_{k+1}}},\qquad\eta_2=\Bigl(2+\frac1{r_k}\Bigr)2^{2.5(\sqrt{Q_k}-\sqrt{Q_{k+1}})}.$$
Here $q_{k+1}=r_kq_k$ turns $(2r_k+1)q_k$ into $(2+1/r_k)q_{k+1}$, and $q_kr_k^2R_k=q_{k+1}r_kR_k$. For $\eta_1$: $R_k\le\sqrt{Q_k}<\sqrt{Q_{k+1}}$, so $2^{R_k-2.5\sqrt{Q_{k+1}}}<2^{-1.5R_k}$ and $R_k2^{-1.5R_k}\le1$ for $R_k\ge1$, which gives $\eta_1<c/C<0.05$. For $\eta_2$: $Q_{k+1}=Q_k+\lfloor\sqrt{Q_k}\rfloor$, so $\sqrt{Q_{k+1}}-\sqrt{Q_k}=\lfloor\sqrt{Q_k}\rfloor/(\sqrt{Q_{k+1}}+\sqrt{Q_k})\to\tfrac12$ as $k\to\infty$. Also $r_k\to\infty$. So $\eta_2\to2\cdot2^{-1.25}=2^{-1/4}<0.85$, and there is $k_0$ with $\eta_2<0.95$ for all $k>k_0$. Then $\eta_1+\eta_2<1$, which proves the claim for $k$. For the final estimate let $n>32$, so that the least index $K$ with $q_{K-1}+q_K\ge n$ is at least 2 (for $n\le32$ the time is bounded by a constant). Then the algorithm runs at level $K-1$ and $T(n)=O(q_K)+t_{K-1}$ (the table of the parameters and the padding take $O(q_K)$). Minimality of $K$ gives $q_{K-1}+q_{K-2}<n$, so $q_{K-1}<n$. Then $r_{K-1}=2^{\lfloor\sqrt{\lg q_{K-1}}\rfloor}\le2^{\sqrt{\lg n}}$ and $q_K=r_{K-1}q_{K-1}<n2^{\sqrt{\lg n}}$. By the claim, $t_{K-1}\le Cq_K2^{2.5\sqrt{\lg q_K}}$, and $\sqrt{\lg q_K}<\sqrt{\lg n+\sqrt{\lg n}}<\sqrt{\lg n}+1$. So $t_{K-1}<Cn\,2^{\sqrt{\lg n}+2.5\sqrt{\lg n}+2.5}=C'n\,2^{3.5\sqrt{\lg n}}$. Since $O(q_K)$ is smaller, the theorem follows. $\square$

*Explanation.* Since $n2^{3.5\sqrt{\lg n}}=n^{1+3.5/\sqrt{\lg n}}$, the bound is below $n^{1+\epsilon}$ for every $\epsilon$ once $n$ is large, so this theorem is stronger than TAOCP Theorem 4.3.3A. The proof does not use the full range of the idea. With a finer choice of $R$ (Exercise 4.3.3-5) and some other changes, the book obtains the bound $T(n)=O\bigl(n\,2^{2\sqrt{\lg n}}\log n\bigr)$, eq. (21). The Toom-Cook algorithm is the first in this chapter that is nearly linear, and the next files give the methods that are better.

### Algorithms and programs

**Algorithm C4.4.3.3.6 (the recursive product by three half-size products).** Input: nonnegative integers $u,v<2^N$ with $N$ a power of 2. Output: $uv$.

Node: 4.3.3-alg-split · Lean: `TAOCP.S4_3_3.kmulK`, `TAOCP.S4_3_3.kmul`, `TAOCP.S4_3_3.kmulK_eq`, `TAOCP.S4_3_3.kmul_eq`

*The idea.* Apply the identity. Take the absolute values of the two differences, since each is below $2^h$ in size and so fits in $h$ bits, and fix the sign at the end.

*The steps.*

```text
mul(u, v, N):
    if N = 1: return u * v
    h <- N / 2
    (U1, U0) <- (u div 2^h, u mod 2^h);  (V1, V0) <- (v div 2^h, v mod 2^h)
    a <- mul(U1, V1, h)
    c <- mul(U0, V0, h)
    d <- mul(|U1 - U0|, |V0 - V1|, h)
    b <- d if (U1 - U0)(V0 - V1) >= 0 else -d
    return (2^N + 2^h) * a + 2^h * b + (2^h + 1) * c
```

*Invariant.* A call `mul(u, v, N)` returns $uv$ when $u,v<2^N$. For $N=1$ this is the product of two bits. For $N>1$ the three recursive calls satisfy the hypothesis with $h=N/2$, since $U_1,U_0,V_1,V_0<2^h$ and $|U_1-U_0|,|V_0-V_1|<2^h$. By induction they return the products $U_1V_1$, $U_0V_0$ and $|U_1-U_0||V_0-V_1|$, and the last line is the identity.

*A worked run.* Take $u=181$, $v=219$, $N=8$, $h=4$. The calls give $a=\texttt{mul}(11,13,4)$, $c=\texttt{mul}(5,11,4)=55$ and $d=\texttt{mul}(6,2,4)=12$ with sign minus, so $b=-12$. For $a$ with $N=4$, $h=2$: $11=(10\,11)_2$ and $13=(11\,01)_2$, so $U_1=2$, $U_0=3$, $V_1=3$, $V_0=1$. The three calls with $N=2$ return $6$, $3$ and $|2-3|\cdot|1-3|=2$ with sign plus, so $a=(16+4)\cdot6+4\cdot2+5\cdot3=143$. The result is $39639$ as above. The run makes $27$ products of single bits, against $64$ for the school method.

*Cost.* Let $M(N)$ be the number of one-bit products. Then $M(1)=1$ and $M(2N)=3M(N)$, so $M(2^k)=3^k$. For $N=8$ this is $27$. The additions, shifts and the sign test take $O(N)$ operations in a call on $N$-bit numbers, so the time satisfies $T(2h)\le3T(h)+ch$, and the theorem on this recurrence (TAOCP eqs. (3) to (5)) above gives the total.

**Algorithm C4.4.3.3.7 (the coefficients of a polynomial from its values at $0,\ldots,m-1$).** Input: $W(0),\ldots,W(m-1)$ for a polynomial of degree below $m$ with integer coefficients. Output: its coefficients $c_0,\ldots,c_{m-1}$.

Node: 4.3.3-alg-interp · Lean: not yet stated

*The idea.* Phase 1 computes the numbers $a_k$ of the theorem by repeated differences. Phase 2 rewrites $\sum a_kx^{\underline k}$ as a polynomial in $x$ by Horner's rule in the form $A_i(x)=a_i+(x-i)A_{i+1}(x)$.

*The steps.*

```text
a <- [W(0), ..., W(m-1)]
for j from 1 to m-1:
    for t from m-1 down to j:
        a[t] <- (a[t] - a[t-1]) / j
P <- [a[m-1]]                      # coefficients of A_{m-1}, lowest first
for i from m-2 down to 0:
    Q <- [a[i]] + [0] * len(P)
    for t from 0 to len(P) - 1:
        Q[t+1] <- Q[t+1] + P[t]
        Q[t]   <- Q[t]   - i * P[t]
    P <- Q
return P
```

*Invariant.* After the pass $j$ of phase 1, $a[t]=\Delta^jW(t-j)/j!$ for $t\ge j$ and $a[t]$ is unchanged for $t<j$, so $a[j]=\Delta^jW(0)/j!$ is final. In phase 2, before the iteration $i$, $P$ holds the coefficients of $A_{i+1}(x)=\sum_{k>i}a_k(x-i-1)^{\underline{k-i-1}}$. Since $(x-i)(x-i-1)^{\underline{k-i-1}}=(x-i)^{\underline{k-i}}$, the new $P$ holds $A_i(x)=a_i+(x-i)A_{i+1}(x)$. At the end $P$ holds $A_0=W$.

*Correctness of the divisions.* For an integer $y\ge0$ the polynomial $x\mapsto W(x+y)$ has integer coefficients, and its Newton coefficient $a_j$ is $\Delta^jW(y)/j!$. By the theorem this is an integer. The pass $j$ of phase 1 computes exactly these numbers for $y=t-j\ge0$, so every division is exact.

*A worked run.* Take $m=5$ and the values $W(0),\ldots,W(4)=70,693,4392,16375,44730$. The columns of phase 1 are

| $j$ | column after pass $j$ |
|---|---|
| 0 | $70,\ 693,\ 4392,\ 16375,\ 44730$ |
| 1 | $623,\ 3699,\ 11983,\ 28355$ |
| 2 | $1538,\ 4142,\ 8186$ |
| 3 | $868,\ 1348$ |
| 4 | $120$ |

where the column after pass $j$ lists $a[j],\ldots,a[4]$ and the first entry of each column is $a_j$: $a=(70,623,1538,868,120)$. In phase 2: $P=[120]$; for $i=3$: $P=[868-3\cdot120,\ 120]=[508,120]$; for $i=2$: $P=[1538-2\cdot508,\ 508-2\cdot120,\ 120]=[522,268,120]$; for $i=1$: $P=[623-522,\ 522-268,\ 268-120,\ 120]=[101,254,148,120]$; for $i=0$: $P=[70,101,254,148,120]$. So $W(x)=120x^4+148x^3+254x^2+101x+70$.

*Nonnegative intermediate numbers.* If all coefficients of $W$ are nonnegative, so are all the numbers in phase 2. Indeed $A_i(x)=\bigl(W(x)-\sum_{k<i}a_kx^{\underline k}\bigr)/x^{\underline i}$ is the divided difference of $W$ at the nodes $0,1,\ldots,i-1,x$, and it equals $\sum_lW_l\,h_{l-i}(0,1,\ldots,i-1,x)$, where $h_d$ is the complete symmetric polynomial of degree $d$. In the variable $x$ this has nonnegative coefficients, since the other nodes are nonnegative. The loop above adds $a_i$ first and then adds $P[t-1]$ before it subtracts $iP[t]$ in each place, so no stored number is ever negative. In the run above all the numbers are positive.

*Cost.* Phase 1 makes $m(m-1)/2$ subtractions and exact divisions by the small number $j$. Phase 2 makes $m(m-1)/2$ multiplications by a small number $i$ and as many additions. For fixed $m$ this is $O(m^2)$ operations on numbers of the size of the values.

*Check of the whole method.* With $u=2718=(1010\,1001\,1110)_2$ and $v=3141=(1100\,0100\,0101)_2$ cut into pieces of $q=4$ bits, $U(x)=10x^2+9x+14$ and $V(x)=12x^2+4x+5$. The values $U(0),\ldots,U(4)=14,33,72,131,210$ and $V(0),\ldots,V(4)=5,21,61,125,213$ give $W(0),\ldots,W(4)=70,693,4392,16375,44730$. The run above gives the coefficients, and $\sum c_i16^i=70+1616+65024+606208+7864320=8537238=2718\cdot3141$.

**Algorithm C4.4.3.3.8 (the recursive Toom-Cook product with growing splitting).** Input: $n$-bit numbers $u,v$. Output: $uv$. The algorithm works with two sequences defined by $Q_0=Q_1=4$, $R_0=R_1=2$, and for $k\ge1$: $Q_{k+1}=Q_k+R_k$ and $R_k=\lfloor\sqrt{Q_k}\rfloor$ (so $R_{k+1}=\lfloor\sqrt{Q_{k+1}}\rfloor$). Put $q_k=2^{Q_k}$ and $r_k=2^{R_k}$. Then $q_{k+1}=r_kq_k$ for $k\ge1$.

Node: 4.3.3-alg-toom · Lean: `TAOCP.S4_3_3.tQ`, `TAOCP.S4_3_3.tR`, `TAOCP.S4_3_3.tq`, `TAOCP.S4_3_3.tr`, `TAOCP.S4_3_3.tq_ineq` (partial)

*The table.* The first values are

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| $Q_k$ | 4 | 4 | 6 | 8 | 10 | 13 | 16 | 20 |
| $R_k$ | 2 | 2 | 2 | 2 | 3 | 3 | 4 | 4 |

so $q_5=2^{13}$ and $q_6=2^{16}$. The value $R_k$ is $\lfloor\sqrt{Q_k}\rfloor$, and by Exercise 4.3.3-2 it grows by 0 or 1 at each step, so the table needs no square root: raise $R$ by 1 when $(R+1)^2\le Q$.

*The idea.* A multiplication at level $k\ge1$ handles numbers of $q_k+q_{k+1}=(r_k+1)q_k$ bits. It cuts them into $r_k+1$ pieces of $q_k$ bits, evaluates at $2r_k+1$ points, and makes $2r_k+1$ calls of level $k-1$ on numbers of $p=q_{k-1}+q_k$ bits. By Exercise 4.3.3-3 the values $U(j)$ are below $2^p$. Level 0 multiplies numbers of $q_0+q_1=32$ bits by a built-in routine.

*The steps.*

```text
toom(u, v, k):          # u, v < 2^(q_k + q_{k+1})
    if k = 0: return u * v
    r <- r_k;  q <- q_k
    split u into U[0..r] and v into V[0..r], pieces of q bits
    for j from 0 to 2r:
        Uj <- U[r]*j^r + ... + U[0];  Vj <- V[r]*j^r + ... + V[0]     # Horner
        W[j] <- toom(Uj, Vj, k-1)
    c <- coefficients from the values W[0..2r]     # algorithm above, m = 2r+1
    return c[0] + c[1]*2^q + ... + c[2r]*2^(2rq)

multiply(u, v):         # u, v of n bits
    choose the least K with q_{K-1} + q_K >= n
    return toom(u, v, K - 1)
```

*Invariant.* A call `toom(u, v, k)` returns $uv$ when $u,v<2^{q_k+q_{k+1}}$. At level 0 it is the built-in product. At level $k$ the polynomial $W=UV$ satisfies $W(2^q)=uv$, its values at $0,\ldots,2r$ are the returned products by induction, since $U(j),V(j)<2^{q_{k-1}+q_k}$, and the interpolation recovers its coefficients.

*Cost.* Let $t_k$ be the cost of a call of level $k$. Evaluation makes $2r+1$ Horner passes of $r$ steps on $q$-bit numbers with multipliers of $\lg2r$ bits. Interpolation makes $O(r^2)$ operations on $2p$-bit numbers by multipliers and divisors of $O(\log r)$ bits. Both cost $O(r^2q\log r)$. The packing of pieces and the sum cost $O(rq)$. So $t_k\le c\,r_k^2q_k\lg r_k+(2r_k+1)t_{k-1}$ for a constant $c$. The theorem of the Toom-Cook bound (TAOCP Theorem 4.3.3B) above solves this.

The two recursions of this file use the same evaluation and interpolation idea, with $r=1$ and with a growing $r$. The first column of the table counts the one-bit products of the three-product recursion for numbers of $2^k$ bits. The second column is the school method.

| $k$ | $N=2^k$ | three-product recursion $3^k$ | school method $4^k$ |
|---|---|---|---|
| 1 | 2 | 3 | 4 |
| 2 | 4 | 9 | 16 |
| 3 | 8 | 27 | 64 |
| 4 | 16 | 81 | 256 |
| 5 | 32 | 243 | 1024 |
| 6 | 64 | 729 | 4096 |

A split into $r+1$ pieces with $2r+1$ products has the exponent $\log_{r+1}(2r+1)$. For $r=1,2,3$ this is $1.585$, $1.465$ and $1.404$. The count of products alone hides the cost of evaluation and interpolation, which grows as $r^2\log r$ per level. That is why the practical choice is a small fixed $r$ for medium numbers and the transform of the next files for large ones.

The recursion of the first algorithm can be run in place when memory is short. Exercise 4.3.3-18 asks for a layout in $3N+O(\log N)$ places. Exercise 4.3.3-14 asks for a program of the Toom-Cook algorithm with the improvement of Exercise 4.3.3-4, and for a comparison with the school method to find the length where it pays. Exercise 4.3.3-19 asks for a product modulo a fixed $m$ with a bounded number of operations of a restricted kind, with the identity of three products as the hint.

### The exercises

The exercises of this file are Exercise 4.3.3-1 (the identity in radix 10), Exercise 4.3.3-2 and Exercise 4.3.3-3 (the sequences $q_k,r_k$), Exercise 4.3.3-4 (points $-r,\ldots,r$), Exercise 4.3.3-5 (an improved choice of $R$), Exercise 4.3.3-13 (the product of numbers of very different lengths), Exercise 4.3.3-14 (a program), Exercise 4.3.3-17 (the number of one-place products for any length), Exercise 4.3.3-18 (storage) and Exercise 4.3.3-19 (a product modulo $m$). The full table of the 19 exercises of Section 4.3.3 is in the fourth file.

### Lean

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has the file `TAOCP/V2/S4_3_3.lean`, in the namespace `TAOCP.S4_3_3`. All its theorems are proved, with no `sorry`. The identity of three products is `karatsuba_identity` over $\mathbb Z$ and `karatsuba_ring` over any commutative ring. The recursive product is `kmulK`, for numbers below $2^{2^k}$, and `kmul` for arbitrary numbers, and `kmulK_eq` and `kmul_eq` prove that they compute $uv$. The cost is stated in a fixed model of digit operations, not for an arbitrary nondecreasing $T$. In that model `costBound_succ` is the recurrence $T(2n)=3T(n)+8n$, `costBound_closed` gives the closed form, and `kcost_le_rpow` bounds the cost by $27m^{\lg3}$ for inputs of $m$ bits, so Theorem 4.3.3.3.2 is only partly covered. Toom-Cook is covered for $r=2$ only: `toom3_newton` and `toom3_interpolation` recover the product polynomial from its values at $0,\ldots,4$, and `toom3_example` checks the worked example. Of Algorithm T the file has the tables `tQ`, `tR`, `tq` and `tr` and the inequality `tq_ineq`, not the algorithm itself. Theorems 4.3.3A and 4.3.3B are not stated. The folders `TAOCP/Problems/S4_3_3` and `TAOCP/Solutions/S4_3_3` state and prove exercises 1, 2, 3, 6 and 9 of this section. Of these, exercises 1, 2 and 3 belong to this part.

### Notes and history

TAOCP credits the first method of order $n^{\lg3}$, a variant of the identity of three products, to A. Karatsuba (Doklady Akad. Nauk SSSR 145, 1962). The growth of $r$ with $n$ is due to A. L. Toom (1963), who used it for circuits, and S. A. Cook (thesis, 1966) turned it into a fast program. The nonnegativity of the intermediate numbers uses the Stirling numbers of the second kind, as in Section 1.2.6.
