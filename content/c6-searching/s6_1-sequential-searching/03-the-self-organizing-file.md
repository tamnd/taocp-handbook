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

The best order of a table needs the probabilities of the records, and a program often does not know them. The section describes a rule that needs no counts: after a successful search, move the record to the front of the table. The text gives the limit of the mean number of comparisons of this rule for independent requests, evaluates it for Zipf's law, and quotes results of other authors on related rules. This part proves the limit formula by a short argument on pairs of records, adds the bound by twice the best mean, and proves the closed form for Zipf's law with a table of exact values. It uses the distributions of the previous part.

### The ideas

**The front remembers the recent.** After a request for a record it sits at the front. Over a long run, a record that is requested often is usually near the front, because it was moved there recently.

**Look at pairs.** The position of a record is $1$ plus the number of records in front of it. For two records $i$ and $j$, the other records do not change their relative order. Only a request for $i$ or for $j$ does. So $j$ is in front of $i$ if and only if the last request among the two was for $j$. This one fact gives the mean position of every record.

**The long-run mean.** The probability that the last request among $i$ and $j$ was for $j$ tends to $p_j/(p_i+p_j)$, as the number of requests grows. So the mean position of $i$ tends to $1+\sum_{j\ne i}p_j/(p_i+p_j)$, and the mean cost is the average of these over $i$ with weights $p_i$.

**Compared with the best order.** The long-run mean is above the best mean, because the best order is the least of all orders. It is below twice the best mean minus one, because each pair term is at most the smaller of the two probabilities. For Zipf's law the factor is about $\ln4=1.386$ for large $N$.

**The rule needs no memory of counts.** One pointer move per search is the whole cost of keeping the order. In a linked list the move takes constant time after the search.

### Definitions, results and proofs

**Definition C6.6.1.18 (the move-to-front rule and its limiting mean).** A table of $N$ records is searched by independent requests. The request at each time is for record $i$ with probability $p_i>0$, and $p_1+\cdots+p_N=1$. After a request the requested record is moved to the front and the other records keep their order. Let $\bar C_N$ be the limit, as the time $t$ tends to infinity, of the mean number of comparisons of the request at time $t$, where the list at time $0$ has any fixed order.

Node: 6.1-def-mtf · Lean: not yet stated

*Explanation.* The list at time $t$ is a random permutation that depends on the requests. The mean cost of the next request is the mean position of the requested record. The limit does not depend on the first order, as the proof shows. The condition $p_i>0$ keeps the proof short: a record that is never requested only drifts to the back.

*Example.* If $p_i=1/N$ for all $i$, the limit is $(N+1)/2$, the mean of a table in random order. If $N=2$ and $p=(0.9,0.1)$ and the list is $(2,1)$, a request for record $1$ (probability $0.9$) costs $2$ comparisons and gives the list $(1,2)$. A second request for record $1$ then costs $1$.

**Theorem C6.6.1.19 (the limit of the move-to-front rule).** For $p_i>0$ for all $i$,
$$\bar C_N=1+\sum_{i\ne j}\frac{p_ip_j}{p_i+p_j}=1+2\sum_{1\le i<j\le N}\frac{p_ip_j}{p_i+p_j}.$$
$$C_N\le\bar C_N\le2C_N-1\quad\text{if }p_1\ge p_2\ge\cdots\ge p_N\text{, with }C_N\text{ the best mean of the previous part.}$$

Node: 6.1-(17) · Lean: not yet stated

*Explanation.* The first formula is the mean of the position of the requested record. The second is the same sum with the pairs ordered. The bound by $2C_N-1$ shows that the rule is never worse than twice the best order. For the uniform distribution all three numbers are $(N+1)/2$, $(N+1)/2$ and $N$.

*Example.* Take $N=3$ and $p=(\frac12,\frac13,\frac16)$. The three pair terms are $\frac{(1/2)(1/3)}{5/6}=\frac15$, $\frac{(1/2)(1/6)}{2/3}=\frac18$ and $\frac{(1/3)(1/6)}{1/2}=\frac19$. The sum is $\frac{72+45+40}{360}=\frac{157}{360}$, so $\bar C_3=1+\frac{157}{180}=\frac{337}{180}=1.872$ (to three decimals). The best mean is $C_3=\frac12+\frac23+\frac12=\frac53=1.667$ and $2C_3-1=\frac73=2.333$. For the uniform case with $N=4$: each term is $\frac{(1/4)^2}{1/2}=\frac18$, there are $6$ pairs, so $\bar C_4=1+2\cdot\frac68=\frac52$.

*Proof.* Fix $t\ge1$. Take two records $i\ne j$. A request for a record $k\notin\{i,j\}$ moves $k$ to the front and leaves the relative order of $i$ and $j$ as it was. A request for $i$ puts $i$ in front of $j$, and a request for $j$ puts $j$ in front of $i$. So, after $t$ requests, if at least one of the requests was for $i$ or $j$, then $j$ is in front of $i$ if and only if the last such request was for $j$. The request at a time is for $i$ or $j$ with probability $p_i+p_j$, and given that, for $j$ with probability $p_j/(p_i+p_j)$. So the probability of "no request for $i$ or $j$ in $t$ steps" is $(1-p_i-p_j)^t=:\varepsilon_t$, and
$$\Pr[j\text{ in front of }i]=(1-\varepsilon_t)\frac{p_j}{p_i+p_j}+\varepsilon_t\,\delta_{ij},$$
where $\delta_{ij}\in\{0,1\}$ says whether $j$ is in front of $i$ in the first list. Since $0\le1-p_i-p_j<1$, $\varepsilon_t\to0$. So the probability tends to $p_j/(p_i+p_j)$. The position of $i$ is $1+\sum_{j\ne i}[j\text{ in front of }i]$, so its mean tends to $1+\sum_{j\ne i}\frac{p_j}{p_i+p_j}$. The request at time $t+1$ is independent of the list, and it is for $i$ with probability $p_i$. So the mean cost of the request is $\sum_ip_i\bigl(1+\sum_{j\ne i}\Pr[j\text{ in front of }i]\bigr)$, which tends to $1+\sum_{i\ne j}\frac{p_ip_j}{p_i+p_j}$. Each unordered pair appears twice with the same term, which gives the second form.

For the bounds, let $p_1\ge\cdots\ge p_N$. For $i<j$ the bound $\frac{p_ip_j}{p_i+p_j}\le p_j$ holds, because $p_i\le p_i+p_j$. So $\bar C_N\le1+2\sum_{j=1}^N(j-1)p_j=1+2(C_N-1)=2C_N-1$. The lower bound holds because each list has a cost at least $C_N$ by the theorem of the best order, so the mean of the costs is at least $C_N$. $\blacksquare$

**Theorem C6.6.1.20 (move to front under Zipf's law).** For $p_k=c/k$ with $c=1/H_N$,
$$\bar C_N=\tfrac12+c\Bigl((2N+1)H_{2N}-2(N+1)H_N\Bigr)=\frac{N\ln4-\ln N+O(1)}{H_N}+\frac12,$$
$$\bar C_N=\frac{2N}{\lg N}\bigl(1+O(1/\ln N)\bigr),\qquad\frac{\bar C_N}{C_N}\to\ln4=1.3863\quad(N\to\infty).$$

Node: 6.1-(18) · Lean: not yet stated

*Explanation.* Under Zipf's law the best mean is $N/H_N$, about $N/\ln N$. The rule without counts costs a factor $\ln4$ more in the limit, an increase of about $39$ percent. The convergence is slow, because the next term is of relative size $1/\ln N$, as the table shows.

*Example.* For $N=2$: $H_2=\frac32$, $H_4=\frac{25}{12}$, $c=\frac23$, and the formula gives $\frac12+\frac23\bigl(5\cdot\frac{25}{12}-6\cdot\frac32\bigr)=\frac12+\frac23\cdot\frac{125-108}{12}=\frac12+\frac{17}{18}=\frac{26}{18}=\frac{13}9$. Directly: $p=(\frac23,\frac13)$, the pair term is $\frac{(2/3)(1/3)}{1}=\frac29$, and $\bar C_2=1+2\cdot\frac29=\frac{13}9$, which agrees.

*Proof.* Use the first form of the theorem: $\bar C_N=1+\sum_{i\ne j}\frac{p_ip_j}{p_i+p_j}=1+\sum_{i,j}\frac{p_ip_j}{p_i+p_j}-\sum_i\frac{p_i}2=\frac12+\sum_{i,j}\frac{p_ip_j}{p_i+p_j}$, since the diagonal term is $p_i/2$ and $\sum p_i=1$. With $p_i=c/i$: $\frac{p_ip_j}{p_i+p_j}=\frac{c^2/(ij)}{c(i+j)/(ij)}=\frac c{i+j}$. So $\bar C_N=\frac12+c\sum_{i,j=1}^N\frac1{i+j}$. Next $\sum_{j=1}^N\frac1{i+j}=H_{N+i}-H_i$, and $\sum_{m=1}^nH_m=(n+1)H_n-n$ (this is $\sum_{m=1}^n\sum_{k\le m}\frac1k=\sum_{k=1}^n\frac{n+1-k}k$). So $\sum_{i=1}^N(H_{N+i}-H_i)=\bigl[(2N+1)H_{2N}-2N\bigr]-2\bigl[(N+1)H_N-N\bigr]=(2N+1)H_{2N}-2(N+1)H_N$.

For the asymptotic form put $H_{2N}=\ln N+\ln2+\gamma+O(1/N)$ and $H_N=\ln N+\gamma+O(1/N)$. Then $(2N+1)H_{2N}-2(N+1)H_N=(2N+1)(\ln N+\ln 2+\gamma)-(2N+2)(\ln N+\gamma)+O(1)=(2N+1)\ln2-\ln N-\gamma+O(1)=N\ln4-\ln N+O(1)$. Divide by $H_N=\ln N+O(1)$ and note $\ln4=2\ln2$, so $N\ln4/\ln N=2N/\lg N$. $\blacksquare$

| $N$ | $C_N=N/H_N$ | $\bar C_N$ | $\bar C_N/C_N$ | $2N/\lg N$ |
|---|---|---|---|---|
| 100 | 19.278 | 26.261 | 1.362 | 30.103 |
| 1000 | 133.592 | 184.724 | 1.383 | 200.687 |
| 10000 | 1021.700 | 1415.897 | 1.386 | 1505.150 |

The three ratios lie below $\ln4=1.3863$ and rise towards it. The last column shows that $2N/\lg N$ is a main term with a large relative error for these $N$.

### Algorithms and programs

**Algorithm C6.6.1.21 (search with move to front).** Input: a list $L$ of $N$ records and the argument $K$. Output: the record, or "absent", and the list in the new order. The list is a linked list.

Node: 6.1-alg-mtf · Lean: not yet stated

*The idea.* Search from the front. After a success, unlink the found record and put it first.

*The steps.*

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

*A worked run.* The list is $(d,a,e,b,c)$ and the requests are $e,c,e,a$. Request $e$: found at position $3$, new list $(e,d,a,b,c)$. Request $c$: position $5$, new list $(c,e,d,a,b)$. Request $e$: position $2$, new list $(e,c,d,a,b)$. Request $a$: position $4$, new list $(a,e,c,d,b)$. The positions $3,5,2,4$ cost $14$ comparisons in all.

*Correctness.* Invariant at the loop: the records before $p$ are the records of the list before the position of $p$, in their order, and $\mathit{prev}$ is the record just before $p$. When the loop stops with $p\ne\mathrm{nil}$, $p$ is the first record with the key $K$. The three assignments remove $p$ from its place (the record before it now points to the one after it) and put it first, and no other record changes its order. The loop stops, because $p$ moves down a finite list.

*Cost.* A success at position $i$ costs $i$ comparisons and a constant number of pointer changes. In an array the move would cost $i-1$ shifts of records.

For the exact check, take $N=3$ and $p=(\frac12,\frac13,\frac16)$. The chain of lists has $6$ states. Its stationary probabilities are $\frac13,\frac16,\frac14,\frac1{12},\frac1{10},\frac1{15}$ for the orders $123,132,213,231,312,321$. In these states the mean cost of a request is $\frac53,\frac{11}6,\frac{11}6,\frac{13}6,\frac{13}6,\frac73$. The weighted sum is $\frac{337}{180}$, the value of the theorem.

### The exercises

The table lists the exercises of Section 6.1 that this part uses. The ratings come from the map.

| Exercise | Rating | Markers | Solution |
|---|---|---|---|
| 6.1-11 | 30 | M | X3, Exercise 6.1-11 |
| 6.1-12 | 23 | M | X3, Exercise 6.1-12 |
| 6.1-13 | 27 | M | X3, Exercise 6.1-13 |

Exercise 6.1-11 derives the limit by the stationary distribution of the lists, which is another route to the theorem above. Exercises 6.1-12 and 6.1-13 evaluate it for the geometric and the wedge distribution of the previous part.

### Lean

The file `TAOCP/V3/S6_1.lean` of tamnd/taocp-lean at main (commit 978c0ec) covers the plain sequential search and the best fixed order (see Parts 1 and 2), but not the move-to-front rule. The statements of this part, including its limiting mean, are not stated in Lean yet.

### Notes and history

The rule is old, and its origin is unknown. It was first analysed by J. McCabe (1965), who proved the limit formula. McCabe also proposed the rule that exchanges a found record with its predecessor. R. L. Rivest proved in 1976 that this rule has a smaller long-run mean than move to front, except when $N\le2$ or when all the positive probabilities are equal. J. R. Bitner (1979) showed that the exchange rule converges more slowly, so move to front is better for runs that are not long. J. L. Bentley, C. C. McGeoch, D. D. Sleator and R. E. Tarjan (1985) proved that move to front makes at most four times the memory accesses of any algorithm on a linear list, for every sequence of requests, and that the rules with counts and with exchanges do not have this property. F. R. K. Chung, D. J. Hajela and P. D. Seymour (1988) showed that $\bar C_N$ is less than $\pi/2$ times $C_N$, a bound that cannot be improved, since the ratio is approached for $p_j$ proportional to $1/j^2$. The proofs are in those papers and C6 does not repeat them.
