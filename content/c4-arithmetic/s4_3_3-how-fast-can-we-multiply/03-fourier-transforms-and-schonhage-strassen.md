---
title: Fourier transforms and the method of Schönhage and Strassen
follows: "4.3.3"
nodes: [4.3.3-def-convolution, 4.3.3-lem-orthogonality, 4.3.3-thm-convolution, 4.3.3-thm-conv-product, 4.3.3-alg-fft, 4.3.3-alg-transform-multiply, 4.3.3-thm-ring-transform, 4.3.3-thm-precision]
sources: [Knu97]
reads_with: []
requires: [P2, P5, P6, C4.4.3.1, C4.4.3.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Fourier transforms and the method of Schönhage and Strassen

### Overview

Writing out the product of two numbers digit by digit shows what slows it down: the digit of weight $L^r$ is a sum of products $U_iV_j$ over all $i+j=r$, a convolution of the two digit sequences, followed by a pass that settles the carries. The discrete Fourier transform turns a convolution into a product by places. For a length $K=2^k$ the transform costs about $K\lg K$ operations, so a product of $n$-bit numbers costs about $n$ times a small factor. The transform makes sense in any ring with a suitable root of unity. In the integers modulo $2^m+1$ the root can be a power of $2$, so that its powers are shifts and the arithmetic is exact; with complex numbers held to a fixed number of bits the arithmetic is approximate, and the question becomes how many bits keep the rounded answer right.

### The ideas

If $u=\sum U_iL^i$ and $v=\sum V_jL^j$ then $uv=\sum W_rL^r$ with $W_r=\sum_{i+j=r}U_iV_j$. The $W_r$ are not digits, but they are small, and the carry pass turns them into digits.

A root of unity makes $\omega^{s(i+j)}=\omega^{si}\omega^{sj}$, so the transform of the convolution is the product of the transforms. The transform multiplies where the convolution sums.

The transform itself is cheap because of a splitting. One pass of $K/2$ pairs reduces a transform of length $K$ to two of length $K/2$, one for the even outputs and one for the odd ones. After $k$ passes the transform is done, with the outputs in bit-reversed order.

Over a ring the arithmetic is exact, over the complex numbers it is approximate. In the integers modulo $2^m+1$, the root $2^{2m/K}$ makes every multiplication by a power of $\omega$ a shift. With complex numbers the powers of $\omega$ are approximated, and the precision needed grows only like $4k+2l$ bits.

### Definitions, results and proofs

The transform is defined in a commutative ring, so that the same proofs serve for complex numbers and for integers modulo $2^m+1$.

**Definition C4.4.3.3.14 (the transform of length $K=2^k$, TAOCP Section 4.3.3, eq. (35)).** Let $R$ be a commutative ring and $\omega\in R$ with $\omega^{K/2}=-1$. For $x=(x_0,\ldots,x_{K-1})\in R^K$ the transform is $\hat x=(\hat x_0,\ldots,\hat x_{K-1})$ with $\hat x_s=\sum_{0\le t<K}\omega^{st}x_t$. The cyclic convolution of $x$ and $y$ is $z$ with $z_r=\sum_{i+j\equiv r\ (\mathrm{mod}\ K)}x_iy_j$.

Node: 4.3.3-def-convolution · Lean: not yet stated

In $\mathbb C$ the number $\omega=e^{2\pi i/K}$ has $\omega^{K/2}=-1$. In the integers modulo $17$ the number $\omega=2$ has $2^4=16\equiv-1$, so it is a root for $K=8$. The condition $\omega^{K/2}=-1$ gives $\omega^K=1$, so $\omega$ is a unit with $\omega^{-1}=\omega^{K-1}$.

The inversion of the transform needs the sums of powers of $\omega$, and the next lemma evaluates them.

**Lemma C4.4.3.3.15 (orthogonality).** If $\omega^{K/2}=-1$ and $0<j<K$ then $\sum_{0\le s<K}\omega^{sj}=0$, and the sum is $K$ for $j=0$.

Node: 4.3.3-lem-orthogonality · Lean: not yet stated

The idea of the proof is to pair each exponent $s$ with $s+K/2$, which differ by a factor $(-1)^j$, and to halve $K$ when $j$ is even.

*Proof.* For $j=0$ every term is $1$. Take $0<j<K$ and induct on $k$. Pair $s$ with $s+K/2$: $\omega^{(s+K/2)j}=\omega^{sj}(-1)^j$. If $j$ is odd the two terms of each pair cancel. If $j=2j'$ is even, the two terms are equal, so the sum is $2\sum_{0\le s<K/2}(\omega^2)^{sj'}$ with $0<j'<K/2$, and $(\omega^2)^{K/4}=-1$, so the sum is $0$ by the case $K/2$. For $K=2$ only $j=1$ occurs, which is odd. $\square$

**Theorem C4.4.3.3.16 (convolution and inversion, TAOCP Section 4.3.3, eqs. (36) and (40)).** (a) If $z$ is the cyclic convolution of $x$ and $y$, then $\hat z_s=\hat x_s\hat y_s$ for all $s$. (b) If $K$ is a unit in $R$, then $x_t=K^{-1}\sum_{0\le s<K}\omega^{-st}\hat x_s$. Equivalently, the transform of $\hat x$ is $\hat{\hat x}_r=Kx_{(-r)\bmod K}$.

Node: 4.3.3-thm-convolution · Lean: not yet stated

Part (a) says that the transform turns a convolution into a product by places, and part (b) says that nothing is lost, so the product by places can be transformed back.

*Proof.* (a) $\hat z_s=\sum_r\omega^{sr}\sum_{i+j\equiv r}x_iy_j=\sum_{i,j}\omega^{s(i+j)}x_iy_j=\hat x_s\hat y_s$, since $\omega^K=1$ allows the exponent $s(i+j)$ to be reduced modulo $K$. (b) $\sum_s\omega^{-st}\hat x_s=\sum_{t'}x_{t'}\sum_s\omega^{s(t'-t)}$. By the lemma, applied to $(t'-t)\bmod K$ (allowed since $\omega^K=1$), the inner sum is $K$ if $t'=t$ and $0$ otherwise, since $|t'-t|<K$. The second form follows with $\omega^{-1}$ replaced by $\omega$ and the index $-r$. $\square$

Over the integers modulo $17$ with $\omega=2$ and $K=8$, take $x=(1,1,0,1,0,0,0,0)$ and $y=(1,0,1,1,0,0,0,0)$. The convolution is $z=(1,1,1,3,1,1,1,0)$, for instance $z_3=x_0y_3+x_1y_2+x_2y_1+x_3y_0=1+1+0+1=3$. The hand run of this product through three transforms, in the part Algorithms and programs, shows the transforms multiplying.

A cyclic convolution is a product of numbers only when no term wraps around, and the next theorem gives the length that guarantees it.

**Theorem C4.4.3.3.17 (a product by a convolution and a carry pass, TAOCP Section 4.3.3, eqs. (41) to (44)).** Let $u=\sum_{i<n'}U_iL^i$ and $v=\sum_{j<n''}V_jL^j$ be two numbers with digits in radix $L$ and let $K\ge n'+n''-1$. Pad the digit lists with zeros to length $K$. Then the cyclic convolution of the two padded lists is $W_r=\sum_{i+j=r}U_iV_j$ for $0\le r<K$, and $uv=\sum_rW_rL^r$.

Node: 4.3.3-thm-conv-product · Lean: not yet stated

*Proof.* The congruence $i+j\equiv r\pmod K$ has, for $i<n'$, $j<n''$, $0\le r<K$, only the solution $i+j=r$, since $i+j\le n'+n''-2<K$. So the cyclic convolution has no wrap-around. The identity $uv=\sum_r(\sum_{i+j=r}U_iV_j)L^r$ is the expansion of the product. $\square$

For $L=2$ the numbers $11=(1011)_2$ and $13=(1101)_2$ have digit lists $(1,1,0,1)$ and $(1,0,1,1)$, and $K=8\ge7$. The convolution gives $W=(1,1,1,3,1,1,1,0)$, and $1+2+4+3\cdot8+16+32+64=143=11\cdot13$. The entry $3$ is larger than a digit of radix $2$, which is why the carry pass is needed.

What remains is a ring in which the transform is exact and its multiplications are cheap.

**Theorem C4.4.3.3.18 (the ring $\mathbb Z/(2^m+1)$, TAOCP Section 4.3.3, discussion after eq. (53)).** Let $m$ be a positive integer and $K=2^k$ with $K\mid2m$. In the ring of integers modulo $2^m+1$ the number $\omega=2^{2m/K}$ satisfies $\omega^{K/2}=-1$, and $K$ is a unit. Multiplication by $\omega^j$ is a shift followed by one subtraction of the part that overflows, so it costs $O(m)$ bit operations. If every $W_r$ is at most $2^m$, the three transforms of the product procedure give exact values of the $W_r$.

Node: 4.3.3-thm-ring-transform · Lean: not yet stated

The point is that $2^m\equiv-1$, so a shift past the top bit comes back negated and nothing has to be multiplied.

*Proof.* Since $2^m\equiv-1$, $\omega^{K/2}=2^m\equiv-1$. The modulus $2^m+1$ is odd, so $K=2^k$ is a unit. For $0\le e<m$ and $0\le a\le2^m$ write $a\cdot2^e=h2^m+g$ with $0\le g<2^m$. Then $a2^e\equiv g-h$, and $0\le h\le2^e$. The result is the low part minus the high part, with $2^m+1$ added if it is negative, which is one subtraction of $m$ bits. A shift by $e\ge m$ is a shift by $e-m$ followed by negation, because $2^m\equiv-1$. Any residue $W_r\le2^m$ is the unique residue in $[0,2^m]$ in its class. $\square$

For $m=4$ and $K=8$, $\omega=2^{8/8}=2$ and $2^4=16\equiv-1$ modulo $17$, as in the hand runs below. For $m=8$ and $K=16$ the root is $2^{16/16}=2$ and $2^8=256\equiv-1$ modulo $257$.

The ring replaces approximate complex roots by exact shifts. The pointwise products are products of $m$-bit numbers modulo $2^m+1$, so they are calls to the same method one level down. With $K$ and $m$ both near $\sqrt n$, the cost satisfies a recurrence of the form $T(n)\le K\,T(m)+O(Kmk)$. Schönhage and Strassen used transforms of this kind to reach $O(n\log n\log\log n)$ bit operations; TAOCP cites this bound without proof, and the recurrence is not solved here.

With complex numbers the roots cannot be stored exactly, and the next theorem says how many bits keep the answer correct.

**Theorem C4.4.3.3.19 (the fixed-point precision, TAOCP Section 4.3.3, eqs. (48) to (52)).** Run the product procedure with complex numbers of $m$ bits after the point, with inputs $U_i/2^{k+l}$ so that all values have modulus at most $1$, with the powers of $\omega$ truncated toward zero to modulus at most $1$ and with $\delta=2^{1/2-m}$. If $m\ge3k+2l+\lg k+\tfrac72$, then each $2^{2k+2l}$ times the computed $W'_r$ differs from the exact integer $W_r$ by less than $\tfrac12$, so rounding recovers $W_r$. The conditions $k\ge7$ and $m\ge4k+2l$ imply it.

Node: 4.3.3-thm-precision · Lean: not yet stated

The proof follows the error through the passes: it at most doubles at each pass and gains a fixed amount, so after $k$ passes it is of order $2^k\delta$ times a factor $k$, and the inverse transform and the scaling multiply the error by constants that depend on $2^k$.

*Proof.* One operation $a'\leftarrow\mathrm{trunc}(b'+(\omega^j)'c')$ has error below $\delta+\delta_1+\delta_2+\delta_3$, where $\delta_1,\delta_3$ bound the errors of $b',c'$ and $\delta_2$ that of $(\omega^j)'$, because $|(\omega^j)'c'-\omega^jc|\le\delta_2+\delta_3$ for moduli at most $1$, and $\delta$ bounds the truncation error of the real and imaginary parts. The approximations of $\omega^j$ are products of at most $k$ stored roots, so their errors are below $(2k-1)\delta$. If the errors are below $\epsilon$ before a pass, they are below $2\epsilon+2k\delta$ after it, so after $j$ passes below $(2^j-1)2k\delta$. Thus $|\hat U'_s-\hat U_s|<(2^k-1)2k\delta$ and the same for $\hat V$. A product by places has error below $2(2^k-1)2k\delta+\delta<(4k2^k-2k)\delta$. The inverse transform has error below $2^k(4k2^k-2k)\delta+(2^k-1)2k\delta$ in the sum, and the division by $K$ leaves $|W'_r-W_r|<4k2^k\delta$ for the scaled values. Multiplying by $2^{2k+2l}$ gives an error below $2^{2k+2l+2+\lg k+k+1/2-m}$. This is at most $\tfrac12$ when $m\ge3k+2l+\lg k+\tfrac72$. For $k\ge7$ one has $\lg k+\tfrac72\le k$, so $m\ge4k+2l$ suffices. $\square$

Take a product of two numbers of $n=2^{20}$ bits. With $l=16$ each factor has $n/l=65536$ digits, so $K\ge2\cdot65536-1$ and $k=17$ gives $K=131072$, which also meets $2n\le2^kl<4n$ of eq. (41). The sufficient condition asks for $m\ge4k+2l=100$, while the exact condition asks only for $m\ge3k+2l+\lg k+3.5\approx90.59$, so $m=91$ is enough. For $k=l=20$ the two bounds are $120$ and $\approx107.82$, so the sufficient condition wastes about $12$ bits.

Since $k\le\lg n$ and the choice $k=l$, $m=6k$ meets the sufficient bound once $k$ is large enough, $m$ grows only like $\lg n$. This is why a fixed small number of machine words serves for all inputs that fit in memory.

For a small run of the whole procedure, take $L=16$ ($l=4$), $k=3$, $K=8$, $m=23$, $u=873=(9,6,3)_{16}$ and $v=655=(15,8,2)_{16}$, with digits written least significant first, so $n=10$ bits each. The convolution is $W=(135,162,111,36,6,0,0,0)$, since $W_0=9\cdot15$, $W_1=9\cdot8+6\cdot15$, $W_2=9\cdot2+6\cdot8+3\cdot15$, $W_3=6\cdot2+3\cdot8$, $W_4=3\cdot2$. The condition $m\ge3k+2l+\lg k+\tfrac72=9+8+1.585+3.5=22.09$ holds, though $k<7$. The error bound is $2^{14}\cdot4\cdot3\cdot8\cdot2^{1/2-23}=96\cdot2^{-8.5}\approx0.265<\tfrac12$, so rounding recovers every $W_r$. The actual error is much smaller. Carry the procedure out with truncation to 23 bits after the point of every sum and every product, with $\omega=(1+i)/\sqrt2$ found from $\omega^2=i$ by the half-angle formula of eq. (46) and the other powers as products by eq. (47), and with inputs $U_i/2^7$, so that every $|\hat U_s|$ is at most $0.141$ and every $|\hat V_s|$ at most $0.196$. The values $2^{14}W'_r$ come out as $134.9995$, $161.999$, $111.0$, $35.9995$, $6.0005$, $0.001$, $0.0$, $0.0005$, and the largest deviation from $W$ is $2^{-10}\approx0.00098$, far below the bound $0.265$. Rounding gives $W$. The carry pass in radix $16$: $135=8\cdot16+7$ gives digit $7$ and carry $8$; $162+8=170$ gives digit $10$ and carry $10$; $111+10=121$ gives $9$ and $7$; $36+7=43$ gives $11$ and $2$; $6+2=8$ gives $8$. The digits $(7,10,9,11,8)_{16}$ are $8\cdot65536+11\cdot4096+9\cdot256+10\cdot16+7=571815=873\cdot655$.

The cost of the procedure is the sum of three parts. The roots cost $O(KM)$ with $M$ the cost of one $m$-bit complex product, the three transforms $O(kKM)$, and the carry pass $O(K(k+l))$. With $K\approx n/l$ the total is $O(n)+O(Mnk/l)$.

### Algorithms and programs

The transform can be computed in $K\lg K$ operations because of the splitting that the ideas described. This algorithm carries it out in place.

**Algorithm C4.4.3.3.20 (the fast transform by even and odd outputs).** Input: $K=2^k$, $\omega$ with $\omega^{K/2}=-1$ and an array $a$ of $K$ elements. Output: the array $a'$ with $a'_i=\hat a_{\mathrm{rev}(i)}$, where $\mathrm{rev}$ reverses the $k$ bits of the index.

Node: 4.3.3-alg-fft · Lean: not yet stated

One pass takes each pair $(x_t,x_{t+K/2})$ and replaces it by $(x_t+x_{t+K/2},\ \omega^t(x_t-x_{t+K/2}))$. The first half of the array then holds the data for the even outputs and the second half the data for the odd outputs, both for the root $\omega^2$ and the length $K/2$. The same pass is applied to each half, then to each quarter, and so on.

```text
fft(a, K, omega):
    half <- K / 2
    while half >= 1:
        for s from 0 to K - 1 step 2 * half:
            for i from 0 to half - 1:
                x <- a[s + i];  y <- a[s + i + half]
                a[s + i]        <- x + y
                a[s + i + half] <- (x - y) * omega^(i * K / (2 * half))
        half <- half / 2
    return a
```

Let $g$ be the block size $2\cdot\mathrm{half}$ at a pass, so $g=K$ at the first pass, $K/2$ at the second, and so on. Before a pass, each block of $g$ consecutive entries holds the data of a transform of length $g$ for the root $\omega^{K/g}$, and the pass turns it into two blocks of length $g/2$ for the root $\omega^{2K/g}$, holding the data for the even and the odd outputs. This is the splitting identity: for a block of length $g$ with data $x_t$ and root $\theta=\omega^{K/g}$, which satisfies $\theta^{g/2}=-1$,
$$\hat x_{2s}=\sum_{t<g/2}(\theta^2)^{st}(x_t+x_{t+g/2}),\qquad\hat x_{2s+1}=\sum_{t<g/2}(\theta^2)^{st}\,\theta^t(x_t-x_{t+g/2}).$$
It holds because $\theta^{2s(t+g/2)}=\theta^{2st}$ and $\theta^{(2s+1)(t+g/2)}=-\theta^{(2s+1)t}$. The root $\theta^2$ has $(\theta^2)^{g/4}=-1$, so the two halves are transforms of the same kind. The twiddle $\theta^t$ is $\omega^{tK/g}=\omega^{i\,K/(2\,\mathrm{half})}$ with $i=t$. At block size $1$ the entry is the value itself. By induction on the blocks, the entry at position $i$ at the end is the output with frequency $\mathrm{rev}(i)$: the top bit of $i$ is the parity of the frequency, and the lower bits are the bits of the half-frequency, reversed.

Take $\omega=2$ modulo $17$, $K=8$, $x=(1,1,0,1,0,0,0,0)$. The twiddles are $\omega^i=1,2,4,8$ in the pass with $\mathrm{half}=4$, $\omega^{2i}=1,4$ with $\mathrm{half}=2$, and $1$ in the last pass.

| after | array (mod 17) | how |
|---|---|---|
| start | $1,1,0,1,0,0,0,0$ | |
| pass 1 | $1,1,0,1,\ 1,2,0,8$ | sums $1,1,0,1$; differences $1,1,0,1$ times $1,2,4,8$ |
| pass 2 | $1,2,1,0,\ 1,10,1,10$ | in $(1,1,0,1)$: sums $1,2$, differences $1,0$; in $(1,2,0,8)$: sums $1,10$, differences $1,\ (2-8)\cdot4=-24\equiv10$ |
| pass 3 | $3,16,1,1,\ 11,8,11,8$ | sums and differences of neighbours |

The last row is $\hat x$ in bit-reversed order. Position $1$ holds $\hat x_4$ and position $4$ holds $\hat x_1$, so $\hat x=(3,11,1,11,16,8,1,8)$. A direct check of two entries: $\hat x_1=1+2+2^3=11$, and $\hat x_4=1+16+16^3\equiv1-1-1=-1\equiv16$ since $16\equiv-1$.

There are $k$ passes of $K/2$ pairs. Each pair costs one addition, one subtraction and one multiplication by a power of $\omega$, so $\tfrac12Kk$ multiplications and $Kk$ additions in all. The powers $\omega^j$ with $0\le j<K/2$ are computed once, and the total transform is $O(K\log K)$ ring operations.

The transform is now one ingredient of the product, which assembles the theorems of this file.

**Algorithm C4.4.3.3.21 (a product through three transforms).** Input: digit lists $U,V$ of at most $n'$ and $n''$ digits in radix $L=2^l$, a length $K=2^k\ge n'+n''-1$, a ring with a root $\omega$ as above in which $K$ is a unit and every $W_r$ is represented exactly. Output: the digits of $uv$.

Node: 4.3.3-alg-transform-multiply · Lean: not yet stated

Transform both lists, multiply by places, transform back with $\omega^{-1}$, divide by $K$, and do the carry pass.

```text
transform_multiply(U, V, K, omega):
    pad U and V with zeros to length K
    A <- fft(U, K, omega)                    # A[i] holds the transform at frequency rev(i)
    B <- fft(V, K, omega)
    for i from 0 to K - 1:
        C[rev(i)] <- A[i] * B[i]             # C is the product by places, in natural order
    D <- fft(C, K, omega^(-1))               # D[i] holds K * W[rev(i)]
    for r from 0 to K - 1:
        W[r] <- D[rev(r)] / K
    carry <- 0
    for r from 0 to K - 1:
        t <- W[r] + carry
        digit[r] <- t mod L
        carry <- floor(t / L)
    return digit and the final carry
```

The array `fft` takes natural order and returns bit-reversed order, so one permutation of $K$ entries is needed before the inverse transform and one after it. Each costs $O(K)$. Exercise 4.3.3-8 asks whether the permutations can be dropped.

After the three transforms and the division, $W_r=\sum_{i+j=r}U_iV_j$ in the ring: the convolution theorem gives $\widehat W=\hat U\hat V$ place by place, the inversion theorem recovers $W$, and Theorem C4.4.3.3.17 shows that $W$ has no wrap-around and $uv=\sum W_rL^r$. The carry loop keeps the invariant $\sum_{r'<r}\mathrm{digit}_{r'}L^{r'}+\mathrm{carry}\cdot L^{r}=\sum_{r'<r}W_{r'}L^{r'}$. It holds at $r=0$ with carry $0$, and each step adds $W_r$ to the carry, splits off the digit $t\bmod L$ and keeps $\lfloor t/L\rfloor$. At the end the digits and the final carry represent $uv$.

Take radix $L=2$, $K=8$, modulus $17$, $\omega=2$, and $u=(1,1,0,1)$ and $v=(1,0,1,1)$, that is $u=11$ and $v=13$ with the least significant digit first. The transforms in natural order are $\hat U=(3,11,1,11,16,8,1,8)$ and $\hat V=(3,13,13,16,1,14,4,12)$. The product by places, in natural order, is $(9,7,13,6,16,10,4,11)$ since $3\cdot3=9$, $11\cdot13=143\equiv7$, $1\cdot13=13$, $11\cdot16=176\equiv6$, $16\cdot1=16$, $8\cdot14=112\equiv10$, $1\cdot4=4$, $8\cdot12=96\equiv11$. Also $\omega^{-1}=9$ and $K^{-1}=15$ modulo $17$, since $2\cdot9=18\equiv1$ and $8\cdot15=120\equiv1$. Transforming the product with $\omega^{-1}=9$ and multiplying by $15$ gives $W=(1,1,1,3,1,1,1,0)$. The carry pass is: $r=0$: $t=1$, digit $1$, carry $0$; $r=1$: digit $1$; $r=2$: digit $1$; $r=3$: $t=3$, digit $1$, carry $1$; $r=4$: $t=2$, digit $0$, carry $1$; $r=5$: $t=2$, digit $0$, carry $1$; $r=6$: $t=2$, digit $0$, carry $1$; $r=7$: $t=1$, digit $1$, carry $0$. The digits from the least significant are $(1,1,1,1,0,0,0,1)$, which is $1+2+4+8+128=143=11\cdot13$.

The cost is three transforms, plus $O(K)$ for the permutations, the product by places and the carry pass. With $K=O(n)$ digits this is $O(K\log K)$ ring operations.

The fast transform needs $O(K)$ stored powers of $\omega$. The inverse transform uses $\omega^{-j}=\omega^{K-j}=-\omega^{K/2-j}$ for $0<j<K/2$, so no new table is needed: read the table of $\omega^j$, $0\le j<K/2$, backwards and change the sign. In the integer ring every twiddle is a shift, so the pass is one rotate, one add and one subtract per pair. In the complex version the two real arrays are best kept together, to give one pass over the memory.

TAOCP quotes three limits without proof, and they are quoted here the same way. The recurrence $T(n)=O(n\,T(\log n))$, from $m\approx6\lg n$ and the same method one level down, gives the bound (53) of the form $T(n)\le Cn(C\lg n)(C\lg\lg n)\cdots$. The integer-ring method improves it to $O(n\log n\log\log n)$ on a Turing machine. On a random-access machine whose words have a bounded number of bits, and where a memory access costs time proportional to the length of the address, the choice $k=l$, $m=6k$ with a table of all small products gives $O(n\log n)$. A pointer machine multiplies in $O(n)$ steps (Exercise 4.3.3-12).

### The exercises

Exercise 4.3.3-9, which replaces $\omega$ by a power $\omega^q$ in the transform, is the best first exercise for the definition. Exercise 4.3.3-8 asks whether the bit reversal can be ignored, and Exercise 4.3.3-10 asks for the size of the numbers computed in each pass, which tests the error analysis. Exercise 4.3.3-16 leads further, to an $O(K\log K)$ transform when $K$ is not a power of $2$, and Exercise 4.3.3-12 asks for the proof of the linear-time bound on a pointer machine. The table of all exercises of the section is in the fourth file.

### Lean

Little of this part is formalised. The one theorem about the transform is the effect of replacing $\omega$ by $\omega^q$: the new transform is the old one read at the index $(qs)\bmod K$, which is Exercise 4.3.3-9 and is stated and proved among the exercise solutions. The definition of the transform, the convolution theorems, the ring $\mathbb Z/(2^m+1)$, the precision theorem and the two algorithms are not stated, so the Node lines above say so.

### Notes and history

V. Strassen found the multiplication through a fast Fourier transform in 1968, and A. Schönhage and Strassen published the refined methods, including the one over the integers modulo $2^e+1$, in Computing 7 (1971). J. M. Pollard worked out similar all-integer methods on his own in the same year (Math. Comp. 25, 1971). The fast transform of a power-of-two length is an old algorithm, brought to general use by Cooley and Tukey in 1965. The error analysis of the fixed-point version above is that of TAOCP, and its constants are not the best possible.
