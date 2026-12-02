---
title: Frequency of access
follows: "6.1"
nodes: ["6.1-(3)", "6.1-(4)", "6.1-(5)", "6.1-(6)", "6.1-(7)", "6.1-(8)", "6.1-(9)", "6.1-(10)", "6.1-(11)", "6.1-(12)", "6.1-(13)", "6.1-(14)", "6.1-(15)", "6.1-(16)", "6.1-table-averages"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Frequency of access

### Overview

Real files are not read uniformly: a few records are wanted again and again and most are rarely touched. Give record $k$ the probability $p_k$, with $p_1+\cdots+p_N=1$, and the mean number of comparisons in a successful search is no longer $(N+1)/2$ but depends on how the table is ordered. Section 6.1 shows that the likely records belong first, and then asks how small the mean becomes for the distributions that occur in practice: the geometric, the wedge, Zipf's law, a law of the 80-20 kind, a variant with a free exponent, and the distribution of Yule. Each closed form is proved below and compared with exact values in a table. The tools are finite sums, the harmonic numbers and the integral bounds of P5.

### The ideas

If record $k$ sits at position $k$ and is wanted with probability $p_k$, a successful sequential search makes $k$ comparisons with probability $p_k$, so the mean is $\sum k\,p_k$. This number depends both on the distribution and on the order of the table.

The order that minimises it is the obvious one. Swapping two neighbours that stand in the wrong order lowers the mean by the difference of their probabilities, so the least mean occurs when the probabilities fall. Every later formula is the mean at this best order.

The mean has a second form, $\sum_{n=0}^{N-1}(1-P_n)$ with $P_n=p_1+\cdots+p_n$: it adds up, for each $n$, the probability that the search goes beyond position $n$. This form is the convenient one when the partial sums of the distribution are simple, as they are for the law of the 80-20 kind.

What matters about a distribution is how heavy its head is. The geometric one has a bounded mean. Zipf's law gives a mean near $N/\ln N$, much below $N/2$. The laws with an exponent $\theta$ between $0$ and $1$ have a mean that is the fixed fraction $\theta/(\theta+1)$ of $N$.

The asymptotic forms and the exact values differ widely for $N$ of a few hundred, because the correction terms shrink slowly, like $N^{-\theta}$ with $\theta$ near $0.14$. The table of exact values at the end of the part makes the gap visible.

### Definitions, results and proofs

The first step is to name the quantity that all the distributions will be compared by.

**Definition C6.6.1.9 (the mean cost of a search under a distribution).** Let record $R_k$ at position $k$ be wanted with probability $p_k$, where $p_k\ge0$ and $p_1+\cdots+p_N=1$. The mean number of comparisons of a successful sequential search is $C_N=p_1+2p_2+\cdots+Np_N$.

Node: 6.1-(3) · Lean: `TAOCP.S6_1.expCost`, `TAOCP.S6_1.expCost_eq_sum_seqCost`

This is the mean of the variable $C$ of the first file, taken over the distribution; for the uniform distribution it is $(N+1)/2$. Because it uses the positions in the table, $C_N$ changes when the records are rearranged. With $N=3$ and $(p_1,p_2,p_3)=(\tfrac12,\tfrac13,\tfrac16)$ the mean is $\tfrac12+\tfrac23+\tfrac12=\tfrac53$, while the same probabilities in the order $(\tfrac16,\tfrac13,\tfrac12)$ give $\tfrac16+\tfrac23+\tfrac32=\tfrac73$. For $N=2$ and $p=(0.9,\,0.1)$ the mean is $0.9+0.2=1.1$, nearly a single comparison.

The two orders of the example suggest the general rule, and it is true.

**Theorem C6.6.1.10 (the best order).** Among all orders of the records, $C_N$ is least when $p_1\ge p_2\ge\cdots\ge p_N$. An order is a minimum if and only if its probabilities form a non-increasing sequence.

Node: 6.1-(4) · Lean: `TAOCP.S6_1.expCost_le_comp_perm`, `TAOCP.S6_1.exists_antitone_optimal`

This is the rearrangement inequality for the weights $1,2,\ldots,N$, and the proof below is by exchange: a rise between neighbours can always be removed with profit. For the probabilities $\{0.5,0.3,0.2\}$ the six orders have the means $1.7$ for $(0.5,0.3,0.2)$, $1.8$ for $(0.5,0.2,0.3)$, $1.9$ for $(0.3,0.5,0.2)$, $2.2$ for $(0.3,0.2,0.5)$, $2.1$ for $(0.2,0.5,0.3)$ and $2.3$ for $(0.2,0.3,0.5)$; for the first, $0.5+0.6+0.6=1.7$. The least is $1.7$ at the falling order. With equal probabilities all orders have the same mean, which is why the theorem says "non-increasing".

*Proof.* Let $q_1,\ldots,q_N$ be the probabilities in the order of the table. Suppose $q_i<q_{i+1}$ for some $i$, and swap the two records. The mean changes by $\bigl(i\,q_{i+1}+(i+1)q_i\bigr)-\bigl(i\,q_i+(i+1)q_{i+1}\bigr)=q_i-q_{i+1}<0$, so an order that has a rise is not a minimum. There are finitely many orders, so a minimum exists, and by what was just shown it has no rise, that is $q_1\ge\cdots\ge q_N$. All non-increasing orders list the same numbers in the same sequence, so they have the same mean, and every minimum is one of them. $\blacksquare$

Now the means at the best order can be computed, starting with two distributions that can be summed by hand.

**Theorem C6.6.1.11 (the geometric and the wedge distribution).** (a) For $p_k=2^{-k}$ with $1\le k\le N-1$ and $p_N=2^{1-N}$, the mean is $C_N=2-2^{1-N}$. (b) For $p_k=c\,(N+1-k)$ with $c=2/(N(N+1))$, the mean is $C_N=(N+2)/3$.

Node: 6.1-(5) · Lean: `TAOCP.S6_1.expCost_binary`

In part (a) the mean stays below $2$ however large the table is, because the head of the distribution carries almost all the weight. Part (b) is the wedge, where the probabilities fall along a straight line, and there the best order saves a third of the time of the random order: $(N+2)/3$ divided by $(N+1)/2$ tends to $2/3$. Both distributions are probability distributions. In (a), $\sum_{k=1}^{N-1}2^{-k}=1-2^{1-N}$ and $p_N=2^{1-N}$ make up the rest; in (b), $c\cdot N(N+1)/2=1$.

For (a) with $N=4$ the probabilities are $\frac12,\frac14,\frac18,\frac18$ and the mean is $\frac12+\frac12+\frac38+\frac48=\frac{15}8=2-\frac18$. For (b) with $N=4$ they are $\frac4{10},\frac3{10},\frac2{10},\frac1{10}$ and the mean is $\frac{4+6+6+4}{10}=2=\frac{4+2}3$.

*Proof.* (a) First, $\sum_{k=1}^{m}k2^{-k}=2-(m+2)2^{-m}$ by induction on $m$. For $m=1$ both sides are $\frac12$. The step adds $(m+1)2^{-m-1}$ to get $2-(m+2)2^{-m}+(m+1)2^{-m-1}=2-2^{-m-1}(2m+4-m-1)=2-(m+3)2^{-m-1}$, which is the formula for $m+1$. With $m=N-1$ the mean is $C_N=2-(N+1)2^{1-N}+N\,2^{1-N}=2-2^{1-N}$. (b) $C_N=c\sum_{k=1}^Nk(N+1-k)=c\bigl[(N+1)\tfrac{N(N+1)}2-\tfrac{N(N+1)(2N+1)}6\bigr]=c\,\tfrac{N(N+1)}6\bigl[3(N+1)-(2N+1)\bigr]=\tfrac{2}{N(N+1)}\cdot\tfrac{N(N+1)(N+2)}6=\tfrac{N+2}3$. $\blacksquare$

Text, however, does not follow a geometric or a straight-line law. The distribution that fits word counts is harmonic.

**Theorem C6.6.1.12 (Zipf's law).** For $p_k=c/k$ with $c=1/H_N$, the mean is $C_N=N/H_N$. Since $H_N=\ln N+\gamma+O(1/N)$, the mean is $\dfrac N{\ln N+\gamma}\bigl(1+O(1/(N\ln N))\bigr)$, which is $\dfrac N{\ln N}(1+o(1))$.

Node: 6.1-(8) · Lean: `harmonic`, `log_add_one_le_harmonic`, `harmonic_le_one_add_log`, from Mathlib

In a text the $k$-th most common word is about $1/k$ as frequent as the most common one, which is the law that gives the distribution its name. The mean grows almost like $N$ divided by a logarithm, far below the $N/2$ of a uniform table. For $N=4$, $H_4=\frac{25}{12}$ and the mean is $4\cdot\frac{12}{25}=\frac{48}{25}=1.92$. For $N=1000$ it is $133.592$ to three decimals, and the form $N/(\ln N+\gamma)$ gives $133.601$, so the asymptotic form is already good to a few parts in ten thousand.

*Proof.* Each term $k\cdot\frac{c}{k}$ equals $c$, so $C_N=cN=N/H_N$. The expansion of $H_N$ is the standard one (P5), and dividing by it gives $N/(\ln N+\gamma+O(1/N))=N/(\ln N+\gamma)\cdot(1+O(1/(N\ln N)))$. $\blacksquare$

Zipf's law is one of a family. The 80-20 rule describes the whole family by what it says about the head of the file.

**Definition C6.6.1.13 (the $a$-$b$ law and the exponent $\theta$).** Let $P_n=p_1+\cdots+p_n$. A distribution obeys the $a$-$b$ law, with $0<b<a<1$, if $P_{bn}=a\,P_n$ for every $n$ with $bn$ an integer. So the most active fraction $b$ of the file gets the fraction $a$ of the accesses, and the same holds again inside every leading part of the file. The case $a=0.8$, $b=0.2$ is the 80-20 rule. Put $\theta=\ln a/\ln b$ and $c=1/N^\theta$. The distribution $p_k=c\,(k^\theta-(k-1)^\theta)$ for $1\le k\le N$ has $P_n=(n/N)^\theta$ for every $n$, so it obeys the law exactly at every $n$ with $bn$ an integer. The sum $a+b$ need not be $1$.

Node: 6.1-(10) · Lean: not yet stated

The ratio $P_{bn}/P_n=(bn/N)^\theta/(n/N)^\theta$ equals $b^\theta=a$ for every $n$, which is why this choice of $\theta$ works. For $a=0.8$ and $b=0.2$ the exponent is $\theta=\ln0.8/\ln0.2=0.13865$ to five decimals. The probabilities are positive and fall with $k$, because $x\mapsto x^\theta$ is concave for $0<\theta<1$.

For the 80-20 rule with $N=10$ the probabilities, to four decimals, are $0.7267,\ 0.0733,\ 0.0463,\ 0.0344,\ 0.0277,\ 0.0233,\ 0.0201,\ 0.0178,\ 0.0160,\ 0.0145$. The first two sum to $0.8$, so $20$ percent of the records take $80$ percent of the requests, as the rule says. For the 90-30 rule, $\theta=\ln0.9/\ln0.3=0.08751$, and $0.3^{\theta}=0.9$.

The definition gives the partial sums at once, and with them the mean.

**Theorem C6.6.1.14 (the mean under the exact $a$-$b$ law).** For the distribution of the definition above, $C_N=N-N^{-\theta}\sum_{n=1}^{N-1}n^\theta$, and $C_N=\dfrac{\theta}{\theta+1}N+O(1)$.

Node: 6.1-(11) · Lean: not yet stated

The tail form of the mean makes this case short, since $P_n=(n/N)^\theta$ is known. For the 80-20 rule the constant is $\theta/(\theta+1)=0.12176$ to five decimals, the "$0.122N$" of the section. For $N=10$ the formula gives $2.000$ to three decimals, and the direct sum $\sum kp_k$ with the probabilities above gives the same, $1.9996$. For $N=1000$ the mean is $122.414$ against $0.12176\cdot1000=121.76$, a gap of $0.65$, so the line $0.122N$ is accurate already there.

*Proof.* The tail form $C_N=\sum_{n=0}^{N-1}(1-P_n)$ comes from writing $kp_k=\sum_{n=0}^{k-1}p_k$ and swapping the two sums: $\sum_{k}\sum_{n<k}p_k=\sum_n\sum_{k>n}p_k=\sum_{n=0}^{N-1}(1-P_n)$. With $P_n=(n/N)^\theta$ and $P_0=0$ this is $N-N^{-\theta}\sum_{n=1}^{N-1}n^\theta$. For $0<\theta<1$ the function $x^\theta$ increases, so $\int_0^{N-1}x^\theta\,dx\le\sum_{n=1}^{N-1}n^\theta\le\int_1^Nx^\theta\,dx$. Both integrals are $\frac{N^{\theta+1}}{\theta+1}+O(N^\theta)$, so $C_N=N-\frac N{\theta+1}+O(1)=\frac\theta{\theta+1}N+O(1)$. $\blacksquare$

The exact law has a differences-of-powers form that is awkward to handle. A plain power of $k$ is simpler, and the next theorem asks whether it behaves the same way.

**Theorem C6.6.1.15 (the distribution with the exponent $1-\theta$).** Let $0<\theta<1$, $p_k=c/k^{1-\theta}$ and $c=1/H_N^{(1-\theta)}$, where $H_N^{(s)}=\sum_{k=1}^Nk^{-s}$. Then $C_N=H_N^{(-\theta)}/H_N^{(1-\theta)}=\dfrac{\theta}{\theta+1}N+O(N^{1-\theta})$.

Node: 6.1-(13) · Lean: not yet stated

The leading term is the same as for the exact law, but the error is much larger. For $\theta=1$ the distribution is uniform and for $\theta=0$ it is Zipf's law, so it interpolates between them. The error $O(N^{1-\theta})$ is nearly as large as the main term when $\theta$ is small, so the ratio $C_N/N$ settles slowly: it is $0.238$ at $N=100$ and $0.188$ at $N=1000$, against the limit $0.122$. For $\theta=\frac12$ and $N=4$ the sums are $H_4^{(1/2)}=1+0.70711+0.57735+0.5=2.78446$ and $H_4^{(-1/2)}=1+1.41421+1.73205+2=6.14626$, so $C_4=2.2073$. For $N=10$ and $\theta=0.13865$ the mean is $3.700$, and the first two probabilities add up to $0.4632$, far from the $0.8$ of the exact law.

*Proof.* The first equality is $\sum k\cdot ck^{\theta-1}=c\sum k^\theta$. Since $k^\theta$ increases, $\frac{N^{\theta+1}}{\theta+1}\le\sum_{k=1}^Nk^\theta\le\frac{(N+1)^{\theta+1}-1}{\theta+1}$, and by the mean value theorem $(N+1)^{\theta+1}-N^{\theta+1}\le(\theta+1)(N+1)^\theta$, so the sum is $\frac{N^{\theta+1}}{\theta+1}+O(N^\theta)$. Since $k^{\theta-1}$ decreases, $\frac{(N+1)^\theta-1}\theta\le\sum_{k=1}^Nk^{\theta-1}\le1+\frac{N^\theta-1}\theta$, and this sum is $\frac{N^\theta}\theta+O(1)$. The ratio is $\dfrac{N^{\theta+1}/(\theta+1)\,(1+O(1/N))}{N^\theta/\theta\,(1+O(N^{-\theta}))}=\dfrac{\theta N}{\theta+1}\bigl(1+O(N^{-\theta})\bigr)$, which is the claim. $\blacksquare$

If the exponent is pushed below zero the head becomes heavier than in Zipf's law, and the behaviour changes in kind: the normalising sum converges.

**Theorem C6.6.1.16 (the distribution of Schwartz, a negative exponent).** Let $-1<\theta<0$ and use the distribution of the last theorem. Then $C_N=\dfrac{N^{1+\theta}}{(1+\theta)\,\zeta(1-\theta)}+O\!\left(N^{1+2\theta}+1\right)$.

Node: 6.1-(15) · Lean: not yet stated

With $\theta<0$ the series $\sum k^{\theta-1}$ converges, so the normalising sum tends to the constant $\zeta(1-\theta)$ and the mean grows like a power of $N$ below $1$. This distribution fits word counts better than Zipf's law. For $\theta=-\frac12$, $\zeta(\frac32)=2.612375\ldots$ and the main term is $N^{1/2}/(\frac12\cdot2.612375)=0.76559\,N^{1/2}$. At $N=1000$ the exact mean is $24.244$ and the main term is $24.210$; at $N=10000$ they are $76.588$ and $76.559$. A table ten times larger costs only about three times as much per search.

*Proof.* Now $k^\theta$ decreases, so $\int_1^{N+1}x^\theta\,dx\le\sum_{k=1}^Nk^\theta\le1+\int_1^Nx^\theta\,dx$, and the sum is $\frac{N^{1+\theta}}{1+\theta}+O(1)$. The tail satisfies $\sum_{k>N}k^{\theta-1}\le\int_N^\infty x^{\theta-1}dx=\frac{N^\theta}{-\theta}$, so $H_N^{(1-\theta)}=\zeta(1-\theta)+O(N^\theta)$. Dividing, $C_N=\frac{N^{1+\theta}}{1+\theta}\cdot\frac{1+O(N^{-1-\theta})}{\zeta(1-\theta)\,(1+O(N^\theta))}=\frac{N^{1+\theta}}{(1+\theta)\zeta(1-\theta)}\bigl(1+O(N^\theta)\bigr)+O(1)$, and $N^{1+\theta}\cdot N^\theta=N^{1+2\theta}$. $\blacksquare$

One more family covers Zipf's law and the uniform law with a single formula, and it arises from a model of growth rather than from a fit.

**Definition C6.6.1.17 (the distribution of Yule).** For $\theta<2$ with $\theta\ne0$ and $\theta\ne1$, the distribution of Yule has $p_k=c\,\dfrac{(k-1)!}{(2-\theta)(3-\theta)\cdots(k-\theta)}$ for $1\le k\le N$, with $p_1=c$. The constant is $c=\dfrac{\theta}{(1-\theta)(r_N-1)}$, where $r_N=\dfrac{N!}{(1-\theta)(2-\theta)\cdots(N-\theta)}$. For $\theta=0$ it is Zipf's law and for $\theta=1$ it is the uniform distribution.

Node: 6.1-(16) · Lean: not yet stated

The constant comes from a telescoping sum. Let $r_k=k!/((1-\theta)\cdots(k-\theta))$ with $r_0=1$, so that $p_k=c(1-\theta)\,r_k/k$. Since $r_k=r_{k-1}\cdot\frac{k}{k-\theta}$, one gets $r_{k-1}-r_k=-\theta\,r_k/k$, hence $\sum_{k=1}^Nr_k/k=(r_N-1)/\theta$, and the sum of the $p_k$ is $c(1-\theta)(r_N-1)/\theta=1$, which gives $c$. For large $k$ the probability $p_k$ is roughly proportional to $k^{\theta-1}$, the shape of the power law above.

For $\theta=-1$ the product reduces to $p_k=c\cdot\frac{2}{k(k+1)}$ and $r_N=\frac1{N+1}$, so $c=\frac{N+1}{2N}$. For $N=4$ the probabilities are $\frac58,\frac5{24},\frac5{48},\frac1{16}$, with sum $\frac{30+10+5+3}{48}=1$, and the mean is $\frac58+\frac5{12}+\frac5{16}+\frac14=\frac{77}{48}$. For $\theta=0$ the factor is $(k-1)!/k!=1/k$, so $p_k=c/k$ with $c=1/H_N$, and for $N=4$ the probabilities are $\frac{12}{25},\frac6{25},\frac4{25},\frac3{25}$, which is Zipf's law again.

*Proof.* The relation $r_{k-1}-r_k=r_{k-1}\bigl(1-\frac{k}{k-\theta}\bigr)=-\theta\,\frac{r_{k-1}}{k-\theta}=-\theta\,\frac{r_k}k$ holds because $r_k=r_{k-1}\cdot\frac{k}{k-\theta}$. Summing over $k=1,\ldots,N$ gives $1-r_N=-\theta\sum r_k/k$, which is the sum above. The values of $c$ for $\theta=-1$ and the limits $\theta\to0,1$ follow by direct substitution. $\blacksquare$

### Algorithms and programs

This part has no algorithm: the distributions are inputs to the analysis of Algorithm 6.1Q and of the move-to-front rule in the next file.

The tables give the mean $C_N$ of a successful search at the best order for eight distributions. The fractions are exact and the decimals are rounded to three places.

| $N$ | uniform | geometric | wedge |
|---|---|---|---|
| 2 | 3/2 | 3/2 | 4/3 |
| 3 | 2 | 7/4 | 5/3 |
| 4 | 5/2 | 15/8 | 2 |
| 5 | 3 | 31/16 | 7/3 |
| 8 | 9/2 | 255/128 | 10/3 |
| 10 | 11/2 | 1023/512 | 4 |
| 16 | 17/2 | 65535/32768 | 6 |
| 20 | 21/2 | 1048575/524288 | 22/3 |

| $N$ | Zipf | exact 80-20 | $\theta=0.13865$, power | $\theta=-0.5$, power | Yule, $\theta=-1$ |
|---|---|---|---|---|---|
| 5 | 2.190 | 1.418 | 2.299 | 1.836 | 1.740 |
| 10 | 3.414 | 2.000 | 3.700 | 2.516 | 2.222 |
| 20 | 5.559 | 3.192 | 6.247 | 3.499 | 2.778 |
| 50 | 11.113 | 6.814 | 13.154 | 5.471 | 3.589 |
| 100 | 19.278 | 12.882 | 23.763 | 7.704 | 4.239 |
| 1000 | 133.592 | 122.414 | 188.425 | 24.244 | 6.493 |

The exact 80-20 distribution of Eq. (11) puts probability $0.800$ on the first $20$ of $100$ records, whereas the power law of Eq. (13) with the same $\theta$ puts only $0.615$ there, so the power law models the 80-20 rule well only for large $N$. The Yule column equals $\frac{N+1}N(H_{N+1}-1)$, which grows like $\ln N$, far slower than any of the power laws.

### The exercises

Exercise 6.1-7, the mean for the geometric distribution, is a sum of the kind in Theorem C6.6.1.11 and a good first step. Exercise 6.1-8 gives the asymptotic series of $H_n^{(x)}$, which sharpens the proofs of the two power law theorems. Exercise 6.1-9 compares the three distributions (11), (13) and (16), and Exercise 6.1-10 asks for the worst order.

| Exercise | Rating | Markers | Solution |
|---|---|---|---|
| 6.1-7 | 20 | M | X3, Exercise 6.1-7 |
| 6.1-8 | 22 | HM | X3, Exercise 6.1-8 |
| 6.1-9 | 28 | ▶ HM | X3, Exercise 6.1-9 |
| 6.1-10 | 20 | M | X3, Exercise 6.1-10 |

### Lean

The Lean file for Section 6.1 defines the mean cost $C_N=\sum(i+1)p_i$ for probabilities $p_0,\ldots,p_{N-1}$ and links it to the search on a list. It proves that decreasing probabilities give the least cost, that reversing an arrangement sends the cost $C$ to $N+1-C$, and that the geometric distribution has mean $2-2^{-n}$ for $n+1$ records. The wedge law is not covered. For Zipf's law the reader is pointed to the harmonic number of Mathlib and its two logarithmic bounds, since the project has no statement of the theorem itself. The $a$-$b$ law and the distributions of Schwartz and Yule are left out, so the asymptotic claims of this file rest on the proofs above. Exercises 6.1-7, 6.1-10, 6.1-14 (the rearrangement inequality for real numbers) and 6.1-16 (the order of tests by the ratio $T/(1-p)$) are stated and proved.

### Notes and history

The geometric and wedge distributions are artificial, and the text of the section says so. Zipf's law is named for G. K. Zipf, who observed it for words in 1935 and for the sizes of cities. The law of the 80-20 kind and the distribution with an exponent come from the study of wealth by V. Pareto (1897), and C. Gini (1910) explained the ratios of the $a$-$b$ form. The word counts of E. S. Schwartz (1963) fit a negative exponent better than Zipf's law. G. U. Yule introduced his distribution in a study of the growth of species (1924).
