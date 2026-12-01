---
title: Superimposed coding, combinatorial hashing and balanced designs
follows: "6.5"
nodes: ["6.5-def-superimposed", "Theorem 6.5F", "6.5-def-bloom", "Theorem 6.5G", "6.5-def-bitsel", "Theorem 6.5T", "6.5-def-gustafson", "6.5-def-steiner", "Theorem 6.5N"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Superimposed coding, combinatorial hashing and balanced designs

### Overview

The methods of this file treat a record as a string of bits. Superimposed coding replaces the attributes of a record by the OR of short random codes, and a query for some attributes is a test of the bits of their codes. It admits false drops, and the probability of a false drop is computed exactly below. The Bloom filter is the same idea applied to the primary keys of one file. Gustafson's mapping and combinatorial hashing map records to few memory locations so that a query with unspecified bits needs only a few of them. The last part treats Steiner triple systems, which reduce the number of lists of an inverted file for queries on pairs.

### The ideas

**Codes may overlap.** The OR of codes loses information: a bit may be set by a different attribute. A query is answered by the records whose OR covers the query's code, and a few of them are wrong, the false drops.

**A hash address that keeps some bits of each key.** If a record's address is made of a few bits from each of its attributes, a query that gives most of the attributes fixes most of the address bits, and only the addresses that differ in the free bits are searched.

**A pair is in one block.** In a Steiner triple system every pair of objects lies in exactly one triple, so a query on a pair of attributes is answered from the lists of one triple.

### Definitions, results and proofs

**Definition C6.6.5.8 (superimposed coding).** Each attribute $a$ has a code $c(a)$, a set of $k$ bits chosen from $n$ bit positions. A record with the attribute set $R$ has the signature $\bigcup_{a\in R}c(a)$. A query for the attribute set $Q$ has the code $\bigcup_{a\in Q}c(a)$, and it selects the records whose signature contains the query code. A selected record that does not have all the attributes of $Q$ is a false drop.

Node: 6.5-def-superimposed · Lean: not yet stated

*Explanation.* A record that has the attributes of $Q$ is never missed. Only extra records can be selected.

*Example.* $n=6$, $k=2$, with the codes $c(a)=\{0,1\}$, $c(b)=\{2,3\}$, $c(d)=\{1,2\}$. The record with the attributes $\{a,b\}$ has the signature $\{0,1,2,3\}$, which contains $c(d)=\{1,2\}$, so a query for $d$ selects this record: a false drop.

*Example.* The same record is not selected by a query for $e$ with $c(e)=\{4,5\}$, because the bits $4,5$ are not in its signature.

**Theorem C6.6.5.9 (false drop probability).** Let each of the $r$ attributes of a record and each of the $q$ attributes of a query have a code that is a uniformly random $k$-subset of the $n$ bits, independently. Let $u$ be the number of bits in the union of the $q$ query codes; then $\Pr[u]$ is given by the recurrence below, and the probability that a record that has none of the query's attributes is selected is
$$\sum_u\Pr[u]\sum_{i=0}^{u}(-1)^i\binom ui\left(\frac{\binom{n-i}k}{\binom nk}\right)^{r}.$$

Node: Theorem 6.5F · Lean: not yet stated

*Explanation.* The inner sum is the probability that the union of the $r$ record codes covers $u$ given bits. The model lets attributes repeat in the record, which differs a little from the distinct attributes of a real file.

*Example.* $n=4$, $k=1$, $r=1$, $q=1$: $u=1$ with probability $1$, and the inner sum is $1-\binom11\frac{3}{4}=\frac14$. Indeed the single record bit must equal the single query bit.

*Example.* $n=4$, $k=2$, $r=1$, $q=1$: $u=2$ and the inner sum is $1-2\cdot\frac{\binom32}{\binom42}+\frac{\binom22}{\binom42}=1-1+\frac16=\frac16$. The record code must equal the query code, which has the probability $1/\binom42$.

*Proof.* The union of the $r$ record codes is a random set $W$. By inclusion-exclusion over the set $I$ of the $i$ chosen bits among the $u$ query bits that are missed by $W$, $\Pr[U\subseteq W]=\sum_{i}(-1)^i\binom ui\Pr[\text{given }i\text{ bits are all outside }W]$. The $r$ codes are independent, and a code avoids $i$ given bits with probability $\binom{n-i}k/\binom nk$, so the probability that all $r$ avoid them is the $r$-th power. The distribution of $u$: start with $u=0$; adding a code with $j$ bits among the $u$ present ones and $k-j$ outside gives $u+k-j$, with probability $\binom uj\binom{n-u}{k-j}/\binom nk$. $\square$

*Example.* The exact values for $n=32$, $k=3$, $r=6$ (computed by this formula), for a query of $q$ attributes:

| $q$ | false drop probability |
|---|---|
| 1 | 0.080605 |
| 2 | 0.007090 |
| 3 | 0.000673 |
| 4 | 0.0000684 |
| 5 | 0.00000738 |
| 6 | 0.00000084 |

A simulation of $1.5\cdot10^6$ records agrees for $q\le4$ to the printed accuracy of a few percent. The crude estimate $p^{kq}$ with $p=1-(1-k/n)^r=0.446$ is $0.0887$ for $q=1$, and it is too large, because the bits of the codes are not independent.

**Definition C6.6.5.10 (Bloom filter).** A bit table $b_0\dots b_{M-1}$ is set to zero. Each key $K$ of the file sets the $k$ bits $b_{h_1(K)},\dots,b_{h_k(K)}$ to $1$. A search argument $K'$ is declared absent if some $b_{h_j(K')}=0$, and otherwise the external file is searched.

Node: 6.5-def-bloom · Lean: not yet stated

*Explanation.* This is superimposed coding with the whole file as one record, and the keys as its attributes. A key in the file is never declared absent.

*Example.* $M=8$, $k=2$, $h_1(K)=K\bmod8$, $h_2(K)=\lfloor K/8\rfloor\bmod8$. Keys $3$ and $10$ set the bits $\{3,0\}$ and $\{2,1\}$. The argument $11$ has the bits $\{3,1\}$, both set, so the file is searched (a false drop). The argument $4$ has $\{4,0\}$, and $b_4=0$, so it is absent.

*Example.* With the same table the argument $19$ has $\{3,2\}$, both set: a false drop again. The argument $5$ has $\{5,0\}$ with $b_5=0$: absent.

**Theorem C6.6.5.11 (false drop rate of the Bloom filter).** With $N$ keys, the probability that a given bit of the table is $1$ is $1-(1-1/M)^{kN}\approx1-e^{-kN/M}$, and the probability that an absent key is not recognized is about $(1-e^{-kN/M})^k$. For a given ratio $c=M/N$ this is least at $k=c\ln2$, where it equals $2^{-k}$.

Node: Theorem 6.5G · Lean: not yet stated

*Explanation.* The table is half full at the best $k$. About $1.44k$ bits per key are needed for the rate $2^{-k}$.

*Example.* $c=8$ gives the best $k=5.5$ and the rate $2^{-5.5}=0.0221$. With the integer $k=5$ the rate is $0.02168$ and with $k=6$ it is $0.02158$ (the formula), so $k=6$ is the better integer choice.

*Example.* $c=16$ gives the best $k=11.09$ and the rate $2^{-11.09}=0.00046$.

*Plan of the proof.* The bit probability is a count of independent trials. For the minimum, write the rate as a function of $x=e^{-k/c}$ and use a symmetry.

*Proof.* Each of the $kN$ settings hits a given bit with probability $1/M$, independently (the hash values of the keys are random), so a bit stays $0$ with probability $(1-1/M)^{kN}\approx e^{-kN/M}$. An absent key tests $k$ bits, each $1$ with the probability $1-e^{-k/c}$, and the events are independent in the model. So the rate is $f=(1-x)^k$ with $x=e^{-k/c}$, that is $k=-c\ln x$, and $\ln f=k\ln(1-x)=-c\ln x\ln(1-x)$. With $g(x)=\ln x\ln(1-x)$ the rate is $\ln f=-c\,g(x)$, so the least rate is at the largest $g$. The function $g$ is symmetric under $x\leftrightarrow1-x$, so $x=\tfrac12$ is a critical point. That it is the only one, and a maximum of $g$, is a routine check of the sign of $g'(x)=\frac{\ln(1-x)}x-\frac{\ln x}{1-x}$, which is stated here without a written proof. At $x=\tfrac12$ the value is $k=c\ln2$ and $f=2^{-k}$. $\square$

*Example.* A simulation made for this chapter, with $N=2000$ keys, $300000$ absent-key probes per row and a fixed seed (simulated column) against the formula.

| $M/N$ | $k$ | formula $(1-e^{-k/c})^k$ | simulated |
|---|---|---|---|
| 4 | 3 | 0.14689 | 0.14541 |
| 8 | 5 | 0.02168 | 0.02266 |
| 8 | 6 | 0.02158 | 0.02017 |
| 10 | 7 | 0.00819 | 0.00891 |
| 12 | 8 | 0.00314 | 0.00321 |
| 16 | 11 | 0.00046 | 0.00046 |

**Definition C6.6.5.12 (Gustafson's mapping).** The attributes are hashed to the positions $0,\dots,n-1$. A record whose hashed positions are $p_1<p_2<\dots<p_s$ with $s\le k$ is completed to exactly $k$ positions by random extra positions. The $k$-subset is mapped to the number $\binom{p_1}{1}+\binom{p_2}2+\dots+\binom{p_k}k$.

Node: 6.5-def-gustafson · Lean: not yet stated

*Explanation.* The number identifies the subset, so the records are kept in $\binom nk$ lists. A query for $t$ attributes with distinct hashed positions needs only the lists whose subset contains these $t$ positions, which are $\binom{n-t}{k-t}$ of the $\binom nk$.

*Example.* $n=5$, $k=2$: $\{0,1\}\mapsto\binom01+\binom12=0$, $\{0,2\}\mapsto0+\binom22=1$, $\{1,2\}\mapsto1+1=2$, $\{0,3\}\mapsto0+\binom32=3$.

*Example.* A query for $t=1$ position in $n=5$, $k=2$ looks at $\binom41=4$ of the $\binom52=10$ lists. For $n=16$, $k=6$ and $t=3$, $\binom{13}3=286$ of $8008$ lists, which is $3.6\%$.

**Theorem C6.6.5.13 (the numbering is a bijection).** The map $\{p_1<\dots<p_k\}\mapsto\sum_i\binom{p_i}i$ is a bijection from the $k$-subsets of $\{0,\dots,n-1\}$ onto $\{0,\dots,\binom nk-1\}$.

Node: Theorem 6.5T · Lean: not yet stated

*Explanation.* It is the combinatorial number system. The numbers are the position of the subset in the order by the largest element first.

*Example.* For $n=4$, $k=2$ the six subsets $\{0,1\},\{0,2\},\{1,2\},\{0,3\},\{1,3\},\{2,3\}$ get $0,1,2,3,4,5$.

*Example.* For $n=12$, $k=4$ a program confirmed that the $495$ subsets get exactly the numbers $0,\dots,494$.

*Proof.* Induction on $k$ (with $k=1$: $p_1\mapsto p_1$). The subsets with the largest element $p_k=p$ have the numbers $\binom pk+(\text{number of the }(k-1)\text{-subset of }\{0,\dots,p-1\})$, which by induction fill $\binom pk,\dots,\binom pk+\binom p{k-1}-1=\binom{p+1}k-1$. These blocks for $p=k-1,k,\dots,n-1$ follow each other and fill $0,\dots,\binom nk-1$. $\square$

**Definition C6.6.5.14 (combinatorial hashing by bit selection).** Records have $m$ bits. Choose $n$ of the positions, and let the address of a record be its $n$ bits at these positions. A basic query has $0$, $1$ or $*$ in each position.

Node: 6.5-def-bitsel · Lean: not yet stated

*Explanation.* A basic query fixes some of the selected bits and leaves the others free, so it asks for $2^{f}$ addresses, where $f$ is the number of selected positions on which it has $*$.

*Example.* $m=6$, selected positions $0,1,2$. The query $1{*}0\,{*}{*}{*}$ has $f=1$ and asks for the $2$ addresses $100$ and $110$ (bits $0,1,2$).

*Example.* The query ${*}{*}{*}\,101$ has $f=3$ and asks for all $8$ addresses.

**Lemma C6.6.5.15 (cost of bit selection).** Take $m=5$ and the selected positions $\{0,1,2\}$. For a random basic query with exactly $t$ specified bits the mean number of addresses is $E[2^f]$ with $f$ the number of the three selected positions that are unspecified. Over all queries with $t$ specified bits the mean is $8,\ 5.6,\ 3.8,\ 2.5,\ 1.6,\ 1$ for $t=0,\dots,5$.

Node: 6.5-def-bitsel · Lean: not yet stated

*Explanation.* The fewer bits the query gives, the more of the table is read. The mean is taken over the choice of the specified positions, all choices equally likely.

*Example.* $t=1$: the one specified bit is selected with the probability $3/5$, so $f=2$ with probability $3/5$ and $f=3$ with probability $2/5$, and $E=\frac35\cdot4+\frac25\cdot8=5.6$.

*Example.* $t=4$: the one unspecified bit is selected with probability $3/5$, so $f=1$ with that probability and $f=0$ otherwise, and $E=\frac35\cdot2+\frac25\cdot1=1.6$.

*Proof.* The $t$ specified positions are a uniform $t$-subset of the five, so $f=3-j$ where $j$ is the number of selected positions among the specified, hypergeometric. $E[2^{3-j}]=\sum_j\binom3j\binom2{t-j}2^{3-j}/\binom5t$; for $t=2$ this is $(\binom22\cdot8+\binom31\binom21\cdot4+\binom32\cdot2)/10=(8+24+6)/10=3.8$, and the other rows are computed in the same way. $\square$

**Remark C6.6.5.16 (three tables).** If a record of $3\ell$ bits is stored three times, once in a table addressed by each block of $\ell$ bits, a query with $k$ unspecified bits leaves at most $\lfloor k/3\rfloor$ unspecified bits in the best block, so it reads at most $2^{\lfloor k/3\rfloor}$ lists of the table of that block.

**Definition C6.6.5.17 (Steiner triple system).** A Steiner triple system of order $v$ is a set of triples of $\{0,\dots,v-1\}$ such that every pair of distinct objects lies in exactly one triple.

Node: 6.5-def-steiner · Lean: not yet stated

*Explanation.* If the triples are the blocks of an inverted file for queries on two attributes, each record is in the lists of the blocks that it meets, and a pair query is answered from one block.

*Example.* $v=7$: the triples $\{i,i+1,i+3\}$ modulo $7$ for $i=0,\dots,6$, which are $\{0,1,3\},\{1,2,4\},\{2,3,5\},\{3,4,6\},\{4,5,0\},\{5,6,1\},\{6,0,2\}$. A program confirmed that each of the $21$ pairs is in exactly one of them.

*Example.* $v=3$: the single triple $\{0,1,2\}$.

**Theorem C6.6.5.18 (necessary conditions).** If a Steiner triple system of order $v$ exists, it has $v(v-1)/6$ triples, each object lies in $(v-1)/2$ of them, and $v\equiv1$ or $3\pmod6$.

Node: Theorem 6.5N · Lean: not yet stated

*Explanation.* The counts are what a storage plan needs: a record with attributes in all positions is in every triple's lists.

*Example.* $v=7$: $7$ triples, each object in $3$. $v=9$: $12$ triples, each object in $4$.

*Example.* $v=5$ has no system, because $(5-1)/2=2$ is an integer but $5\cdot4/6$ is not.

*Proof.* There are $\binom v2$ pairs and each triple covers $3$, so the number of triples is $v(v-1)/6$. Fix an object $x$. The other $v-1$ objects are paired with $x$ once each, and each triple through $x$ covers two of them, so $x$ is in $(v-1)/2$ triples. Both numbers are integers, so $v$ is odd, and $v(v-1)\equiv0\pmod 3$ gives $v\equiv0$ or $1\pmod3$, and with $v$ odd, $v\bmod 6\in\{1,3\}$. $\square$

*Example (blocks of size six).* The $31$ blocks $B_i=\{(b+i)\bmod31:b\in\{0,4,16,21,22,24\}\}$ cover every pair of the $31$ objects exactly once (a program checked all $465$ pairs). The reason is that the $30$ differences $(a-a')\bmod31$ of distinct elements of $\{0,4,16,21,22,24\}$ are all different, hence each nonzero residue occurs once, so for the pair $\{x,y\}$ there is one pair $(a,a')$ with $a-a'\equiv x-y$ and the shift $i=x-a$ is determined.

### Algorithms and programs

The algorithms of this file are the definitions of the mappings above, each with a hand run. The code of a query for the Bloom filter is the loop over the $k$ tested bits that stops at the first zero bit; its cost is $k$ table reads in the worst case and about $1/(1-\text{fill})$ reads for an absent key, the mean of a geometric count truncated at $k$.

### The exercises

The table lists the 20 exercises of Section 6.5. The Solution column names the solutions in X3.

| Exercise | Rating | Markers | Solution |
|---|---|---|---|
| 6.5-1 | 27 | ▶ M | X3, Exercise 6.5-1 |
| 6.5-2 | 25 | M | X3, Exercise 6.5-2 |
| 6.5-3 | 19 |  | X3, Exercise 6.5-3 |
| 6.5-4 | 30 | M | X3, Exercise 6.5-4 |
| 6.5-5 | 40 |  | X3, Exercise 6.5-5 |
| 6.5-6 | 20 | ▶ M | X3, Exercise 6.5-6 |
| 6.5-7 | 24 | M | X3, Exercise 6.5-7 |
| 6.5-8 | 32 | M | X3, Exercise 6.5-8 |
| 6.5-9 | 20 | M | X3, Exercise 6.5-9 |
| 6.5-10 | 32 | M | X3, Exercise 6.5-10 |
| 6.5-11 | 25 | M | X3, Exercise 6.5-11 |
| 6.5-12 | 23 | M | X3, Exercise 6.5-12 |
| 6.5-13 | 25 | M | X3, Exercise 6.5-13 |
| 6.5-14 | 28 |  | X3, Exercise 6.5-14 |
| 6.5-15 | 30 | HM | X3, Exercise 6.5-15 |
| 6.5-16 | 25 | ▶ | X3, Exercise 6.5-16 |
| 6.5-17 | 30 | ▶ M | X3, Exercise 6.5-17 |
| 6.5-18 | 35 | ▶ M | X3, Exercise 6.5-18 |
| 6.5-19 | 22 | M | X3, Exercise 6.5-19 |
| 6.5-20 | 47 | M | X3, Exercise 6.5-20 |

### Lean

Nothing of this file is stated in Lean yet.

### Notes and history

Superimposed coding was used with edge-notched cards before computers, and it is older than hashing. Bloom introduced the filter that carries his name in 1970, Gustafson's mapping is from his thesis, and combinatorial hashing is due to Rivest. The false drop table of this file and the Bloom simulation were made for this chapter.
