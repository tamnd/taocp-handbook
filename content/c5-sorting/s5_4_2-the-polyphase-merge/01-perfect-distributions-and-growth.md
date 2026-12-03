---
title: Perfect distributions and the cost of polyphase merging
follows: "5.4.2"
nodes: [5.4.2-def-perfect, 5.4.2-thm-perfect, 5.4.2-lem-root, 5.4.2-thm-merge-numbers, 5.4.2-thm-passes, 5.4.2-alg-levels]
sources: [Knu98]
reads_with: []
requires: [P3, P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Perfect distributions and the cost of polyphase merging

### Overview

Suppose a sort has $T$ tapes, and write $p=T-1$ for the number of input tapes in a phase. A polyphase phase takes the first run of each of the $p$ non-empty tapes, merges them into one run on the empty tape, and does this again and again until some input tape is empty; the emptied tape is the output tape of the next phase. The trouble is that the phase may end with two tapes empty at once, and then the next phase can merge only $p-1$ runs at a time. To avoid this the numbers of runs on the tapes must have a particular form at the start of every phase. The form is called a perfect distribution, and finding it is the first task of this part.

The second task is to say how fast the work grows. The perfect counts turn out to be sums of generalized Fibonacci numbers of order $p$, and these grow like $\varphi^n$ for one real number $\varphi$ between 1 and 2. Following each run through the phases gives the number of times it is read as a generating function, and from that comes the number of passes over the data, which grows like a constant times $\ln S$ for $S$ initial runs. Exact tables for $T=3,4,5$ stand beside the asymptotic formula, and a table of the constants for $T=3$ to $10$ closes the part.

### The ideas

A phase must end with exactly one empty tape, and this is the whole requirement. If two tapes emptied at once, the next phase would have $p-1$ input tapes and the method would lose one way of merging. So the counts must be such that the least count on the input tapes is strictly smaller than all the others, in every phase except the last, which merges one run from each tape into the final run.

The easiest way to find such counts is to run the method backwards. Start from the end, one run on one tape, and undo one phase at a time; each undo step is forced, and it produces the counts of the level before. The counts of level $n$ are the perfect distribution from which exactly $n$ phases remain.

The work of the whole merge is a matter of counting reads. Every phase reads every run on the input tapes once, so the total work is the sum, over the initial runs, of the number of phases that read the run or a run made from it. Call this the merge number of the run. The merge numbers of one level are built from those of the level before by a shift and a join, so they obey the same kind of recurrence as the counts.

Two generating functions then do the rest. The largest counts have the generating function $1/(1-g(z))$, and the total work has the generating function $h(z)/(1-g(z))^2$, where $g$ and $h$ are small polynomials. The denominator vanishes to second order at the smallest root of $1-g$, so the work carries a factor $n$ that the number of runs does not, and the quotient of the two grows linearly in $n$.

### Definitions, results and proofs

The method needs a precise notion of the state it keeps and of the counts that make it run without waste, so the definition comes first.

**Definition C5.5.4.2.1 (polyphase merge and perfect distribution, TAOCP Section 5.4.2).** Let $T\ge3$ and $p=T-1$. A polyphase state is a list of run counts $(c_1,\ldots,c_T)$ on $T$ tapes in which exactly one count is zero. A merge phase of a state takes the first run of each of the $p$ non-empty tapes, merges these $p$ runs into one run, and appends it to the empty tape. It repeats this while all $p$ input tapes are non-empty. The polyphase merge repeats phases until one run is left. The perfect distribution of level $n$ is a list $c^{(n)}=(c^{(n)}_1,\ldots,c^{(n)}_p)$ of counts on $p$ tapes, with the $T$-th tape empty, defined by $c^{(0)}=(1,0,\ldots,0)$ and
$$c^{(n+1)}_k=c^{(n)}_1+c^{(n)}_{k+1}\qquad(1\le k\le p),\quad c^{(n)}_{p+1}=0.$$

Node: 5.4.2-def-perfect · Lean: not yet stated

The rule is the undo step of one phase. After a phase from level $n+1$, the tape that the phase wrote is the first tape of level $n$ and holds $c^{(n)}_1$ runs; undoing the phase splits each of these runs into its $p$ parts, one in front of each input tape, and the input tapes move up one place, so tape $k$ of level $n+1$ gets $c^{(n)}_1$ runs in front of the $c^{(n)}_{k+1}$ that remained. Theorem C5.5.4.2.2 proves that a phase takes level $n+1$ to level $n$, so the level is also the number of phases left. The sum $t_n=c^{(n)}_1+\cdots+c^{(n)}_p$ is the number of initial runs of a perfect distribution of level $n$.

For $T=3$, so $p=2$, the levels are $(1,0)$, $(1,1)$, $(2,1)$, $(3,2)$, $(5,3)$. The step from $(3,2)$ to $(5,3)$ is $c_1=3+2=5$ and $c_2=3+0=3$. Now run level 4 forward, with the tapes holding $(5,3,0)$. A phase merges 3 pairs and leaves $(2,0,3)$; the next merges 2 pairs and leaves $(0,2,1)$, the next 1 pair and leaves $(1,1,0)$, and the last gives $(0,0,1)$. Each phase empties exactly one tape, and four phases bring five and three runs down to one.

With $T=4$, so $p=3$, the levels are $(1,0,0)$, $(1,1,1)$, $(2,2,1)$, $(4,3,2)$, $(7,6,4)$, and the step from $(2,2,1)$ to $(4,3,2)$ is $2+2$, $2+1$, $2+0$. Let the tapes of level 3 hold $(4,3,2,0)$. A phase merges 2 groups of three runs and leaves $(2,1,0,2)$, which is the list $(2,2,1)$ of level 2 with the tapes in another order. This is the point of the theorem below: after a phase the counts are again perfect, only the names of the tapes have moved.

**Theorem C5.5.4.2.2 (the perfect distributions, TAOCP Section 5.4.2).** Let $p\ge2$. Define $a_n$ by $a_0=1$, $a_m=0$ for $m<0$, and $a_n=a_{n-1}+a_{n-2}+\cdots+a_{n-p}$ for $n\ge1$. Then the following three facts hold. (a) One merge phase takes the perfect distribution of level $n\ge1$ to the perfect distribution of level $n-1$, with the tapes renamed, and it empties exactly one tape. So the polyphase merge from level $n$ ends after $n$ phases with one run. (b) For $n\ge1$ the count on tape $k$ is $c^{(n)}_k=a_{n-1}+a_{n-2}+\cdots+a_{n-p+k-1}$, a sum of $p-k+1$ terms. (c) The total is $t_n=\sum_{j=1}^{p}(p+1-j)\,a_{n-j}$, and $a_n=F^{(p)}_{n+p-1}$, where $F^{(p)}$ is the sequence with $F^{(p)}_m=0$ for $m\le p-2$, $F^{(p)}_{p-1}=1$ and $F^{(p)}_m=F^{(p)}_{m-1}+\cdots+F^{(p)}_{m-p}$ for $m\ge p$.

Node: 5.4.2-thm-perfect · Lean: not yet stated

Part (a) says that the perfect distributions are exactly the states that keep the polyphase merge doing $p$-way merges up to the last phase. Part (b) writes each tape as a sum of consecutive values of one sequence, and part (c) names that sequence: for $p=2$ it is the Fibonacci sequence, and for larger $p$ it is the Fibonacci sequence of order $p$.

For $p=3$ the sequence is $a_0,a_1,\ldots=1,1,2,4,7,13,24,44$. With $n=5$, part (b) gives $c_1=a_4+a_3+a_2=7+4+2=13$, $c_2=a_4+a_3=11$ and $c_3=a_4=7$. This is the level 5 list $(13,11,7)$ of Table 1, and $t_5=31=13+11+7$. For $p=4$ the sequence is $1,1,2,4,8,15,29,56$, and with $n=4$ part (b) gives $c_1=a_3+a_2+a_1+a_0=4+2+1+1=8$, $c_2=a_3+a_2+a_1=7$, $c_3=a_3+a_2=6$ and $c_4=a_3=4$, so the level 4 list is $(8,7,6,4)$ and $t_4=25$.

The proof of (a) is an induction on the level, and it rests on one observation: the counts never increase from tape to tape, so the last input tape is the first to empty, and it empties exactly when the smallest count $d_1$ of the level before has been used up. Part (b) unrolls the recurrence for the counts, and (c) adds up the result.

*Proof.* (a) Let $d=c^{(n-1)}$ and $c=c^{(n)}$, so that $c_k=d_1+d_{k+1}$ with $d_{p+1}=0$. First, the counts of every level do not increase with $k$. This is true at level 0. If $d_1\ge\cdots\ge d_p\ge d_{p+1}=0$, then $c_k-c_{k+1}=d_{k+1}-d_{k+2}\ge0$. Also $c^{(n)}_1\ge c^{(n-1)}_1$, so $c^{(n)}_1\ge1$ for all $n$, and every count of a level $n\ge1$ is at least $c_k\ge d_1\ge1$. So at level $n\ge1$ all $p$ input tapes hold runs, and $c_p=d_1$ is the least count. A phase merges groups until some input tape is empty. This happens after exactly $d_1$ groups, and then tape $p$ is empty. Tape $k<p$ keeps $c_k-c_p=d_{k+1}$ runs, and tape $T$ holds $d_1$ runs. If $n\ge2$ then $d_{k+1}\ge1$ for all $k<p$, so tape $p$ is the only empty tape. The non-empty tapes hold $d_1\ge d_2\ge\cdots\ge d_p$ runs, which is $c^{(n-1)}$ on the tapes $T,1,\ldots,p-1$. If $n=1$ then $d=(1,0,\ldots,0)$ and $c=(1,\ldots,1)$. The phase makes one group, all $p$ tapes become empty, and one run is on tape $T$. This is level 0. By induction on $n$, the merge from level $n$ takes $n$ phases and ends with one run.

(b) Induct on $n$ with the claim that $c^{(n)}_1=a_n$ for all $n$ and that the formula of (b) holds for all $k$. At $n=0$ the claim is $c^{(0)}_1=1=a_0$. Let $n\ge1$ and let the claim hold below $n$. The rule for the counts gives $c^{(n)}_k=c^{(n-1)}_1+c^{(n-1)}_{k+1}=a_{n-1}+c^{(n-1)}_{k+1}$ for $k<p$, and $c^{(n)}_p=a_{n-1}$. Apply the rule again to $c^{(n-1)}_{k+1}$, and so on. After $p-k$ steps the index has grown to $p$, and the result is $c^{(n)}_k=a_{n-1}+a_{n-2}+\cdots+a_{n-p+k-1}$, with $p-k+1$ terms. If the level falls to 0 on the way, then the count there is $c^{(0)}_m=0$ for $m\ge2$, which agrees with $a_m=0$ for $m<0$. For $k=1$ the formula says $c^{(n)}_1=a_{n-1}+\cdots+a_{n-p}$, which is $a_n$ by its definition. So the claim holds at $n$.

(c) Sum (b) over $k$. The term $a_{n-j}$ appears in $c^{(n)}_k$ exactly when $j\le p-k+1$, that is for $k\le p+1-j$, which are $p+1-j$ values of $k$. So $t_n=\sum_{j=1}^p(p+1-j)a_{n-j}$. For the index shift define $a'_n=F^{(p)}_{n+p-1}$. Then $a'_0=F^{(p)}_{p-1}=1$, $a'_{-j}=F^{(p)}_{p-1-j}=0$ for $1\le j\le p-1$, and for $n\ge1$ the recurrence of $F^{(p)}$ gives $a'_n=a'_{n-1}+\cdots+a'_{n-p}$. The sequences $a$ and $a'$ agree on the $p$ values $a_{-p+1},\ldots,a_0$, where the first is 0 by definition and the second is 0 by the choice of $F^{(p)}$, and satisfy the same recurrence. So $a_n=a'_n$ for all $n\ge0$. $\square$

For $p=2$ part (c) reads $a_n=F^{(2)}_{n+1}$, with $F^{(2)}=0,1,1,2,3,5,\ldots$, so $a_4=F^{(2)}_5=5$. Level 4 is then $(a_3+a_2,\;a_3)=(3+2,3)=(5,3)$, as in the first example above, and $t_4=2a_3+a_2=6+2=8=5+3$.

Table 1 lists the perfect distributions for three, four and five tapes, produced by the recurrence of Definition C5.5.4.2.1 (Algorithm C5.5.4.2.6 below reproduces it). Read along a row to see how the counts keep their order, and down a column to see the growth that Lemma C5.5.4.2.3 will explain.

**Table 1.** Perfect distributions of level $n$ for $T=3,4,5$.

| $n$ | $T=3$: counts, $t_n$ | $T=4$: counts, $t_n$ | $T=5$: counts, $t_n$ |
|---|---|---|---|
| 1 | (1,1), 2 | (1,1,1), 3 | (1,1,1,1), 4 |
| 2 | (2,1), 3 | (2,2,1), 5 | (2,2,2,1), 7 |
| 3 | (3,2), 5 | (4,3,2), 9 | (4,4,3,2), 13 |
| 4 | (5,3), 8 | (7,6,4), 17 | (8,7,6,4), 25 |
| 5 | (8,5), 13 | (13,11,7), 31 | (15,14,12,8), 49 |
| 6 | (13,8), 21 | (24,20,13), 57 | (29,27,23,15), 94 |
| 7 | (21,13), 34 | (44,37,24), 105 | (56,52,44,29), 181 |
| 8 | (34,21), 55 | (81,68,44), 193 | (108,100,85,56), 349 |
| 9 | (55,34), 89 | (149,125,81), 355 | (208,193,164,108), 673 |
| 10 | (89,55), 144 | (274,230,149), 653 | (401,372,316,208), 1297 |

The growth rate of the counts is governed by the characteristic polynomial of the recurrence, and the next lemma pins down its roots.

**Lemma C5.5.4.2.3 (the dominant root, TAOCP Section 5.4.2).** Let $p\ge2$ and $f_p(z)=z^p-z^{p-1}-\cdots-z-1$. Then $f_p$ has exactly one positive root $\varphi$. It is simple and lies in the open interval $(1,2)$. Every other complex root $z$ of $f_p$ has $|z|<\varphi$. The polynomial $1-g(z)$ with $g(z)=z+z^2+\cdots+z^p$ satisfies $1-g(z)=z^pf_p(1/z)$, so its roots are the reciprocals of the roots of $f_p$.

Node: 5.4.2-lem-root · Lean: not yet stated

One root dominates all the others, so the numbers $a_n$ grow like $\varphi^n$ with no competing term of the same size. For $p=2$ the root is the golden ratio, and for $p=3$ it is the tribonacci constant.

For $p=2$, $f_2(z)=z^2-z-1$ has the roots $\varphi=1.618034$ and $-0.618034$, and the second has modulus less than $\varphi$. For $p=3$, $f_3(z)=z^3-z^2-z-1$ has the real root $\varphi=1.839287$ and the complex pair $-0.419643\pm0.606291\,i$, whose modulus is $0.7374$. The product of the three roots is 1, and $1.839287\times0.7374^2=1.000$, which confirms the modulus of the pair.

The idea of the proof is to locate the positive root by the sign of $f_p$, and then to show by the triangle inequality that a root of the same modulus must be the positive root itself.

*Proof.* The coefficients of $f_p$ have one sign change, so by Descartes' rule of signs $f_p$ has exactly one positive root counted with multiplicity. Call it $\varphi$. It is simple. Since $f_p(1)=1-p<0$ and $f_p(2)=2^p-(2^p-1)=1>0$, the root satisfies $1<\varphi<2$. Also $f_p(x)<0$ for $0<x<\varphi$ and $f_p(x)>0$ for $x>\varphi$.

Let $z$ be a complex root. Then $z^p=z^{p-1}+\cdots+1$, so $|z|^p\le|z|^{p-1}+\cdots+1$, which says $f_p(|z|)\le0$. By the sign pattern, $|z|\le\varphi$. Suppose $|z|=\varphi$. Then the triangle inequality is an equality: $\varphi^p=|z^{p-1}+\cdots+1|\le\varphi^{p-1}+\cdots+1=\varphi^p$. Equality in the triangle inequality means that all the terms $z^{p-1},\ldots,z,1$ have the same argument. The term 1 has argument 0, and $p\ge2$ makes $z$ one of the terms. So $z$ is positive real, and then $z=\varphi$. So every root other than $\varphi$ has $|z|<\varphi$.

The last claim is the identity $z^pf_p(1/z)=1-z-z^2-\cdots-z^p$, which is the expansion of $z^p(z^{-p}-z^{-p+1}-\cdots-1)$. $\square$

For $p=3$ one can check the root directly: $f_3(1.839287)=6.2222-3.3830-1.8393-1=0.0000$ to four decimals, with $1.839287^3=6.2222$ and $1.839287^2=3.3830$.

The counts say how many runs there are, but the cost of the sort depends on how often each run is read. Tracking one run through the phases is the next step.

**Theorem C5.5.4.2.4 (merge numbers of the perfect distributions, TAOCP Section 5.4.2).** Start the polyphase merge from the perfect distribution of level $n\ge1$ with all $t_n$ initial runs of the same length. The merge number of an initial run is the number of phases that read it, or read a run made from it. Let $S^{(n)}_k$ be the list of the merge numbers of the runs on tape $k$, front run first. Put $S^{(0)}_1=(0)$ and $S^{(0)}_k=()$ for $k\ge2$. Then (a) $S^{(n)}_k=(S^{(n-1)}_1+1)\,S^{(n-1)}_{k+1}$ for $k<p$ and $S^{(n)}_p=S^{(n-1)}_1+1$, where $S+1$ adds 1 to every entry and juxtaposition joins lists. (b) Let $A_n(x)=\sum x^m$ over the entries $m$ of $S^{(n)}_1$, with $A_0=1$ and $A_m=0$ for $m<0$, and let $T_n(x)=\sum x^m$ over all entries of all $S^{(n)}_k$. Then $A_n=x(A_{n-1}+\cdots+A_{n-p})$ for $n\ge1$, and $T_n=x\sum_{j=1}^p(p+1-j)A_{n-j}$ for $n\ge1$. In generating functions, $\sum_{n\ge0}A_n(x)z^n=1/(1-xg(z))$ and $\sum_{n\ge1}T_n(x)z^n=x\,h(z)/(1-xg(z))$ with $g(z)=z+\cdots+z^p$ and $h(z)=\sum_{j=1}^p(p+1-j)z^j$. (c) The work $W_n=T_n'(1)$ is the total number of unit runs read in all $n$ phases, and $\sum_{n\ge1}W_nz^n=h(z)/(1-g(z))^2$. In coefficients, $W_n=\sum_{j=1}^na_{n-j}\,t_j$.

Node: 5.4.2-thm-merge-numbers · Lean: not yet stated

Part (a) says that the first $a_{n-1}$ runs of every tape are merged into the first tape of the level before, and that the runs left behind keep their lists; so the lists of level $n$ come from those of level $n-1$ by a shift and a join. Part (b) says that the merge numbers satisfy the recurrence of the counts, with a factor $x$ for the extra read. Part (c) says that the work is a convolution of the largest counts $a_n$ with the totals $t_j$.

For $p=2$, level 1 has $S_1=(1)$, $S_2=(1)$. Level 2 has $S_1=(2)(1)=(2,1)$ and $S_2=(2)$. Level 3 has $S_1=(3,2)(2)=(3,2,2)$ and $S_2=(3,2)$, and its work is $3+2+2+3+2=12$. Part (c) gives the same value, $W_3=a_2t_1+a_1t_2+a_0t_3=2\cdot2+1\cdot3+1\cdot5=12$.

For $p=3$, level 2 has $S=((2,1),(2,1),(2))$, and level 3 has $S_1=(3,2)(2,1)=(3,2,2,1)$, $S_2=(3,2)(2)=(3,2,2)$ and $S_3=(3,2)$. Level 4 has $S_1=(4,3,3,2)(3,2,2)$, $S_2=(4,3,3,2)(3,2)$ and $S_3=(4,3,3,2)$, so its work is $19+17+12=48$, and part (c) agrees: $W_4=a_3t_1+a_2t_2+a_1t_3+a_0t_4=4\cdot3+2\cdot5+1\cdot9+1\cdot17=48$.

The key to (a) is that a phase makes all its groups from front runs, and every group has exactly one run from each input tape; the output runs of the phase are the runs of the first tape one level down, and the runs that were not used stay where they are. Part (b) is then the generating-function form of the same recurrence, and (c) follows by differentiating at $x=1$.

*Proof.* (a) By the proof of Theorem C5.5.4.2.2, one phase from level $n$ makes $a_{n-1}$ groups. The output tape holds $a_{n-1}$ runs. It is tape 1 of the level $n-1$ state. The old tape $k<p$ holds $c^{(n-1)}_{k+1}$ runs and is tape $k+1$ of the state after the phase. The old tape $p$ is empty. Take the $j$-th run in front of each input tape. All $p$ of them are read in the same group, and they make the $j$-th run of the output tape. After the phase, the later phases read this output run exactly as many times as the list $S^{(n-1)}_1$ says, at position $j$. So each of the $p$ runs in front has the merge number $1+(S_1^{(n-1)})_j$. This holds for every front run of every tape that is part of a group, which means the first $a_{n-1}$ runs of tape $k$, for $k=1,\ldots,p$. The remaining runs of tape $k<p$ are the runs that stay, in the order they stay, and they form tape $k+1$ of level $n-1$. Their merge numbers are the entries of $S^{(n-1)}_{k+1}$. Tape $p$ has no runs left. This gives the lists of (a). The induction starts at level 0 with one run that is never read.

(b) Pass to the generating functions of the lists: $G^{(n)}_k(x)=\sum x^m$ over the entries of $S^{(n)}_k$. Part (a) says $G^{(n)}_k=xA_{n-1}+G^{(n-1)}_{k+1}$ for $k<p$ and $G^{(n)}_p=xA_{n-1}$, where $A_{n-1}=G^{(n-1)}_1$. Apply the first rule repeatedly. After $p-k$ steps the index reaches $p$, and $G^{(n)}_k=x(A_{n-1}+A_{n-2}+\cdots+A_{n-(p-k+1)})$, where the terms with a negative index are 0. At the step down to level 0, the lists $G^{(0)}_{k}$ for $k\ge2$ are 0, which agrees with $A_m=0$ for $m<0$. For $k=1$ this is $A_n=x(A_{n-1}+\cdots+A_{n-p})$. Summing over $k$, the term $A_{n-j}$ appears for $k\le p+1-j$, so $T_n=x\sum_j(p+1-j)A_{n-j}$. The recurrence for $A$ with $A_0=1$ gives $A(z)=1+xg(z)A(z)$, which is the generating function $1/(1-xg)$. Multiply the formula for $T_n$ by $z^n$ and sum over $n\ge1$.

(c) The work is the sum of the merge numbers of all runs, which is $T_n'(1)$, and $T_n(1)=t_n$. Differentiate $x\,h/(1-xg)$ in $x$: $\frac{d}{dx}\frac{xh}{1-xg}=\frac{h}{1-xg}+\frac{xhg}{(1-xg)^2}$. At $x=1$ this is $\frac{h(1-g)+hg}{(1-g)^2}=\frac{h}{(1-g)^2}$. The product form follows from $1/(1-g)=\sum a_nz^n$ and $h/(1-g)=\sum t_nz^n$, by part (c) of Theorem C5.5.4.2.2. $\square$

To test the lists, add the entries for $p=3$ and level 4: $(4+3+3+2+3+2+2)+(4+3+3+2+3+2)+(4+3+3+2)=19+17+12=48$, and the number of entries is $7+6+4=17=t_4$.

With the generating functions in hand, the number of passes follows from the position of their poles.

**Theorem C5.5.4.2.5 (the passes of the polyphase merge, added by the handbook).** Let $p\ge2$, let $\varphi$ be the root of Lemma C5.5.4.2.3, and put $\delta=\sum_{k=1}^pk\varphi^{-k}$. Then (a) $a_n=\varphi^n/\delta+O(r^n)$ for some $r<\varphi$. (b) $t_n=\gamma\varphi^n+O(r^n)$ with $\gamma=h(\varphi^{-1})/\delta$. (c) The work satisfies $W_n=(\alpha n+\beta)\varphi^n+O(nr^n)$ with $\alpha=\gamma/\delta$. (d) The number of passes $W_n/t_n$ of the merge phases satisfies $W_n/t_n=n/\delta+O(1)$. The distribution pass is not in $W_n$. For $S=t_n$ initial runs, $W_n/t_n=\dfrac{\ln S}{\delta\ln\varphi}+O(1)$.

Node: 5.4.2-thm-passes · Lean: not yet stated

The merge phases read the data about $n/\delta$ times, and the number of runs grows by the factor $\varphi$ per level, so the passes grow like $\ln S$ with the coefficient $1/(\delta\ln\varphi)$. Table 3 lists this coefficient for $T=3$ to 10, and Table 2 shows that the constant term in $O(1)$ is small.

For $p=2$, $\varphi=1.618034$ and $\delta=\varphi^{-1}+2\varphi^{-2}=0.618034+0.763932=1.381966$. So $1/\delta=0.7236$, $\ln\varphi=0.481212$, and the coefficient of $\ln S$ is $1/(\delta\ln\varphi)=1.504$. For $S=144$, $\ln S=4.9698$ and the formula gives $1.504\times4.970=7.47$, against the exact $W_{10}/t_{10}=7.465$ of Table 2. The two are this close because for $p=2$ the constant hidden in $O(1)$ happens to be small, about $-0.008$; it does not shrink with $n$. For $p=3$, $\varphi=1.839287$ and $\delta=1.617$, so the coefficient is $1/(1.617\times0.60942)=1.015$. For $S=17$, $n=4$ and $n/\delta=4/1.617=2.474$, against the exact $W_4/t_4=48/17=2.824$. The difference 0.350 is already close to the constant $\beta/\gamma$ of the proof, about 0.358, on which the column of Table 2 settles.

Everything comes from the pole of the generating functions nearest to the origin. The series $1/(1-g)$ and $h/(1-g)$ have a simple pole there, and $h/(1-g)^2$ has a double pole, at $z_0=1/\varphi$; no other pole is as close to 0. The coefficients are then read off the principal parts, and the rest is a remainder that grows more slowly.

*Proof.* First the generating functions. By Theorem C5.5.4.2.2 and Theorem C5.5.4.2.4, $\sum a_nz^n=1/(1-g)$, $\sum_{n\ge1}t_nz^n=h/(1-g)$ and $\sum_{n\ge1}W_nz^n=h/(1-g)^2$. By Lemma C5.5.4.2.3, $1-g$ has the simple root $z_0=1/\varphi$, and its other roots have modulus greater than $z_0$. Also $1-g$ has degree $p$ and $h(z_0)>0$ because $h$ has positive coefficients. Put $u=1-z/z_0$. Near $z_0$ one has $1-g(z)=g'(z_0)z_0u+O(u^2)$, because $1-g(z_0)=0$ and $z-z_0=-z_0u$.

Now the asymptotics. Subtract from each series its principal part at $z_0$. What is left is analytic in a disc $|z|<R$ with $R>z_0$, because the other roots are farther out. By Cauchy's estimate its coefficients are $O(r^n)$ for every $r>1/R$. Take $r$ between $1/R$ and $\varphi$. The principal parts are, with $\delta=z_0g'(z_0)$:
$$\frac1{1-g}\sim\frac{1}{\delta\,u},\qquad\frac{h}{1-g}\sim\frac{h(z_0)}{\delta\,u},\qquad\frac{h}{(1-g)^2}\sim\frac{h(z_0)}{\delta^2u^2}+\frac{c}{u}.$$
The constant $c$ comes from the next term of the Laurent series and is only a constant. Use $[z^n]\,u^{-1}=\varphi^n$ and $[z^n]\,u^{-2}=(n+1)\varphi^n$. This gives (a) with $a_n=\varphi^n/\delta+O(r^n)$, (b) with $\gamma=h(z_0)/\delta$, and (c) with $\alpha=h(z_0)/\delta^2=\gamma/\delta$ and $\beta=\alpha+c$. Also $\delta=z_0g'(z_0)=\sum kz_0^k=\sum k\varphi^{-k}$.

Divide (c) by (b): $W_n/t_n=\dfrac{\alpha n+\beta}{\gamma}+O(n(r/\varphi)^n)=\dfrac n\delta+\dfrac\beta\gamma+o(1)$. This is (d). For $S=t_n$ one has $\ln S=n\ln\varphi+\ln\gamma+o(1)$, so $n=\ln S/\ln\varphi+O(1)$. $\square$

A numerical check for $p=3$ and $n=10$: $\varphi^{10}=443.09$, $\delta=1.6170$ and $h(z_0)=3z_0+2z_0^2+z_0^3=2.3830$ with $z_0=1/\varphi$. So $\varphi^{10}/\delta=274.02$, against the exact $a_{10}=274$. Also $\gamma=2.3830/1.6170=1.4737$ and $\gamma\varphi^{10}=652.98$, against the exact $t_{10}=653$. The other two roots have modulus $0.7374$ and $0.7374^{10}=0.05$, so the errors are small, as the proof says.

Table 2 sets the exact passes against the first term $n/\delta$. The difference column settles quickly to the constant $\beta/\gamma$ of the proof, about $0.229$ for $T=3$, $0.358$ for $T=4$ and $0.443$ for $T=5$.

**Table 2.** The merge passes $W_n/t_n$ of the perfect distributions against the first term $n/\delta$.

| $T$ | $n$ | $t_n$ | $W_n$ | $W_n/t_n$ | $n/\delta$ | difference |
|---|---|---|---|---|---|---|
| 3 | 2 | 3 | 5 | 1.667 | 1.447 | 0.219 |
| 3 | 4 | 8 | 25 | 3.125 | 2.894 | 0.231 |
| 3 | 6 | 21 | 96 | 4.571 | 4.342 | 0.230 |
| 3 | 8 | 55 | 331 | 6.018 | 5.789 | 0.229 |
| 3 | 10 | 144 | 1075 | 7.465 | 7.236 | 0.229 |
| 4 | 2 | 5 | 8 | 1.600 | 1.237 | 0.363 |
| 4 | 4 | 17 | 48 | 2.824 | 2.474 | 0.350 |
| 4 | 6 | 57 | 232 | 4.070 | 3.711 | 0.360 |
| 4 | 8 | 193 | 1024 | 5.306 | 4.947 | 0.358 |
| 4 | 10 | 653 | 4272 | 6.542 | 6.184 | 0.358 |
| 5 | 2 | 7 | 11 | 1.571 | 1.133 | 0.439 |
| 5 | 4 | 25 | 68 | 2.720 | 2.265 | 0.455 |
| 5 | 6 | 94 | 361 | 3.840 | 3.398 | 0.442 |
| 5 | 8 | 349 | 1736 | 4.974 | 4.531 | 0.443 |
| 5 | 10 | 1297 | 7920 | 6.106 | 5.663 | 0.443 |

Table 3 gives the constants for more tapes. The coefficient of $\ln S$ falls from $1.504$ for three tapes to $0.728$ for ten, so in this range every added tape lowers the number of passes, though by less and less. As $p$ grows, $\varphi$ tends to 2 and $\delta$ tends to $\sum_kk2^{-k}=2$, so the coefficient tends to $1/(2\ln2)\approx0.721$, and many tapes gain little over ten.

**Table 3.** The constants of Theorem C5.5.4.2.5 for $T=3$ to $10$ tapes; the last column is $1/(\delta\ln\varphi)$, the coefficient of $\ln S$ in the number of merge passes.

| $T$ | $\varphi$ | $\delta$ | $1/(\delta\ln\varphi)$ |
|---|---|---|---|
| 3 | 1.618034 | 1.382 | 1.504 |
| 4 | 1.839287 | 1.617 | 1.015 |
| 5 | 1.927562 | 1.766 | 0.863 |
| 6 | 1.965948 | 1.859 | 0.796 |
| 7 | 1.983583 | 1.917 | 0.762 |
| 8 | 1.991964 | 1.951 | 0.744 |
| 9 | 1.996031 | 1.972 | 0.734 |
| 10 | 1.998029 | 1.984 | 0.728 |

### Algorithms and programs

The lists of merge numbers follow part (a) of Theorem C5.5.4.2.4 literally, and the procedure below builds them level by level.

**Algorithm C5.5.4.2.6 (levels and merge numbers of the perfect distributions, TAOCP Section 5.4.2).** Input: the number $p\ge2$ of input tapes and a level $N\ge1$. Output: for each level $n=1,\ldots,N$ and each tape $k$, the list $S[n][k]$ of Theorem C5.5.4.2.4. The count on tape $k$ is the length of the list.

Node: 5.4.2-alg-levels · Lean: not yet stated

Build level $n$ from level $n-1$ by the rule of part (a): add 1 to every entry of the first list of the level before, and put the result in front of every list that moves up one place.

```text
procedure MergeNumberLists(p, N):
    S[0][1] <- [0]
    for k <- 2 to p:  S[0][k] <- []
    for n <- 1 to N:
        head <- S[n-1][1] with 1 added to every entry
        for k <- 1 to p-1:
            S[n][k] <- head followed by S[n-1][k+1]
        S[n][p] <- head
    return S
```

Take $p=3$ and $N=4$. The loop builds the lists below; the column of counts is the length of each list, and the work is the sum of all their entries.

| $n$ | $S[n][1]$ | $S[n][2]$ | $S[n][3]$ | counts | work |
|---|---|---|---|---|---|
| 1 | (1) | (1) | (1) | (1,1,1) | 3 |
| 2 | (2,1) | (2,1) | (2) | (2,2,1) | 8 |
| 3 | (3,2,2,1) | (3,2,2) | (3,2) | (4,3,2) | 20 |
| 4 | (4,3,3,2,3,2,2) | (4,3,3,2,3,2) | (4,3,3,2) | (7,6,4) | 48 |

The counts are the level lists of Table 1, and the work column is $W_n$ of Table 2. For $n=4$ the head is $S[3][1]+1=(4,3,3,2)$; then $S[4][1]$ is the head followed by $S[3][2]=(3,2,2)$, $S[4][2]$ is the head followed by $S[3][3]=(3,2)$, and $S[4][3]$ is the head alone.

The invariant is that after the iteration for $n$, $S[n][k]$ is the list of merge numbers of tape $k$ at level $n$. At $n=0$ the lists are those of the theorem, and the loop body is rule (a) of Theorem C5.5.4.2.4, in which the head is the list of the output tape of the level before. So the invariant holds after every iteration, and the procedure stops after $N$ rounds.

Iteration $n$ writes $t_n$ entries, so the time and the memory of the whole procedure are $O(t_1+\cdots+t_N)$, which is $O(\varphi^N)$ by Theorem C5.5.4.2.5. For $p=3$ and $N=4$ the loop writes $3+5+9+17=34$ entries.

### The exercises

Exercises 1 to 3 are the ones to start with: they are about the horizontal distribution of Part 2, the order in which it deals runs and the way its dummy counts stay ordered from tape to tape. Exercises 4 and 6 are the best test of the proofs of Theorems C5.5.4.2.4 and C5.5.4.2.5, since they ask for the generating functions and the asymptotic step afresh, and exercise 5 supplies what Lemma C5.5.4.2.3 leaves out, that all $p$ roots are distinct. Exercises 8 to 12 explore the generalized Fibonacci numbers themselves, through counting problems, number systems and matrix powers, and exercises 14 and 15 reach the edge of what is known about the best level.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.4.2-1 | 16 |  | the order in which the first runs are dealt to the tapes, given the order of a later group of runs in the horizontal distribution of Part 2 | not yet stated | not yet in X3 |
| 5.4.2-2 | 21 | ▶ | true or false: all dummy runs are gone after two merge phases | not yet stated | not yet in X3 |
| 5.4.2-3 | 22 | ▶ | the dummy counts do not increase from tape to tape at the start of each level of the horizontal distribution, and why this matters | not yet stated | not yet in X3 |
| 5.4.2-4 | 20 | M | derive the generating functions of the merge numbers | not yet stated | not yet in X3 |
| 5.4.2-5 | 26 | HM | the polynomial $z^p-z^{p-1}-\cdots-1$ has $p$ distinct roots and exactly one of modulus above 1 | not yet stated | not yet in X3 |
| 5.4.2-6 | 24 | HM | the asymptotic formulas for the count and the ratio from a quotient of polynomials with a dominant root | not yet stated | not yet in X3 |
| 5.4.2-7 | 22 | HM | the asymptotics of the dominant root as $p\to\infty$ | not yet stated | not yet in X3 |
| 5.4.2-8 | 20 | M | ordered sums with parts at most $p$ are generalized Fibonacci numbers | not yet stated | not yet in X3 |
| 5.4.2-9 | 20 | M | binary strings with no $p$ consecutive ones are generalized Fibonacci numbers | not yet stated | not yet in X3 |
| 5.4.2-10 | 27 | M | a number system with generalized Fibonacci numbers as weights and its unique representations | not yet stated | not yet in X3 |
| 5.4.2-11 | 24 | M | the entries of an infinite string as the number of terms in the order-5 Fibonacci representation of $n-1$ | not yet stated | not yet in X3 |
| 5.4.2-12 | 18 | ▶ M | the power of a companion matrix and the perfect distributions | not yet stated | not yet in X3 |
| 5.4.2-13 | 22 | ▶ | a parity property of the perfect distributions | not yet stated | not yet in X3 |
| 5.4.2-14 | 35 | M | the monotonicity of the coefficients of the merge-number polynomials and the thresholds of the best level | not yet stated | not yet in X3 |
| 5.4.2-15 | 43 | M | a conjecture on the monotonicity of the least work over the levels | not yet stated | not yet in X3 |

### Lean

This part has no Lean counterpart, so its numbers rest on the proofs and the exact computations above. The library has the Fibonacci numbers and their recurrence, which is the case $p=2$ of the sequence $a_n$ of Theorem C5.5.4.2.2, but the Fibonacci numbers of order $p\ge3$, the merge numbers and the asymptotics are missing. A first statement would model a phase as a function on lists of run counts and prove part (a) of that theorem by induction on the level; it would say nothing about real tapes, rewinding or the lengths of runs, which is where such a statement and the machine would differ.

### Notes and history

R. L. Gilstad published the method in 1960 and gave it the name polyphase merge; the three-tape case goes back to an earlier memorandum of B. K. Betz, and the first mathematical analysis is due to W. C. Carter. The proof of Lemma C5.5.4.2.3 above needs only the triangle inequality, and exercise 5.4.2-5 asks for more, that all $p$ roots are distinct. The growth of the passes like $n/\delta$ comes straight from the double pole of $h/(1-g)^2$, and the handbook states it as Theorem C5.5.4.2.5. The case of an $S$ that is not a perfect total is the subject of Part 2.
