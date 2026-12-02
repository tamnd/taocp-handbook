---
title: Superimposed coding, combinatorial hashing and balanced designs
follows: "6.5"
nodes: ["6.5-def-superimposed", "6.5-thm-false-drop", "6.5-def-bloom", "6.5-thm-bloom", "6.5-def-gustafson", "6.5-thm-colex", "6.5-def-combinatorial", "6.5-thm-partial-match", "6.5-lem-bitsel", "6.5-def-steiner", "6.5-(17)", "6.5-alg-generalized-trie", "6.5-note-compare"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Superimposed coding, combinatorial hashing and balanced designs

### Overview

Inverted lists spend one list on every attribute value, which for a large file is a great deal of storage. The methods of this file see a record as a string of bits and trade a little accuracy for far less space. Superimposed coding replaces the attributes of a record by the OR of short random codes, so that a query for some attributes is a test of bits; it admits false drops, and their probability is computed exactly below for a simple random model. The Bloom filter applies the same idea to the primary keys of one file. Gustafson's mapping and combinatorial hashing send each record to one of a few memory locations so that a query with unspecified bits needs only a few of them, and a generalized trie answers the same queries by a search that splits at each unspecified bit. The last topic is the Steiner triple system, which reduces the number of lists of an inverted file for queries on pairs. The file uses the hashing of Section 6.4 and the tries of Section 6.3.

### The ideas

The OR of several codes loses information, because a bit may be set by a different attribute. A query is answered by the records whose OR covers the code of the query. No record that has the queried attributes is missed, but a few that do not have them are selected, and these are the false drops. The design question is how far the code length and the number of bits per code can push the false drops down.

A different way to save space is to build the address of a record from a few bits of each attribute. A query that gives most of the attributes then fixes most of the address bits, and only the addresses that differ in the free bits have to be read.

For queries on pairs of attributes there is a third idea, from design theory. In a Steiner triple system every pair of objects lies in exactly one triple, so the answer to a pair query is held by the lists of one triple.

### Definitions, results and proofs

The first question is what a signature is and when a record is selected by a query.

**Definition C6.6.5.11 (superimposed coding).** Each attribute $a$ has a code $c(a)$, a set of $k$ bits chosen from $n$ bit positions. A record with the attribute set $R$ has the signature $\bigcup_{a\in R}c(a)$. A query for the attribute set $Q$ has the code $\bigcup_{a\in Q}c(a)$, and it selects the records whose signature contains the query code. A selected record that does not have all the attributes of $Q$ is a false drop.

Node: 6.5-def-superimposed · Lean: not yet stated

A record that has the attributes of $Q$ is never missed, and only extra records can be selected. Read column by column, the signatures form an inverted file in bit-string form with only $n$ columns.

Let $n=6$ and $k=2$, with the codes $c(a)=\{0,1\}$, $c(b)=\{2,3\}$, $c(d)=\{1,2\}$. The record with the attributes $\{a,b\}$ has the signature $\{0,1,2,3\}$, which contains $c(d)=\{1,2\}$, so a query for $d$ selects this record: a false drop, produced by bit $1$ from $a$ and bit $2$ from $b$. A query for $e$ with $c(e)=\{4,5\}$ does not select it, because the bits $4$ and $5$ are not in its signature.

How often does this happen? Under a random model the probability can be written down exactly.

**Theorem C6.6.5.12 (false drop probability in a random model, added by C6).** Let each of the $r$ attributes of a record and each of the $q$ attributes of a query have a code that is a uniformly random $k$-subset of the $n$ bits, all independent. Let $u$ be the number of bits in the union of the $q$ query codes. Then the probability that the record is selected is $\sum_u\Pr[u]\sum_{i=0}^{u}(-1)^i\binom ui\bigl(\binom{n-i}k/\binom nk\bigr)^{r}$, where $\Pr[u]$ follows from $\Pr[u=0]=1$ before any query code and the rule that one more code takes $u$ to $u+k-j$ with probability $\binom uj\binom{n-u}{k-j}/\binom nk$.

Node: 6.5-thm-false-drop · Lean: not yet stated

The record codes are independent of the query codes, so the record plays the part of a record that has none of the query's attributes. The inner sum is the probability that the union of the $r$ record codes covers a given set of $u$ bits. The model lets two attributes of a record have the same code, whereas eq. 6.5(11) of the book uses $r$ distinct attributes and $q$ distinct query attributes; exercise 6.5-4 asks for the exact formulas in that model, so the numbers below are close to, but not the same as, numbers of that model.

The formula is easy to test in the smallest cases. For $n=4$, $k=1$, $r=1$, $q=1$ the value $u=1$ has probability $1$ and the inner sum is $1-\binom11\frac34=\frac14$; indeed the single record bit must equal the single query bit. For $n=4$, $k=2$, $r=1$, $q=1$ the value is $u=2$ and the inner sum is $1-2\cdot\frac{\binom32}{\binom42}+\frac{\binom22}{\binom42}=1-1+\frac16=\frac16$, which is $1/\binom42$, the probability that the record code equals the query code.

A case with $r=2$ can be checked against a count. Let $n=5$, $k=2$, $r=2$, $q=1$. The formula gives $1-2\left(\frac6{10}\right)^2+\left(\frac3{10}\right)^2=1-0.72+0.09=0.37$. Fix the query code $\{x,y\}$ and count the ordered pairs $(C_1,C_2)$ of record codes, $10\cdot10=100$ in all. The pairs with $C_1=\{x,y\}$ are $10$. The pairs with $C_2=\{x,y\}\ne C_1$ are $9$. Otherwise one code must contain $x$ but not $y$ and the other $y$ but not $x$: there are $3$ codes of each kind, in two orders, so $3\cdot3\cdot2=18$ pairs. The total is $10+9+18=37$ of $100$, which agrees.

The proof is inclusion and exclusion on the bits that the record misses, followed by an average over the size of the query union.

*Proof.* The union of the $r$ record codes is a random set $W$. For a fixed set $U$ of $u$ bits, inclusion and exclusion over the set $I\subseteq U$ of bits that $W$ misses gives $\Pr[U\subseteq W]=\sum_{i=0}^u(-1)^i\binom ui\Pr[i\text{ given bits are all outside }W]$. A code avoids $i$ given bits with probability $\binom{n-i}k/\binom nk$, and the $r$ codes are independent, so all $r$ avoid them with the $r$-th power of that probability. The query union $U$ is independent of $W$, so the total probability is the mean over $u$. For the law of $u$: a new code with $j$ bits among the $u$ bits present and $k-j$ bits outside them is chosen in $\binom uj\binom{n-u}{k-j}$ of the $\binom nk$ ways, and it raises the count to $u+k-j$. $\square$

For a table of exact values take $n=24$, $k=2$, $r=4$, and let $q$ be the number of attributes in the query.

| $q$ | false drop probability |
|---|---|
| 1 | 0.078561 |
| 2 | 0.0065196 |
| 3 | 0.00056513 |
| 4 | 0.000050711 |
| 5 | 0.0000046771 |

Each extra query attribute divides the probability by a factor between $10.8$ and $12.1$, so a few attributes in the query make the false drops rare. The crude estimate $p^{kq}$, with $p=1-(1-k/n)^r=0.29393$ the probability that a given bit is set, gives $0.08640$ for $q=1$. It is too large, because the events "bit $s$ is set" for different $s$ are not independent.

The same idea applies when the "record" is a whole file and the "attributes" are its keys. The result is a small table that rejects most absent keys without touching the file.

**Definition C6.6.5.13 (Bloom filter).** A bit table $b_0\dots b_{M-1}$ is set to zero. Each key $K$ of the file sets the $k$ bits $b_{h_1(K)},\dots,b_{h_k(K)}$ to $1$. A search argument $K'$ is declared absent if some $b_{h_j(K')}=0$, and otherwise the external file is searched.

Node: 6.5-def-bloom · Lean: not yet stated

This is superimposed coding with the whole file as one record. A key in the file is never declared absent, so an error can only be a false drop, a wasted search of the file. The filter pays when most search arguments are absent and a rejected argument costs nothing more.

Let $M=8$ and $k=2$, with $h_1(K)=K\bmod8$ and $h_2(K)=\lfloor K/8\rfloor\bmod8$. The keys $3$ and $10$ set the bits $\{3,0\}$ and $\{2,1\}$. The argument $11$ has the bits $\{3,1\}$, both set, so the file is searched in vain: a false drop. The argument $19$ has the bits $\{3,2\}$, again both set, and again a false drop. The arguments $4$ and $5$ have the bits $\{4,0\}$ and $\{5,0\}$, and $b_4=b_5=0$, so both are declared absent.

The designer chooses $k$, and the next theorem says which $k$ is best for a given number of bits per key.

**Theorem C6.6.5.14 (false drop rate of the Bloom filter, added by C6).** Let the $kN$ hash values of the $N$ keys and the $k$ hash values of an absent argument be independent and uniform on $\{0,\dots,M-1\}$. A given bit of the table is $1$ with probability $1-(1-1/M)^{kN}\approx1-e^{-kN/M}$, and the probability that an absent key is not recognized is about $(1-e^{-kN/M})^k$. For a fixed ratio $c=M/N$, this approximation, as a function of a real $k>0$, has its only minimum at $k=c\ln2$, where it equals $2^{-k}$.

Node: 6.5-thm-bloom · Lean: not yet stated

The book gives the approximation $(1-e^{-kN/M})^k$. At the best $k$ the table is half full, and a rate of $2^{-k}$ costs $c=k/\ln2\approx1.443k$ bits per key. For $c=8$ the best real $k$ is $8\ln2=5.545$ and the rate is $2^{-5.545}=0.02142$; the integers next to it give $(1-e^{-5/8})^5=0.02168$ and $(1-e^{-6/8})^6=0.02158$, both a little above the real minimum, so $k=6$ is the better integer choice. For $c=16$ the best real $k$ is $11.090$ and the rate is $2^{-11.090}=0.000459$, and the integer $k=11$ gives $0.000459$ to three digits.

The proof has two parts: the probability of a set bit comes from independent trials, and the minimum is found by a change of variable that exposes a symmetry.

*Proof.* Each of the $kN$ hash values hits a given bit with probability $1/M$, independently, so the bit stays $0$ with probability $(1-1/M)^{kN}$. Since $\ln(1-1/M)\approx-1/M$, this is about $e^{-kN/M}=e^{-k/c}$. An absent key tests $k$ bits; with each bit taken to be $1$ independently with probability $1-e^{-k/c}$, the rate is $f=(1-e^{-k/c})^k$.

Put $x=e^{-k/c}$. As $k$ runs over $(0,\infty)$, $x$ runs over $(0,1)$, and $k=-c\ln x$ is a decreasing bijection, so it is enough to minimize over $x$. Then $\ln f=k\ln(1-x)=-c\,g(x)$ with $g(x)=\ln x\,\ln(1-x)$, and $f$ is least where $g$ is largest. The derivative is
$$g'(x)=\frac{\ln(1-x)}{x}-\frac{\ln x}{1-x}=\frac{h(x)}{x(1-x)},\qquad h(x)=(1-x)\ln(1-x)-x\ln x.$$
The sign of $g'$ is the sign of $h$. Three facts about $h$ on $(0,1)$:

1. $h(1-x)=x\ln x-(1-x)\ln(1-x)=-h(x)$, so $h(\tfrac12)=0$.
2. $h(x)\to0$ as $x\to0$, because $(1-x)\ln(1-x)\to0$ and $x\ln x\to0$.
3. $h'(x)=-\ln(1-x)-1-\ln x-1=-\ln\bigl(x(1-x)\bigr)-2$ and $h''(x)=-\frac1x+\frac1{1-x}=\frac{2x-1}{x(1-x)}$, so $h''<0$ on $(0,\tfrac12)$ and $h$ is strictly concave there.

Set $h(0)=0$. By fact 2, $h$ is continuous on $[0,\tfrac12]$, and by fact 3 it is strictly concave there. For $0<x<\tfrac12$ write $x=(1-\lambda)\cdot0+\lambda\cdot\tfrac12$ with $\lambda=2x\in(0,1)$. Strict concavity gives $h(x)>(1-\lambda)h(0)+\lambda h(\tfrac12)=0$. So $h>0$ on $(0,\tfrac12)$, and by fact 1, $h<0$ on $(\tfrac12,1)$. Hence $g$ increases on $(0,\tfrac12]$ and decreases on $[\tfrac12,1)$, and $x=\tfrac12$ is the only critical point and the only maximum of $g$.

At $x=\tfrac12$ the value is $k=-c\ln\tfrac12=c\ln2$ and $f=(1-\tfrac12)^k=2^{-k}$. $\square$

How good is the approximation? In the model of the theorem, a table with a fraction $F$ of $1$ bits rejects an absent key with probability $1-F^k$, so the exact rate is $E[F^k]$. Inclusion and exclusion over the distinct bits probed gives it exactly, and for $N=1000$ keys the values are these.

| $c=M/N$ | $k$ | approximation $(1-e^{-k/c})^k$ | exact rate, $N=1000$ |
|---|---|---|---|
| 4 | 3 | 0.14689 | 0.14696 |
| 8 | 5 | 0.02168 | 0.02169 |
| 8 | 6 | 0.02158 | 0.02159 |
| 10 | 7 | 0.00819 | 0.00820 |
| 12 | 8 | 0.00314 | 0.00315 |
| 16 | 11 | 0.00046 | 0.00046 |

The exact rate is always a little larger, and two facts explain the direction: $(1-1/M)^{kN}<e^{-kN/M}$, so $E[F]>1-e^{-k/c}$, and $E[F^k]\ge(E[F])^k$ because $t\mapsto t^k$ is convex.

Superimposed coding saves space and still reads every signature. The next two methods avoid that by sending records to few places, and the first needs a numbering of the subsets of positions.

**Definition C6.6.5.15 (Gustafson's mapping).** The attributes are hashed to the positions $0,\dots,n-1$. A record whose hashed positions are $p_1<p_2<\dots<p_s$ with $s\le k$ is completed to exactly $k$ positions by extra positions chosen at random. The $k$-subset $p_1<\dots<p_k$ is mapped to the number $\binom{p_1}{1}+\binom{p_2}2+\dots+\binom{p_k}k$, and the record goes into the list with that number.

Node: 6.5-def-gustafson · Lean: not yet stated

The number identifies the subset (Theorem C6.6.5.16), so the records are kept in $\binom nk$ lists. A query for $t$ attributes with distinct hashed positions needs only the lists whose subset contains these $t$ positions, which are $\binom{n-t}{k-t}$ of the $\binom nk$.

For $n=5$ and $k=2$: $\{0,1\}\mapsto\binom01+\binom12=0$, $\{0,2\}\mapsto0+\binom22=1$, $\{1,2\}\mapsto1+1=2$ and $\{0,3\}\mapsto0+\binom32=3$. For $n=12$ and $k=4$ the record with the positions $\{1,4,7,10\}$ goes to the list $\binom11+\binom42+\binom73+\binom{10}4=1+6+35+210=252$, and a query for $t=2$ attributes reads $\binom{10}2=45$ of the $\binom{12}4=495$ lists, that is $9.1\%$ of the file.

That the numbering really gives each list a different number, with no gaps, is the content of the next theorem.

**Theorem C6.6.5.16 (the numbering is a bijection, added by C6).** For $k\ge1$, the map $\{p_1<\dots<p_k\}\mapsto\sum_{i=1}^k\binom{p_i}i$ is a bijection from the $k$-subsets of $\{0,\dots,n-1\}$ onto $\{0,\dots,\binom nk-1\}$.

Node: 6.5-thm-colex · Lean: not yet stated

This is the combinatorial number system of exercise 1.2.6-56, which the book cites for this step. The number of a subset is its position when the subsets are ordered by the largest element first, then by the next largest, and so on. For $n=4$ and $k=2$ the six subsets $\{0,1\},\{0,2\},\{1,2\},\{0,3\},\{1,3\},\{2,3\}$ get $0,1,2,3,4,5$, and for $n=12$ and $k=4$ the $495$ subsets get each of $0,\dots,494$ exactly once, as the theorem says.

The idea of the proof is that the subsets with a given largest element form one block of consecutive numbers, and the blocks follow each other without a gap.

*Proof.* Induction on $k$. For $k=1$ the map is $p_1\mapsto p_1$. Let $k\ge2$. The subsets with the largest element $p_k=p$ have the numbers $\binom pk+m$, where $m$ is the number of the $(k-1)$-subset $\{p_1,\dots,p_{k-1}\}$ of $\{0,\dots,p-1\}$. By induction $m$ runs once through $0,\dots,\binom p{k-1}-1$, so these subsets fill $\binom pk,\dots,\binom pk+\binom p{k-1}-1=\binom{p+1}k-1$ once each. The blocks for $p=k-1,k,\dots,n-1$ start at $\binom{k-1}k=0$ and each starts where the previous one ends, so together they fill $0,\dots,\binom nk-1$ once each. $\square$

A more flexible scheme builds the address from pieces of the record.

**Definition C6.6.5.17 (combinatorial hashing).** Records have $m$ bits, or $m$ fields. A combinatorial hash function maps each record to an address of $n$ bits, with $n<m$, and a list is kept for each address. A basic query must read the lists of all addresses that some record matching the query can have. The simplest such function is bit selection: choose $n$ of the $m$ positions and let the address be the bits of the record at these positions.

Node: 6.5-def-combinatorial · Lean: not yet stated

A good function spreads every basic query over few addresses. For bit selection a basic query fixes some of the selected bits and leaves the others free, so it reads $2^{f}$ addresses, where $f$ is the number of selected positions on which it has $*$. The book's mapping 6.5(13), from $4$ bits to $3$, does better, because it ignores no position of the record: a query with $u$ free bits reads about $8^{u/4}$ addresses on average, with little dependence on which bits are free.

Let $m=6$ and select the positions $0,1,2$. The query $1{*}0{*}{*}{*}$ has $f=1$ and reads the $2$ addresses $100$ and $110$. The query ${*}{*}{*}101$ specifies three bits but has $f=3$, so it reads all $8$ addresses: bit selection is helpless against a query that lies outside the selected positions.

A good small mapping, used on each block of a record, gives a good large one. The next theorem makes that precise.

**Theorem C6.6.5.18 (partial match on a composite address, added by C6).** Split the record into blocks $x=(x_1,\dots,x_r)$ and let the address be the juxtaposition $g_1(x_1)\dots g_r(x_r)$. A basic query $Q=(Q_1,\dots,Q_r)$, split in the same way, must read exactly the addresses of the set $A_1(Q_1)\times\dots\times A_r(Q_r)$, where $A_i(Q_i)$ is the set of values $g_i(x_i)$ over the blocks $x_i$ that match $Q_i$. So it reads $\prod_i|A_i(Q_i)|$ lists. In particular, if each $g_i$ maps a field to $b$ bits and takes all $2^b$ values on the values of the field, a query that leaves $u$ of the $m=r$ fields unspecified and gives the others reads exactly $2^{bu}$ lists; with $N\approx2^{bm}$ records, this is about $N^{u/m}$.

Node: 6.5-thm-partial-match · Lean: not yet stated

The cost of a query is a product over the blocks. The book makes this point for its mapping 6.5(13) on blocks of $4$ bits, and exercise 6.5-6 asks for the mean of the product over all queries with $t$ specified bits.

Take eight fields, each hashed to $3$ bits, which gives $2^{24}=16{,}777{,}216$ lists. A query that gives five fields and leaves three free reads $2^{3\cdot3}=512$ lists; with $N=2^{24}$ records this is $N^{3/8}=2^9=512$, so about $512$ records are read when each list holds about one record. For a case small enough to list, take records of $6$ bits in two blocks of $3$ bits, each block mapped to its first two bits. The query $1{*}0\,{*}1{*}$ has $A_1=\{10,11\}$ and $A_2=\{01,11\}$, so it reads the $2\cdot2=4$ addresses $1001$, $1011$, $1101$, $1111$.

The proof shows that the set of addresses is a product because the blocks constrain separately.

*Proof.* A basic query constrains each position separately, so a record matches $Q$ exactly when each block $x_i$ matches $Q_i$. The address of a matching record is $(g_1(x_1),\dots,g_r(x_r))$ with $g_i(x_i)\in A_i(Q_i)$, so every address read lies in the product. Conversely, for any choice $a_i\in A_i(Q_i)$, pick a matching block $x_i$ with $g_i(x_i)=a_i$ for each $i$; the record $(x_1,\dots,x_r)$ matches $Q$ and has the address $(a_1,\dots,a_r)$. So the set is the product, and its size is the product of the sizes. For the special case, a given field has one value, so $|A_i|=1$, and a free field has all values, so $|A_i|=2^b$; the product is $2^{bu}=(2^{bm})^{u/m}$. $\square$

To see what plain bit selection costs on average, take a short record.

**Lemma C6.6.5.19 (mean cost of bit selection, added by C6).** Take $m=5$ and the selected positions $\{0,1,2\}$. Over all basic queries with exactly $t$ specified bits, the mean number of addresses read is $8,\ 5.6,\ 3.8,\ 2.5,\ 1.6,\ 1$ for $t=0,1,2,3,4,5$.

Node: 6.5-lem-bitsel · Lean: not yet stated

The fewer bits the query gives, the more of the table is read. The value of a specified bit does not change the count, so the mean is over the $\binom5t$ choices of the specified positions, all equally likely. For $t=1$ the one specified bit is a selected position with probability $3/5$, so $f=2$ with probability $3/5$ and $f=3$ with probability $2/5$, and the mean is $\frac35\cdot4+\frac25\cdot8=5.6$. For $t=4$ the one unspecified bit is a selected position with probability $3/5$, so $f=1$ with that probability and $f=0$ otherwise, and the mean is $\frac35\cdot2+\frac25\cdot1=1.6$.

*Proof.* Let $j$ be the number of selected positions among the $t$ specified ones. Then $f=3-j$, and $j$ is hypergeometric: $\Pr[j]=\binom3j\binom2{t-j}/\binom5t$. So the mean is $\sum_j\binom3j\binom2{t-j}2^{3-j}/\binom5t$. For $t=2$ it is $\left(\binom22\cdot8+\binom31\binom21\cdot4+\binom32\cdot2\right)/10=(8+24+6)/10=3.8$. For $t=3$ it is $\left(\binom31\binom22\cdot4+\binom32\binom21\cdot2+\binom33\cdot1\right)/10=(12+12+1)/10=2.5$. The rows $t=0$ and $t=5$ are $2^3=8$ and $2^0=1$, and the rows $t=1$ and $t=4$ are the two cases above. $\square$

**Remark C6.6.5.20 (three tables).** If a record of $3\ell$ bits is stored three times, once in a table addressed by each block of $\ell$ bits, a query with $k$ unspecified bits has at most $\lfloor k/3\rfloor$ unspecified bits in some block, by the pigeonhole principle. So it reads at most $2^{\lfloor k/3\rfloor}$ lists of the table of that block. For $\ell=4$ and $k=7$, some block has at most $2$ free bits, and at most $4$ of its $16$ lists are read.

The last family of methods comes from design theory, and it serves queries on pairs of attributes.

**Definition C6.6.5.21 (Steiner triple system).** A Steiner triple system of order $v$ is a set of triples of $\{0,\dots,v-1\}$ such that every pair of distinct objects lies in exactly one triple.

Node: 6.5-def-steiner · Lean: not yet stated

The book uses a triple system on the attributes to store the answers to pair queries. Each triple $\{a,b,c\}$ carries four lists: one for each way to have exactly two of $a,b,c$, and one for having all three. A record goes into at most one list of each triple, and the answer to the pair query $\{a,b\}$ is the union of two lists of the one triple that holds $a$ and $b$.

For $v=7$ take the triples $\{i,i+1,i+5\}$ modulo $7$ for $i=0,\dots,6$, which are $\{0,1,5\},\{1,2,6\},\{2,3,0\},\{3,4,1\},\{4,5,2\},\{5,6,3\},\{6,0,4\}$. The differences of $\{0,1,5\}$ are $\pm1,\pm4,\pm5$, that is $1,6,4,3,5,2$ modulo $7$, each nonzero residue once, so each of the $21$ pairs is in exactly one triple. A record with the attributes $0,1,5$ is stored once, in the all-three list of $\{0,1,5\}$; an index with one list per pair would store it three times. The smallest case is $v=3$, the single triple $\{0,1,2\}$.

Counting pairs gives necessary conditions on the order $v$.

**Theorem C6.6.5.22 (necessary conditions, TAOCP eq. 6.5(17)).** If a Steiner triple system of order $v$ exists, it has $v(v-1)/6$ triples, each object lies in $(v-1)/2$ of them, and $v\bmod6=1$ or $3$.

Node: 6.5-(17) · Lean: not yet stated

The counts are what a storage plan needs: a record with all $v$ attributes is in one list of every triple. The converse, that a system exists for every such $v$, is Kirkman's theorem, which exercise 6.5-10 proves. For $v=7$ there are $7$ triples and each object lies in $3$; for $v=9$ there are $12$ triples and each object lies in $4$. For $v=5$ there is no system, although $(5-1)/2=2$ is an integer, because $5\cdot4/6$ is not.

*Proof.* The proof counts the pairs in two ways. There are $\binom v2$ pairs and each triple covers $3$, so the number of triples is $\binom v2/3=v(v-1)/6$. Fix an object $x$. The other $v-1$ objects are paired with $x$ once each, and each triple through $x$ covers two of them, so $x$ is in $(v-1)/2$ triples. Both numbers are integers. The second makes $v$ odd. The first makes $v(v-1)$ divisible by $3$, so $v\bmod3$ is $0$ or $1$. An odd $v$ with $v\bmod3=0$ has $v\bmod6=3$, and an odd $v$ with $v\bmod3=1$ has $v\bmod6=1$. $\square$

Blocks need not have size three. The $13$ blocks $B_i=\{(b+i)\bmod13: b\in\{0,1,3,9\}\}$ cover every pair of the $13$ objects exactly once. The $12$ differences $(a-a')\bmod13$ of distinct elements of $\{0,1,3,9\}$ are $1,3,9,2,8,6$ and their negatives $12,10,4,11,5,7$, each nonzero residue once. So for the pair $\{x,y\}$ there is exactly one ordered pair $(a,a')$ with $a-a'\equiv x-y$, and the shift $i\equiv x-a$ is then fixed. For $\{5,11\}$: $11-5=6=9-3$, so $i\equiv11-9=2$ and the block is $B_2=\{2,3,5,11\}$. The same difference argument covers all $78$ pairs.

### Algorithms and programs

A query with unspecified bits can also be answered by a tree that splits the file by single bits. The search follows one branch where the query gives the bit and both where it does not.

**Algorithm C6.6.5.23 (basic query in a generalized trie, added by C6).** Input: a generalized binary trie of records of $m$ bits, in which each internal node names the bit position it tests, and each leaf holds a short list of records; a basic query $Q$ of $m$ symbols. Output: the records that match $Q$.

Node: 6.5-alg-generalized-trie · Lean: not yet stated

An internal node splits the file by one bit. A query that specifies that bit follows one branch, a query with $*$ there follows both, and at a leaf the few records are tested in full.

```text
function query(node, Q):
    if node is a leaf:
        for each record R in node.records:
            if R agrees with Q in every position where Q is not '*': report R
        return
    b <- node.bit
    if Q[b] = '0' or Q[b] = '*': query(node.left,  Q)
    if Q[b] = '1' or Q[b] = '*': query(node.right, Q)
```

Take eight records of four bits: $1{:}\,0110$, $2{:}\,1010$, $3{:}\,0011$, $4{:}\,1101$, $5{:}\,0100$, $6{:}\,1111$, $7{:}\,0001$, $8{:}\,1000$. Bit $1$ splits the file $4$ to $4$, so the root tests bit $1$. In the half with bit $1$ equal to $0$ (records $1,3,5,7$), bit $2$ splits $2$ to $2$; in the other half (records $2,4,6,8$), bit $3$ splits $2$ to $2$. The four leaves hold $\{3,7\}$, $\{1,5\}$, $\{4,8\}$, $\{2,6\}$. The query ${*}1{*}1$ runs as follows.

| Node | Test | Query symbol | Action |
|---|---|---|---|
| root | bit 1 | $*$ | both branches |
| left child | bit 2 | $1$ | right branch only |
| leaf $\{1,5\}$ | | | $0110$ and $0100$ fail on bit $4$ |
| right child | bit 3 | $*$ | both branches |
| leaf $\{4,8\}$ | | | $1101$ matches, $1000$ fails |
| leaf $\{2,6\}$ | | | $1010$ fails, $1111$ matches |

The answer is records $4$ and $6$, after $6$ of the $8$ records were tested. The query $0{*}1{*}$ goes left at the root, both ways at the next node, and tests $4$ records to find records $1$ and $3$; the more bits a query specifies on the path, the fewer leaves it reaches.

The invariant is that the records in the subtrie of a node are exactly the records of the file that agree with the tests on the path to the node. If $Q$ has $0$ at the bit of a node, no record of the right subtrie matches, and if $Q$ has $1$, no record of the left subtrie matches, so the skipped subtries hold no answer. Every record that reaches a leaf is tested in full, and each call goes one level down, so the search stops.

A query follows one branch at the nodes whose bit it specifies and two at the others, so the cost depends on how many of the tested bits are specified. For the $m$-d trie, which tests the bits of the $m$ attributes in rotation, the book quotes the result of Flajolet and Puech: when $k$ of the $m$ attributes are unspecified, the mean time of a partial match query is $\Theta(N^{k/m})$.

The Bloom filter has a test of its own, which stops early. It reads the $k$ bits $b_{h_1(K)},\dots,b_{h_k(K)}$ in turn and stops at the first $0$. For an absent key in a table with a fraction $F$ of $1$ bits, it reads $j+1$ bits with probability $F^j(1-F)$ for $j<k-1$, and $k$ bits otherwise. The mean is $1+F+\dots+F^{k-1}=(1-F^k)/(1-F)$, which is less than $2$ in a half full table, so a rejection costs about two probes however large $k$ is.

The methods now have costs that can be set side by side, for queries and for updates.

**Analysis C6.6.5.24 (comparison of the methods, added by C6).** The costs of a query and of an update, for the methods of this chapter.

Node: 6.5-note-compare · Lean: not yet stated

A sequential pass reads all $N$ records for each batch of queries, and an update costs nothing extra. Inverted lists answer an AND of two attributes in at most $p+q-1$ steps (Algorithm C6.6.5.9), and an insertion adds one entry to the list of each attribute of the record. Compound attributes answer every partial match query by one binary search, but an insertion must update $\binom n{\lfloor n/2\rfloor}$ sorted copies (Theorem C6.6.5.3). A balanced k-d tree answers a partial match query with $t$ of $k$ coordinates given in $O(N^{1-t/k})$ steps; an insertion at a leaf is cheap but spoils the balance. Superimposed coding, with the signatures stored by columns, reads the columns of the query code, at most $kq$ of them, and adds false drops at the rate of Theorem C6.6.5.12; an insertion ORs a few codes. Combinatorial hashing reads about $N^{u/m}$ lists when $u$ of $m$ fields are free (Theorem C6.6.5.18) and needs no inverted file, and an insertion writes one list. In the book's example of a disk file, the time of the inverted-list method is mostly the time to seek and read the lists, so a shorter form of the lists saves time as well as space.

For a file of $N=2^{24}$ records with $8$ fields and a query that gives $5$ of them, combinatorial hashing with $3$ bits per field reads $512$ lists, while a sequential pass reads all $16{,}777{,}216$ records. The price shows on the side of updates: for $n=5$ attributes, compound attributes need $\binom52=10$ sorted copies, so each insertion costs $10$ insertions into sorted lists, while inverted lists cost $5$ list insertions and an AND of two lists of lengths $p$ and $q$ at query time.

### The exercises

Exercise 6.5-3 checks the false drop formula on a small table and is a good first step, followed by 6.5-6, the mean cost of a composite address as in Theorem C6.6.5.18, and 6.5-9, which builds a small triple system. Exercises 6.5-1 and 6.5-2 treat compound attributes, and 6.5-1 tests Theorem C6.6.5.3 against a different construction from the proof given here. Exercise 6.5-4 extends Theorem C6.6.5.12 to distinct attributes, 6.5-10 to 6.5-13 build triple and quadruple systems, 6.5-14 and 6.5-15 treat geometric trees and nearest codewords, and 6.5-16 gives codes with no false drops. Exercises 6.5-17 to 6.5-20 treat other hash functions and block designs, and 6.5-20 is a research problem.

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

The results of this file are proved on paper, not in Lean. The finite statements, the bijection of Theorem C6.6.5.16, the counts of Theorem C6.6.5.22 and the product formula of Theorem C6.6.5.18, are the natural candidates for a formal version. The false drop and Bloom filter theorems concern random codes and real approximations, and would first need a finite probability space.

### Notes and history

Superimposed coding was used on edge-notched cards before computers, and C. N. Mooers described it in 1947, several years before hashing was discovered. Kautz and Singleton (1964) gave nonrandom codes with no false drops, and Harrison (1971) applied signatures of letter pairs to text search. Bloom published his filter in 1970. Gustafson's mapping is from his Ph.D. thesis (1969). Combinatorial hashing is due to R. L. Rivest (1971), and Arisawa and Dwyer suggested similar mappings; Rivest also proposed the generalized tries. In 1847 Kirkman showed that a Steiner triple system exists for each $v$ with $v\bmod6=1$ or $3$. Balanced filing schemes based on block designs are due to Abraham, Ghosh and Ray-Chaudhuri (1965).
