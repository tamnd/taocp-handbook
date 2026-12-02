---
title: The search problem
follows: "6"
nodes: [6-def-search, 6-def-classes, 6-ex-subset, 6-alg-soundex, 6-note-history]
sources: [Knu98]
reads_with: []
requires: []
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The search problem

### Overview

Before any method of searching can be compared with another, the problem has to be stated. A table holds $N$ records, each with a key, and no two keys are equal; a search takes an argument $K$ and answers with the record whose key is $K$, or reports that there is none. Chapter 6 sorts the methods by four independent properties, observes that searching and sorting can stand in for each other, and gives the Soundex code as an example of searching under a spelling variant. Nothing beyond the logarithm is used, and every later section of C6 takes its terms from here.

### The ideas

A record has many fields, but a search looks only at the key field and carries the rest along. If the record at position $i$ has the key $K_i$, its data lie at a fixed distance from it, so a method that finds $i$ finds the data. That is why every analysis in the chapter counts operations on keys and nothing else.

A search ends in success or in failure, and the two cases cost different amounts, so the chapter always gives both. In a table that changes there is a third event: the search fails and the program then adds the missing record. The two jobs together make one operation, search with insertion, and some methods do both in a single pass.

The methods fall into classes in four ways. A method is internal when the table is in main memory and external when it is on a slower store; static when the table never changes and dynamic when records come and go; by comparison when it uses only the order of the keys and by digits when it looks at parts of the keys; and it works on the actual key or on a transformed key, as hashing does. The sections of the chapter follow the last two divisions.

Searching and sorting compete. To decide $A\subseteq B$ for two sets of keys, a program can search for each key of $A$ in $B$, or sort both sets and run through them once, or put $B$ in a hash table and look up each key of $A$. Which is cheapest depends on the sizes, and Theorem C6.6.3 makes that dependence exact in a model with named constants.

Finally a key need not be the thing stored. The Soundex code maps a surname to a letter and three digits, so that names that sound alike get the same code. The code is a function of the name, the records with one code form a list, and a search for a name becomes a search of that list, which finds the name under a variant spelling.

### Definitions, results and proofs

Everything in the chapter rests on a few words, and the first definition fixes them. The one condition that matters is that the keys differ, because it makes the answer of a search unique.

**Definition C6.6.1 (record, key, argument, table, search).** A record is a unit of stored data with a field called its key. A table (or file) is a set of $N$ records whose keys are distinct. The argument of a search is a value $K$. A successful search returns the record whose key equals $K$. An unsuccessful search establishes that no key of the table equals $K$. A search with insertion is an unsuccessful search that then adds a new record with key $K$ to the table.

Node: 6-def-search · Lean: not yet stated

When the keys of a file repeat, the equal records are treated as a list that hangs from one key, so the definition loses nothing. The word table usually means a small file and the word file a large table, but no result depends on the difference.

One small table shows all three outcomes. It holds the records with keys $17$, $42$ and $5$, in this order of storage. The argument $K=42$ gives a successful search that returns the record at position $2$, and $K=40$ gives an unsuccessful one. If the program inserts $40$, the new table has four records and the next search for $40$ succeeds. A table of the words "stack", "queue" and "deque" with the argument "queue" is the same problem with word keys; only the test of equality changes.

The four ways of dividing the methods are independent, so one method belongs to four classes at once.

**Definition C6.6.2 (the four divisions of the search methods).** A method is *internal* if the whole table lies in the fast memory of the computer, and *external* if the table lies on a slower store and is read in blocks. It is *static* if the table does not change during the searches, and *dynamic* if it takes insertions and deletions. It is a method *by comparison* if its decisions use only the order of the keys, and a method *by digits* if it looks at the parts of a key. It works on the *actual key* or on a *transformed key*, a value computed from the key by an arithmetic rule.

Node: 6-def-classes · Lean: not yet stated

Section 6.1 treats the brute force methods, Section 6.2 the methods by comparison, Section 6.3 the methods by digits and Section 6.4 the methods on a transformed key, and each of them covers the internal and the external case and the static and the dynamic case.

Binary search of a sorted array in memory is internal, static, by comparison and on the actual key. A table of surnames kept in a hash table, with a new surname put in its first free slot, is internal, dynamic and on a transformed key. A book index printed on paper is static, external and by comparison, because the reader uses alphabetic order; it shows that the classes describe a method and its store, not only a program.

Because searching and sorting can stand in for each other, the choice between them is a question with a numerical answer. With two sets of keys, is it worth sorting, or hashing, or is the plain double loop best? A small model decides it.

**Theorem C6.6.3 (three tests of the inclusion $A\subseteq B$ in a cost model).** Let $A$ have $m\ge1$ keys and $B$ have $n\ge1$ keys, and let the three tests have the costs $T_1=mn$ (compare each key of $A$ with the keys of $B$ one by one), $T_2=2(m\lg m+n\lg n)$ (sort both sets, then one pass) and $T_3=12(m+n)$ (build a hash table of $B$, then look up each key of $A$). Then:

- (a) $T_1<T_3$ if and only if $(m-12)(n-12)<144$. In particular $T_1<T_3$ whenever $m\le12$ or $n\le12$.
- (b) For $m=n\ge2$, the least of the three costs is $T_1$ for $n\le16$, $T_2$ for $17\le n\le64$ and $T_3$ for $n\ge65$. At $n=16$ the costs $T_1$ and $T_2$ are equal, and at $n=64$ the costs $T_2$ and $T_3$ are equal.

Node: 6-ex-subset · Lean: not yet stated

The theorem turns the remark that a small problem wants the plain method and a large one the clever method into a statement with limits. The constants $2$ and $12$ are an assumption of the model: a step of sorting costs twice a step of comparing, and a step of hashing twelve times. Other machines have other constants, but the shape of the answer stays, with the plain method below a limit, the sort in a middle range and the hash table above it. The model ignores the size of memory, so it cannot show sorting coming back when $B$ no longer fits.

Part (a) comes from completing a product, since $mn<12(m+n)$ is the same as $(m-12)(n-12)<144$. In part (b) all three costs have the factor $n$, and after division the only comparison that is not linear is the sign of $n-4\lg n$, a function that falls and then rises.

*Proof.* Part (a): $mn<12m+12n$ holds if and only if $mn-12m-12n+144<144$, and the left side is $(m-12)(n-12)$. If $m\le12$ and $n\le12$, the two factors are in $[-11,0]$, so the product is at most $121<144$. If $m\le12$ and $n>12$, the factor $m-12$ is not positive and $n-12$ is positive, so the product is at most $0<144$. The case $n\le12<m$ is the same by symmetry.

Part (b): for $m=n$ the costs are $T_1=n^2$, $T_2=4n\lg n$ and $T_3=24n$. Divide by $n>0$. Then $T_1\le T_2$ if and only if $f(n)=n-4\lg n\le0$. The derivative of $f$ is $1-4/(n\ln2)$, which is negative for $n<4/\ln2\approx5.77$ and positive after it. So $f$ falls and then rises. Also $f(2)=-2<0$ and $f(16)=16-16=0$. Hence $f(n)\le0$ for $2\le n\le16$ and $f(n)>0$ for $n>16$, because $f$ is increasing for $n\ge6$ and $f(16)=0$. Next, $T_2\le T_3$ if and only if $4\lg n\le24$, that is $n\le64$, with equality at $n=64$. Finally $T_1\le T_3$ if and only if $n\le24$. Now collect the cases. For $2\le n\le16$ the costs satisfy $T_1\le T_2$ and $T_1\le T_3$ (since $n\le24$), so $T_1$ is least. For $17\le n\le64$ they satisfy $T_2<T_1$ and $T_2\le T_3$, so $T_2$ is least. For $n\ge65$ they satisfy $T_3<T_2$ and $T_3<T_1$ (since $n>24$), so $T_3$ is least. $\blacksquare$

The two examples probe the edges of the theorem. For $m=13$ and $n=157$ part (a) is nearly tight: $T_1=13\cdot157=2041$ and $T_3=12\cdot170=2040$, so hashing wins by a single unit, and indeed $(1)(145)=145\ge144$. For $m=n=20$ the costs are $T_1=400$, $T_2=2\cdot2\cdot20\lg20\approx345.8$ and $T_3=480$, so the sort is cheapest, as part (b) says for $17\le n\le64$. The table shows the three ranges, with the two ties at $16$ and $64$ and the plain method already beaten at $17$.

| $m=n$ | $T_1$ | $T_2$ | $T_3$ | least |
|---|---|---|---|---|
| 8 | 64 | 96.0 | 192 | $T_1$ |
| 16 | 256 | 256.0 | 384 | $T_1$ and $T_2$ |
| 17 | 289 | 277.9 | 408 | $T_2$ |
| 64 | 4096 | 1536.0 | 1536 | $T_2$ and $T_3$ |
| 65 | 4225 | 1565.8 | 1560 | $T_3$ |
| 1024 | 1048576 | 40960.0 | 24576 | $T_3$ |

### Algorithms and programs

Comparison of keys is not the only way to find a record: a name can be searched through a key computed from it, and the Soundex code computes such a key from the sound of a surname.

**Algorithm C6.6.4 (the Soundex code of a surname).** Input: a surname as a string of letters. Output: a string of one letter and three digits.

Node: 6-alg-soundex · Lean: not yet stated

The code keeps the first letter and replaces each later consonant by the digit of its group of similar sounds. A digit that repeats the digit just before it is dropped, where a vowel breaks a run and the letters H and W do not; the digits are then cut or padded with zeros to three. The groups are $\{B,F,P,V\}\to1$, $\{C,G,J,K,Q,S,X,Z\}\to2$, $\{D,T\}\to3$, $\{L\}\to4$, $\{M,N\}\to5$ and $\{R\}\to6$. The letters A, E, I, O, U and Y have digit $0$, and so do H and W.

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

Take the name "Tymczak". The first letter T has digit $3$, so $\mathit{prev}=3$ and the first letter of the output is T.

| letter | digit $d$ | appended | $\mathit{prev}$ after | out |
|---|---|---|---|---|
| Y | 0 | no | 0 | |
| M | 5 | yes | 5 | 5 |
| C | 2 | yes | 2 | 52 |
| Z | 2 | no, $d=\mathit{prev}$ | 2 | 52 |
| A | 0 | no | 0 | 52 |
| K | 2 | yes, since $\mathit{prev}=0$ | 2 | 522 |

The string $522$ has three digits, so the code is T522. The run shows what $\mathit{prev}$ is for: Z repeats the digit of C and is dropped, but K repeats the digit $2$ after the vowel A has reset $\mathit{prev}$, and is kept.

For correctness, take as invariant that after each letter $\mathit{out}$ holds the digits of the consonant groups met so far, with every run of adjacent equal digits cut to its first digit, where H and W do not end a run and vowels do. It holds before the loop, when $\mathit{out}$ is empty. A letter with $d=0$ is not appended and sets $\mathit{prev}$ to $0$, unless it is H or W, which leave $\mathit{prev}$ as it was. A letter with $d\ne0$ is appended exactly when $d\ne\mathit{prev}$, and it sets $\mathit{prev}$ to $d$. So the invariant holds after the letter. The loop runs over a finite string, so the algorithm stops, and the result has one letter and exactly three digits, since the padding string has three zeros and the cut keeps three characters. The cost is one pass over the $\ell$ letters of the name with a table lookup for each, so $O(\ell)$ steps, and the output has length $4$ for every name.

| name | code | name | code |
|---|---|---|---|
| Tymczak | T522 | Pfister | P236 |
| Ashcraft | A261 | Honeyman | H555 |
| Dijkstra | D236 | Rupert | R163 |
| Robert | R163 | Bachman | B255 |
| Bakman | B255 | Phillips | P412 |
| Filips | F412 | Lee | L000 |

The table holds the cases where the rules decide something. The first letter takes part in the test for repeats: in Pfister the letter F has digit $1$, like the first letter P, so it is dropped and the code is P236. In Ashcraft the letters S and C both have digit $2$ and an H lies between them; the H does not break the run, so the pair gives one digit and the code is A261. The names Rupert and Robert get one code, which is the purpose of the method. Phillips and Filips get the same digits $412$ but two codes, because the first letter is kept as a letter and P differs from F, so a spelling variant at the first letter is not caught.

### The exercises

Chapter 6 opens without exercises. The exercises begin with Section 6.1, in the next part of C6.

### Lean

Nothing in this section is stated in Lean. Theorem C6.6.3 is a family of inequalities in two integer variables, and the Soundex code is a function on strings whose formal version would first have to fix the alphabet and the table of digits.

### Notes and history

The first printed surveys of the search problem date from 1956 to 1959, with longer treatments by Iverson (1962) and Buchholz (1963). Before the stored-program computer, tables of logarithms and of trigonometric functions replaced calculation by searching; once the computer existed, computing such a value each time became cheaper than looking it up. The growth of random-access memory in the 1950s made searching a problem in its own right. The Soundex idea comes from patents of Odell and Russell (1918 and 1922).
