---
title: The self-organizing file
follows: "6.1"
nodes: ["6.1-def-mtf", "6.1-(17)", "6.1-(18)", "6.1-alg-mtf", "6.1-note-compare"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The self-organizing file

### Overview

The best order of a table needs the probabilities of the records, and a program often does not know them. Section 6.1 describes a rule that needs no counts at all: after a successful search, move the record to the front. The question is what this costs on the average compared with the best fixed order. For independent requests the mean number of comparisons has a limit that can be written down, and the limit lies between the best mean and twice the best mean. Under Zipf's law the rule loses a factor that tends to $\ln4$, and a table of exact values shows how slowly it gets there. The proofs use pairs of records, and the distributions of the previous file supply the examples.

### The ideas

After a request a record sits at the front, so over a long run a record that is requested often is usually near the front, because it was moved there recently. The rule is a cheap way of learning the frequencies.

To make this exact, look at pairs. The position of a record is $1$ plus the number of records in front of it. For two records $i$ and $j$, a request for any other record leaves their relative order alone, and only a request for $i$ or for $j$ changes it. So $j$ is in front of $i$ if and only if the last request among the two was for $j$. This one fact gives the mean position of every record.

As the number of requests grows, the probability that the last request among $i$ and $j$ was for $j$ tends to $p_j/(p_i+p_j)$. The mean position of $i$ therefore tends to $1+\sum_{j\ne i}p_j/(p_i+p_j)$, and the mean cost is the average of these over $i$ with weights $p_i$.

The limit is above the best mean, since the best order is the least of all orders. It is below twice the best mean minus one, because each pair term is at most the smaller of the two probabilities. For Zipf's law the ratio of the limit to the best mean is about $\ln4=1.386$ for large $N$.

Keeping the order costs one pointer move per search: in a linked list the move takes constant time once the record has been found.

### Definitions, results and proofs

The rule has to be stated as a random process before a limit can be taken.

**Definition C6.6.1.18 (the move-to-front rule and its limiting mean).** A table of $N$ records is searched by independent requests. The request at each time is for record $i$ with probability $p_i>0$, and $p_1+\cdots+p_N=1$. After a request the requested record is moved to the front and the other records keep their order. Let $\bar C_N$ be the limit, as the time $t$ tends to infinity, of the mean number of comparisons of the request at time $t$, where the list at time $0$ has any fixed order.

Node: 6.1-def-mtf · Lean: not yet stated

The list at time $t$ is a random permutation that depends on the earlier requests, and the mean cost of the next request is the mean position of the requested record. The proof below shows that the limit does not depend on the first order. The condition $p_i>0$ keeps the proof short: a record that is never requested merely drifts to the back.

If $p_i=1/N$ for all $i$, the limit is $(N+1)/2$, the mean of a table in random order, because nothing can be learned from uniform requests. If $N=2$ and $p=(0.9,0.1)$ and the list is $(2,1)$, a request for record $1$ (probability $0.9$) costs $2$ comparisons and gives the list $(1,2)$, after which a second request for record $1$ costs only $1$.

**Theorem C6.6.1.19 (the limit of the move-to-front rule).** For $p_i>0$ for all $i$,
$$\bar C_N=1+\sum_{i\ne j}\frac{p_ip_j}{p_i+p_j}=1+2\sum_{1\le i<j\le N}\frac{p_ip_j}{p_i+p_j}.$$
$$C_N\le\bar C_N\le2C_N-1\quad\text{if }p_1\ge p_2\ge\cdots\ge p_N\text{, with }C_N\text{ the best mean of the previous part.}$$

Node: 6.1-(17) · Lean: not yet stated

The first formula is the mean position of the requested record, and the second is the same sum with each pair counted once and doubled. The bound by $2C_N-1$ says that the rule is never worse than twice the best order. For the uniform distribution the three numbers $\bar C_N$, $C_N$ and $2C_N-1$ are $(N+1)/2$, $(N+1)/2$ and $N$.

Take $N=3$ and $p=(\frac12,\frac13,\frac16)$. The three pair terms are $\frac{(1/2)(1/3)}{5/6}=\frac15$, $\frac{(1/2)(1/6)}{2/3}=\frac18$ and $\frac{(1/3)(1/6)}{1/2}=\frac19$, with sum $\frac{72+45+40}{360}=\frac{157}{360}$, so $\bar C_3=1+\frac{157}{180}=\frac{337}{180}=1.872$ to three decimals. The best mean is $C_3=\frac12+\frac23+\frac12=\frac53=1.667$ and $2C_3-1=\frac73=2.333$, so the rule costs about $12$ percent more than the best order here, well inside the bound. For the uniform case with $N=4$, each term is $\frac{(1/4)^2}{1/2}=\frac18$ and there are $6$ pairs, so $\bar C_4=1+2\cdot\frac68=\frac52$.

*Proof.* The idea is that the order of two records, seen from the outside, depends only on the requests that concern them. Fix $t\ge1$ and two records $i\ne j$. A request for a record $k\notin\{i,j\}$ moves $k$ to the front and leaves the relative order of $i$ and $j$ as it was. A request for $i$ puts $i$ in front of $j$, and a request for $j$ puts $j$ in front of $i$. So after $t$ requests, if at least one of them was for $i$ or $j$, then $j$ is in front of $i$ if and only if the last such request was for $j$. A request is for $i$ or $j$ with probability $p_i+p_j$, and given that, for $j$ with probability $p_j/(p_i+p_j)$. The probability of no request for $i$ or $j$ in $t$ steps is $(1-p_i-p_j)^t=:\varepsilon_t$, and
$$\Pr[j\text{ in front of }i]=(1-\varepsilon_t)\frac{p_j}{p_i+p_j}+\varepsilon_t\,\delta_{ij},$$
where $\delta_{ij}\in\{0,1\}$ says whether $j$ is in front of $i$ in the first list. Since $0\le1-p_i-p_j<1$, $\varepsilon_t\to0$, so the probability tends to $p_j/(p_i+p_j)$ whatever the first list was. The position of $i$ is $1+\sum_{j\ne i}[j\text{ in front of }i]$, so its mean tends to $1+\sum_{j\ne i}\frac{p_j}{p_i+p_j}$. The request at time $t+1$ is independent of the list and is for $i$ with probability $p_i$, so the mean cost of the request is $\sum_ip_i\bigl(1+\sum_{j\ne i}\Pr[j\text{ in front of }i]\bigr)$, which tends to $1+\sum_{i\ne j}\frac{p_ip_j}{p_i+p_j}$. Each unordered pair appears twice with the same term, which gives the second form.

For the bounds, let $p_1\ge\cdots\ge p_N$. For $i<j$ the bound $\frac{p_ip_j}{p_i+p_j}\le p_j$ holds, because $p_i\le p_i+p_j$. So $\bar C_N\le1+2\sum_{j=1}^N(j-1)p_j=1+2(C_N-1)=2C_N-1$. The lower bound holds because each list has a cost at least $C_N$ by the theorem of the best order, so the mean of the costs is at least $C_N$. $\blacksquare$

How much is lost to ignorance of the probabilities in a realistic case? Zipf's law gives a closed form.

**Theorem C6.6.1.20 (move to front under Zipf's law).** For $p_k=c/k$ with $c=1/H_N$,
$$\bar C_N=\tfrac12+c\Bigl((2N+1)H_{2N}-2(N+1)H_N\Bigr)=\frac{N\ln4-\ln N+O(1)}{H_N}+\frac12,$$
$$\bar C_N=\frac{2N}{\lg N}\bigl(1+O(1/\ln N)\bigr),\qquad\frac{\bar C_N}{C_N}\to\ln4=1.3863\quad(N\to\infty).$$

Node: 6.1-(18) · Lean: not yet stated

Under Zipf's law the best mean is $N/H_N$, about $N/\ln N$, and the rule without counts costs a factor $\ln4$ more in the limit, an increase of about $39$ percent. That is a modest price for needing no statistics. The convergence is slow, because the next term has relative size $1/\ln N$, as the table below shows. For $N=2$ one has $H_2=\frac32$, $H_4=\frac{25}{12}$ and $c=\frac23$, and the formula gives $\frac12+\frac23\bigl(5\cdot\frac{25}{12}-6\cdot\frac32\bigr)=\frac12+\frac23\cdot\frac{125-108}{12}=\frac12+\frac{17}{18}=\frac{13}9$. Directly, $p=(\frac23,\frac13)$ and the pair term is $\frac{(2/3)(1/3)}{1}=\frac29$, so $\bar C_2=1+2\cdot\frac29=\frac{13}9$, which agrees.

*Proof.* The first form of the previous theorem is a sum over ordered pairs $i\ne j$, and the diagonal terms of the full double sum are easy, so complete the sum: $\bar C_N=1+\sum_{i\ne j}\frac{p_ip_j}{p_i+p_j}=1+\sum_{i,j}\frac{p_ip_j}{p_i+p_j}-\sum_i\frac{p_i}2=\frac12+\sum_{i,j}\frac{p_ip_j}{p_i+p_j}$, since the diagonal term is $p_i/2$ and $\sum p_i=1$. With $p_i=c/i$ the pair term simplifies to $\frac{p_ip_j}{p_i+p_j}=\frac{c^2/(ij)}{c(i+j)/(ij)}=\frac c{i+j}$, so $\bar C_N=\frac12+c\sum_{i,j=1}^N\frac1{i+j}$. Next $\sum_{j=1}^N\frac1{i+j}=H_{N+i}-H_i$, and $\sum_{m=1}^nH_m=(n+1)H_n-n$, because $\sum_{m=1}^n\sum_{k\le m}\frac1k=\sum_{k=1}^n\frac{n+1-k}k$. So $\sum_{i=1}^N(H_{N+i}-H_i)=\bigl[(2N+1)H_{2N}-2N\bigr]-2\bigl[(N+1)H_N-N\bigr]=(2N+1)H_{2N}-2(N+1)H_N$.

For the asymptotic form put $H_{2N}=\ln N+\ln2+\gamma+O(1/N)$ and $H_N=\ln N+\gamma+O(1/N)$. Then $(2N+1)H_{2N}-2(N+1)H_N=(2N+1)(\ln N+\ln 2+\gamma)-(2N+2)(\ln N+\gamma)+O(1)=(2N+1)\ln2-\ln N-\gamma+O(1)=N\ln4-\ln N+O(1)$. Dividing by $H_N=\ln N+O(1)$ and noting $\ln4=2\ln2$ gives $N\ln4/\ln N=2N/\lg N$. $\blacksquare$

| $N$ | $C_N=N/H_N$ | $\bar C_N$ | $\bar C_N/C_N$ | $2N/\lg N$ |
|---|---|---|---|---|
| 100 | 19.278 | 26.261 | 1.362 | 30.103 |
| 1000 | 133.592 | 184.724 | 1.383 | 200.687 |
| 10000 | 1021.700 | 1415.897 | 1.386 | 1505.150 |

The three ratios lie below $\ln4=1.3863$ and rise towards it. The last column shows that $2N/\lg N$ is a main term with a large relative error for these $N$, so it is the ratio, not the value, that should be quoted.

### Algorithms and programs

The rule is simple to carry out on a linked list.

**Algorithm C6.6.1.21 (search with move to front).** Input: a list $L$ of $N$ records and the argument $K$. Output: the record, or "absent", and the list in the new order. The list is a linked list.

Node: 6.1-alg-mtf · Lean: not yet stated

Search from the front, remembering the predecessor; after a success, unlink the found record and put it first.

```text
function find_and_move(K):
    prev <- nil
    p <- first
    while p != nil and key(p) != K:
        prev <- p
        p <- next(p)
    if p = nil: return absent
    if prev != nil:
        next(prev) <- next(p)
        next(p) <- first
        first <- p
    return p
```

Let the list be $(d,a,e,b,c)$ and the requests $e,c,e,a$. Request $e$ is found at position $3$ and the list becomes $(e,d,a,b,c)$. Request $c$ is at position $5$ and gives $(c,e,d,a,b)$. Request $e$ is at position $2$ and gives $(e,c,d,a,b)$, and request $a$ is at position $4$ and gives $(a,e,c,d,b)$. The positions $3,5,2,4$ cost $14$ comparisons in all, and the example shows the rule at work: the repeated request for $e$ was cheaper the second time.

The invariant in the loop is that $\mathit{prev}$ is the record just before $p$, or nil when $p$ is the first record, and that no record ahead of $p$ has the key $K$. It holds at the start, when nothing is ahead of $p$, and a pass keeps it, because the loop advances only past a record whose key differs from $K$. So when the loop stops with $p\ne\mathrm{nil}$, $p$ is the first record with the key $K$, and when it stops with $p=\mathrm{nil}$ the key is absent. The three assignments remove $p$ from its place, since the record before it now points to the one after it, and put it first, and no other record changes its order. The loop stops because $p$ moves down a finite list.

A success at position $i$ costs $i$ comparisons and a constant number of pointer changes. In an array the move would cost $i-1$ shifts of records, which is why the rule suits linked lists.

An exact check of Theorem C6.6.1.19 for $N=3$ and $p=(\frac12,\frac13,\frac16)$ is possible by hand. The chain of lists has $6$ states, with stationary probabilities $\frac13,\frac16,\frac14,\frac1{12},\frac1{10},\frac1{15}$ for the orders $123,132,213,231,312,321$. In these states the mean cost of a request is $\frac53,\frac{11}6,\frac{11}6,\frac{13}6,\frac{13}6,\frac73$. The weighted sum is $\frac{337}{180}$, the value of the theorem, and the agreement is no accident: the stationary probability of an order is the probability that the records last appeared in that order.

### The exercises

Exercise 6.1-11 derives the limit from the stationary distribution of the lists, which is another route to Theorem C6.6.1.19 and a good test of the proof above. Exercises 6.1-12 and 6.1-13 evaluate it for the geometric and the wedge distribution of the previous file.

| Exercise | Rating | Markers | Solution |
|---|---|---|---|
| 6.1-11 | 30 | M | X3, Exercise 6.1-11 |
| 6.1-12 | 23 | M | X3, Exercise 6.1-12 |
| 6.1-13 | 27 | M | X3, Exercise 6.1-13 |

### Lean

The Lean file for Section 6.1 covers the plain sequential search and the best fixed order, but not the move-to-front rule. None of the statements of this file, including the limiting mean, is stated in Lean, so Theorems C6.6.1.19 and C6.6.1.20 rest on the proofs above and on the exact check for $N=3$.

### Notes and history

The rule is old, and its origin is unknown. It was first analysed by J. McCabe (1965), who proved the limit formula. McCabe also proposed the rule that exchanges a found record with its predecessor. R. L. Rivest proved in 1976 that this rule has a smaller long-run mean than move to front, except when $N\le2$ or when all the positive probabilities are equal. J. R. Bitner (1979) showed that the exchange rule converges more slowly, so move to front is better for runs that are not long. J. L. Bentley, C. C. McGeoch, D. D. Sleator and R. E. Tarjan (1985) proved that move to front makes at most four times the memory accesses of any algorithm on a linear list, for every sequence of requests, and that the rules with counts and with exchanges do not have this property. F. R. K. Chung, D. J. Hajela and P. D. Seymour (1988) showed that $\bar C_N$ is less than $\pi/2$ times $C_N$, a bound that cannot be improved, since the ratio is approached for $p_j$ proportional to $1/j^2$. The proofs are in those papers.
