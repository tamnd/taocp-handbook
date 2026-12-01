---
title: The search problem
follows: "6"
nodes: [6-def-search, 6-def-classes, 6-ex-subset, 6-alg-soundex, 6-note-history]
sources: [Knu98]
reads_with: []
requires: [P4]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The search problem

### Overview

The opening text of Chapter 6 states the problem of the chapter and the words for it. A table holds $N$ records. Each record has a key, and the keys differ. A search takes an argument $K$ and answers with the record whose key is $K$, or says that no such record exists. The text then divides the methods in four ways, shows that searching and sorting can replace each other, describes the Soundex code as a way to search with a spelling error, and gives a short history. The section uses no mathematics beyond the logarithm. Later sections of C6 use the terms defined here without a new definition.

### The ideas

**A search needs only the key.** A record has many fields. A search method looks at the key field and carries the rest along. If the key of the record at position $i$ is $K_i$, the data of the record is at a fixed distance from it, so a method that finds $i$ finds the data. This is why every analysis in the chapter counts operations on keys.

**Two outcomes.** A search ends in success or in failure. The cost of the two cases differs, and the chapter always gives both. A third outcome exists in a dynamic table: the search fails and the program then adds the missing record. The pair of the two jobs is one operation, search with insertion, and some methods do it in one pass.

**Four divisions.** A method is internal when the table is in the main memory and external when it is on a slower store. It is static when the table never changes and dynamic when records come and go. It works by comparison when it uses the order of the keys, and by digits when it looks at the parts of the keys. It uses the actual key or a transformed key, as hashing does. The sections of the chapter follow the last two divisions.

**Search against sort.** To decide $A\subseteq B$ for two sets of keys, a program can search for each key of $A$ in $B$, or sort both sets and run through them once, or put $B$ in a hash table and look up each key of $A$. The best choice depends on the sizes. The first theorem below makes the dependence exact in a model with named constants.

**A transformed key.** The Soundex code maps a surname to a letter and three digits, so that names that sound alike get the same code. A search on the code finds a name under a spelling variant. The code is a function of the name, so the records with one code form a list, and the program searches in that list.

### Definitions, results and proofs

**Definition C6.6.1 (record, key, argument, table, search).** A record is a unit of stored data with a field called its key. A table (or file) is a set of $N$ records whose keys are distinct. The argument of a search is a value $K$. A successful search returns the record whose key equals $K$. An unsuccessful search establishes that no key of the table equals $K$. A search with insertion is an unsuccessful search that then adds a new record with key $K$ to the table.

Node: 6-def-search · Lean: not yet stated

*Explanation.* The condition that the keys differ makes the answer of a search unique. When the keys of a file repeat, the text of the chapter treats the equal records as a list that hangs from one key. The word table usually means a small file and the word file a large table, but no result depends on the difference.

*Example.* A table has the three records with keys $17$, $42$ and $5$, in this order of storage. The argument $K=42$ gives a successful search that returns the record at position $2$. The argument $K=40$ gives an unsuccessful search. If the program inserts $40$, the new table has four records and the next search for $40$ succeeds. A second table, a list of the words "stack", "queue" and "deque" with the argument "queue", has keys that are words. The search is the same problem, and only the test of equality changes.

**Definition C6.6.2 (the four divisions of the search methods).** A method is *internal* if the whole table lies in the fast memory of the computer, and *external* if the table lies on a slower store and is read in blocks. It is *static* if the table does not change during the searches, and *dynamic* if it takes insertions and deletions. It is a method *by comparison* if its decisions use only the order of the keys, and a method *by digits* if it looks at the parts of a key. It works on the *actual key* or on a *transformed key*, a value computed from the key by an arithmetic rule.

Node: 6-def-classes · Lean: not yet stated

*Explanation.* The four pairs are independent of each other, so one method belongs to four classes at once. Section 6.1 treats the brute force methods, Section 6.2 the methods by comparison, Section 6.3 the methods by digits and Section 6.4 the methods on a transformed key. Each of them covers the internal and external case and the static and dynamic case.

*Example.* Binary search of a sorted array in memory is internal, static, by comparison and on the actual key. A table of surnames kept in a hash table, with a new surname inserted at its first free slot, is internal, dynamic and on a transformed key. A second case is a book index printed on paper: it is static and external, and it works by comparison, because the reader uses the alphabetic order.

**Theorem C6.6.3 (three tests of the inclusion $A\subseteq B$ in a cost model).** Let $A$ have $m\ge1$ keys and $B$ have $n\ge1$ keys, and let the three tests have the costs $T_1=mn$ (compare each key of $A$ with the keys of $B$ one by one), $T_2=2(m\lg m+n\lg n)$ (sort both sets, then one pass) and $T_3=12(m+n)$ (build a hash table of $B$, then look up each key of $A$). Then:

- (a) $T_1<T_3$ if and only if $(m-12)(n-12)<144$. In particular $T_1<T_3$ whenever $m\le12$ or $n\le12$.
- (b) For $m=n\ge2$, the least of the three costs is $T_1$ for $n\le16$, $T_2$ for $17\le n\le64$ and $T_3$ for $n\ge65$. At $n=16$ the costs $T_1$ and $T_2$ are equal, and at $n=64$ the costs $T_2$ and $T_3$ are equal.

Node: 6-ex-subset · Lean: not yet stated

*Explanation.* The theorem makes precise the remark that a small problem wants the plain method and a large one wants the clever method. The constants $2$ and $12$ are a model of the writer: they say that one step of sorting costs twice a step of comparing and one step of hashing costs twelve times. Other machines have other constants. The shape of the answer stays: the plain method wins below a limit, the sort wins in a middle range and the hash table wins above it. The model leaves out the size of the memory, so it does not show the return of sorting when $B$ no longer fits in memory.

*Example.* Take $m=13$ and $n=157$. Then $T_1=13\cdot157=2041$ and $T_3=12\cdot170=2040$, so $T_3$ is smaller by one unit, and $(1)(145)=145\ge144$ agrees with part (a). Take $m=20$ and $n=20$: $T_1=400$, $T_2=2\cdot2\cdot20\lg20=345.8$ (to one decimal) and $T_3=480$, so the sort is the least, as part (b) says for $17\le n\le64$.

*Proof.* Part (a): $mn<12m+12n$ holds if and only if $mn-12m-12n+144<144$, and the left side is $(m-12)(n-12)$. If $m\le12$ and $n\le12$, the two factors are in $[-11,0]$, so the product is at most $121<144$. If $m\le12$ and $n>12$, the factor $m-12$ is not positive and $n-12$ is positive, so the product is at most $0<144$. The case $n\le12<m$ is the same by symmetry.

Part (b): for $m=n$ the costs are $T_1=n^2$, $T_2=4n\lg n$ and $T_3=24n$. Divide by $n>0$. Then $T_1\le T_2$ if and only if $f(n)=n-4\lg n\le0$. The derivative of $f$ is $1-4/(n\ln2)$, which is negative for $n<4/\ln2\approx5.77$ and positive after it. So $f$ falls and then rises. Also $f(2)=-2<0$ and $f(16)=16-16=0$. Hence $f(n)\le0$ for $2\le n\le16$ and $f(n)>0$ for $n>16$, because $f$ is increasing for $n\ge6$ and $f(16)=0$. Next, $T_2\le T_3$ if and only if $4\lg n\le24$, that is $n\le64$, with equality at $n=64$. Finally $T_1\le T_3$ if and only if $n\le24$. Now collect the cases. For $2\le n\le16$ we have $T_1\le T_2$ and $T_1\le T_3$ (since $n\le24$), so $T_1$ is least. For $17\le n\le64$ we have $T_2<T_1$ and $T_2\le T_3$, so $T_2$ is least. For $n\ge65$ we have $T_3<T_2$ and $T_3<T_1$ (since $n>24$), so $T_3$ is least. $\blacksquare$

| $m=n$ | $T_1$ | $T_2$ | $T_3$ | least |
|---|---|---|---|---|
| 8 | 64 | 96.0 | 192 | $T_1$ |
| 16 | 256 | 256.0 | 384 | $T_1$ and $T_2$ |
| 17 | 289 | 277.9 | 408 | $T_2$ |
| 64 | 4096 | 1536.0 | 1536 | $T_2$ and $T_3$ |
| 65 | 4225 | 1565.8 | 1560 | $T_3$ |
| 1024 | 1048576 | 40960.0 | 24576 | $T_3$ |

### Algorithms and programs

**Algorithm C6.6.4 (the Soundex code of a surname).** Input: a surname as a string of letters. Output: a string of one letter and three digits.

Node: 6-alg-soundex · Lean: not yet stated

*The idea.* Keep the first letter. Replace each later consonant by the digit of its group of similar sounds. Drop a digit that repeats the digit just before it, where the vowels break a run and the letters H and W do not. Cut or pad the digits to three. The groups are $\{B,F,P,V\}\to1$, $\{C,G,J,K,Q,S,X,Z\}\to2$, $\{D,T\}\to3$, $\{L\}\to4$, $\{M,N\}\to5$ and $\{R\}\to6$. The letters A, E, I, O, U and Y have digit $0$, and so do H and W.

*The steps.*

```text
function soundex(name):
    s <- the letters of name, in upper case
    out <- empty string
    prev <- digit(s[1])                  # digit of the first letter, 0 for a vowel
    for x in s[2..]:
        d <- digit(x)
        if d != 0 and d != prev:
            append d to out
        if x is not H and x is not W:
            prev <- d                    # a vowel sets prev to 0, H and W leave it
    return s[1] followed by the first 3 characters of (out followed by "000")
```

*A worked run.* The name is "Tymczak". The first letter T has digit $3$, so $\mathit{prev}=3$ and the first output letter is T.

| letter | digit $d$ | appended | $\mathit{prev}$ after | out |
|---|---|---|---|---|
| Y | 0 | no | 0 | |
| M | 5 | yes | 5 | 5 |
| C | 2 | yes | 2 | 52 |
| Z | 2 | no, $d=\mathit{prev}$ | 2 | 52 |
| A | 0 | no | 0 | 52 |
| K | 2 | yes, since $\mathit{prev}=0$ | 2 | 522 |

The string $522$ has three digits, so the code is T522. The run shows the two uses of $\mathit{prev}$: the letter Z repeats the digit of C and is dropped, and the letter K repeats the digit $2$ but follows the vowel A, so it is kept.

*Correctness.* The invariant after each letter is that $\mathit{out}$ holds the digits of the consonant groups met so far, with every run of adjacent equal digits cut to its first digit, where H and W do not end a run and vowels do. It holds before the loop with $\mathit{out}$ empty. A letter with $d=0$ is not appended and sets $\mathit{prev}$ to $0$, unless it is H or W, which leave $\mathit{prev}$ as it was. A letter with $d\ne0$ is appended exactly when $d\ne\mathit{prev}$, and it sets $\mathit{prev}$ to $d$. So the invariant holds after the letter. The loop runs over a finite string, so the algorithm stops. The result has one letter and exactly three digits, since the padding string has three zeros and the cut keeps three characters.

*Cost.* One pass over the $\ell$ letters of the name with a table lookup for each letter, so $O(\ell)$ steps. The output has length $4$ for every name.

| name | code | name | code |
|---|---|---|---|
| Tymczak | T522 | Pfister | P236 |
| Ashcraft | A261 | Honeyman | H555 |
| Dijkstra | D236 | Rupert | R163 |
| Robert | R163 | Bachman | B255 |
| Bakman | B255 | Rogers | R262 |
| Rodgers | R326 | Lee | L000 |

The first letter counts in the test of repeated digits: in Pfister the letter F has digit $1$ like the first letter P, so it is dropped, and the code is P236. In Ashcraft the letters S and C both have the digit $2$ and an H lies between them. The H does not break the run, so the pair gives one digit and the code is A261. The names Rupert and Robert get one code, and Rogers and Rodgers get two, because the D of Rodgers has digit $3$ and comes before the G, so the digit $3$ is kept in the code.

### The exercises

Chapter 6 opens without exercises. The exercises of Section 6.1 start in the next part of C6.

### Lean

The Soundex function and the inequalities of the theorem are not stated in Lean yet.

### Notes and history

The text records that the first printed surveys of the search problem date from 1956 to 1959, with longer treatments by Iverson (1962) and Buchholz (1963). Before the stored-program computer, tables of logarithms and of trigonometric functions replaced calculation by searching. Once the computer existed, it became cheaper to compute such a value each time than to look it up. The growth of random-access memory in the 1950s made searching a problem in itself. The Soundex idea comes from patents of Odell and Russell (1918 and 1922). The remark that an a-b rule need not have $a+b=100$ is in Section 6.1.
