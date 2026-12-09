---
title: Solutions to Chapter 1
sources: [Vel19, LLM18]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Solutions to Chapter 1: Logic and quantifiers

### Section 1.1: Statements and connectives

**Exercise 1.1-1.** Each form is T in one row only. The form $P \wedge \neg Q$ is T only in the row with $P$ = T and $Q$ = F. The form $\neg (P \vee Q)$ is T only in the row with $P$ = F and $Q$ = F. In the rows TT, TF, FT, FF the first column is F, T, F, F and the second is F, F, F, T.

**Exercise 1.1-2.** (a) The hypothesis "$3$ is even" is F, so the implication is T. (b) The hypothesis is T and the conclusion "$3$ is odd" is T, so the implication is T. (c) The part $5 < 7$ is T, so the "or" is T. (d) Both sides are F, since $2 + 2 = 4$ and $3 + 3 = 6$, so the "if and only if" is T.

**Exercise 1.1-3.** The converse is "if $n$ is odd, then $n$ is prime and $n > 2$". It is false: $n = 9$ is odd and not prime. The contrapositive is "if $n$ is even, then $n$ is not prime or $n \le 2$". It is true for all $n > 1$, since an even $n$ that is prime is $2$. The denial is "$n$ is prime, $n > 2$ and $n$ is even". It is false for every $n > 1$, since the only even prime is $2$.

**Exercise 1.1-4.** The columns of $(P \to Q) \wedge (Q \to P)$ in the rows TT, TF, FT, FF are T, F, F, T, the same as $P \leftrightarrow Q$. The column of $\neg (P \leftrightarrow Q)$ is F, T, T, F. The form $P \oplus Q$ is $(P \vee Q) \wedge \neg (P \wedge Q)$, and its column is F, T, T, F. The columns agree.

**Exercise 1.1-5.** The four rows have one minterm each: TT gives $P \wedge Q$, TF gives $P \wedge \neg Q$, FT gives $\neg P \wedge Q$ and FF gives $\neg P \wedge \neg Q$. Each of these is T in its own row and F in the other three. So a connective that is T in exactly one row equals the minterm of that row. A connective that is T in several rows is the disjunction of the minterms of those rows. The connective that is F in all rows is $P \wedge \neg P$. Hence all sixteen come from $\neg$, $\wedge$ and $\vee$.

**Exercise 1.1-6.** Everything comes from the fact that the stroke is a negated conjunction. $P \mid P$ is $\neg (P \wedge P)$, which is $\neg P$. Since $P \mid Q = \neg(P \wedge Q)$, the form $(P \mid Q) \mid (P \mid Q)$ is $\neg\neg (P \wedge Q)$, that is $P \wedge Q$. For the disjunction, $P \vee Q \equiv \neg (\neg P \wedge \neg Q) = \neg P \mid \neg Q$, and $\neg P = P \mid P$, so $P \vee Q \equiv (P \mid P) \mid (Q \mid Q)$. At $P$ = T, $Q$ = F this gives $P \mid P$ = F, $Q \mid Q$ = T, and F $\mid$ T = $\neg$(F $\wedge$ T) = T, which is the value of $P \vee Q$.

**Exercise 1.1-7.** The constant $\bot$ turns an implication into a negation. Write $\neg P$ as $P \to \bot$. Write $P \vee Q$ as $(P \to \bot) \to Q$: if $P$ is T, then $P \to \bot$ is F and the whole is T; if $P$ is F, then $P \to \bot$ is T, and the whole has the value of $Q$. Write $P \wedge Q$ as $(P \to (Q \to \bot)) \to \bot$: the inner form $P \to (Q \to \bot)$ is F exactly when $P$ is T and $Q$ is T, so its negation is $P \wedge Q$.

**Exercise 1.1-8.** Let $a$, $b$, $c$ be T when $A$, $B$, $C$ tell the truth. The sentences give $a \leftrightarrow (b \ne c)$, $b \leftrightarrow \neg a$ and $c \leftrightarrow (\neg b \vee a)$. The value of $a$ fixes $b$, and then $c$, so only two cases need checking. If $a$ is F, then $b$ is T, and the third sentence gives $c \leftrightarrow (\mathrm{F} \vee \mathrm{F})$, so $c$ is F. The first sentence needs $a \leftrightarrow (b \ne c)$, that is F $\leftrightarrow$ T, which is F: a contradiction. If $a$ is T, then $b$ is F, and the third sentence gives $c \leftrightarrow (\mathrm{T} \vee \mathrm{T})$, so $c$ is T. The first sentence gives T $\leftrightarrow$ (F $\ne$ T), which is T. So $A$ and $C$ tell the truth and $B$ lies; the two cases cover both values of $a$, so no other assignment fits.

**Exercise 1.1-9.** If $P$ is T, then $(P \to Q) \to P$ has a T conclusion and is T. If $P$ is F, then $P \to Q$ is T, so $(P \to Q) \to P$ is T $\to$ F, which is F. So the form is T exactly when $P$ is T. A plain example: let $P$ be "the program halts" and $Q$ be "the cache is full". The sentence "if (the program halts only when the cache is full), then the program halts" is true exactly when the program halts. For a proof the result says this: to prove $P$, it is enough to prove $(P \to Q) \to P$. With $Q$ a false statement, $P \to Q$ is the same as $\neg P$, so it is enough to assume $\neg P$ and to derive $P$. This is a form of proof by contradiction.

### Section 1.2: Logical equivalence and the laws of logic

**Exercise 1.2-1.** Remove the implication and push the negation inward. $\neg (P \to Q) \equiv \neg (\neg P \vee Q) \equiv \neg\neg P \wedge \neg Q \equiv P \wedge \neg Q$, by the rule for the implication, the second De Morgan law and double negation. Then $\neg (P \wedge \neg Q) \equiv \neg P \vee \neg\neg Q \equiv \neg P \vee Q \equiv P \to Q$, by the first De Morgan law, double negation and the rule for the implication.

**Exercise 1.2-2.** (a) $x < 3$ or $y \ge 2$. (b) $n$ is not prime and $n$ is not a square. (c) $a > 0$ and $a^2 \le 0$.

**Exercise 1.2-3.** The DNF has one conjunction for each T row. The implication $P \to Q$ is T in the rows TT, FT, FF, so its DNF is $(P \wedge Q) \vee (\neg P \wedge Q) \vee (\neg P \wedge \neg Q)$. The form $(P \to Q) \wedge (Q \to P)$ is T in the rows TT and FF, so its DNF is $(P \wedge Q) \vee (\neg P \wedge \neg Q)$.

**Exercise 1.2-4.** Split the table on $P$. If $P$ is F, the hypothesis is an F conjunction and the form is T. If $P$ is T, the hypothesis is T $\wedge$ ($\mathrm{T} \to Q$), which has the value of $Q$, and so the whole is $Q \to Q$, which is T. Without a table: if $P$ and $P \to Q$ hold, then $Q$ holds, since an implication with a true hypothesis and a false conclusion is false.

**Exercise 1.2-5.** Assume the hypothesis is T. For $(P \vee Q) \wedge \neg P \to Q$: $\neg P$ is T so $P$ is F, and $P \vee Q$ is T so $Q$ is T. For $(P \to Q) \wedge \neg Q \to \neg P$: $Q$ is F. If $P$ were T, then $P \to Q$ would be F. So $P$ is F and $\neg P$ is T.

**Exercise 1.2-6.** Both derivations use the De Morgan laws to bring a statement into the form to which the known law applies, and then use them again to come back.

Second De Morgan law from the first: the first law applied to $\neg P$ and $\neg Q$ gives $\neg (\neg P \wedge \neg Q) \equiv \neg\neg P \vee \neg\neg Q \equiv P \vee Q$. Negate both sides and use double negation: $\neg (P \vee Q) \equiv \neg\neg (\neg P \wedge \neg Q) \equiv \neg P \wedge \neg Q$.

First distributive law from the second and from the De Morgan laws: $P \wedge (Q \vee R) \equiv \neg (\neg P \vee \neg (Q \vee R)) \equiv \neg (\neg P \vee (\neg Q \wedge \neg R))$, by the first De Morgan law with double negation and then the second De Morgan law. The second distributive law turns the inside into $(\neg P \vee \neg Q) \wedge (\neg P \vee \neg R)$. The first De Morgan law gives $\neg (\neg P \vee \neg Q) \vee \neg (\neg P \vee \neg R)$, and the second De Morgan law with double negation gives $(P \wedge Q) \vee (P \wedge R)$.

**Exercise 1.2-7.** Rewrite both implications as disjunctions and factor out $Q$: $(P \to Q) \wedge (R \to Q) \equiv (\neg P \vee Q) \wedge (\neg R \vee Q)$. The second distributive law, read from right to left, gives $(\neg P \wedge \neg R) \vee Q$. The second De Morgan law gives $\neg (P \vee R) \vee Q$, which is $(P \vee R) \to Q$. Example: with $P$ equal to "$n > 10$", $R$ equal to "$n < -10$" and $Q$ equal to "$n^2 > 100$", the statements "if $n > 10$ then $n^2 > 100$" and "if $n < -10$ then $n^2 > 100$" together say the same as "if $n > 10$ or $n < -10$, then $n^2 > 100$".

**Exercise 1.2-8.** The form $P \leftrightarrow (Q \leftrightarrow R)$ has the values T, F, F, T, F, T, T, F in the order TTT, TTF, TFT, TFF, FTT, FTF, FFT, FFF. The form $(P \leftrightarrow Q) \leftrightarrow R$ gives T, F, F, T, F, T, T, F in the same order. The columns agree, so $\leftrightarrow$ is associative. The form is T in four of the eight rows, TTT, TFF, FTF and FFT, which are the rows with an odd number of T values.

**Exercise 1.2-9.** Every form built from $P$ and $Q$ with $\wedge$ and $\vee$ alone is T in the row TT and F in the row FF: the variables have this property, and $\wedge$ and $\vee$ keep it, which is proved by induction on the size of the form. So only the rows TF and FT are free, and there are at most four columns. In the order TT, TF, FT, FF the four forms $P \wedge Q$, $P$, $Q$ and $P \vee Q$ have the columns (T,F,F,F), (T,T,F,F), (T,F,T,F) and (T,T,T,F). They are different, so there are exactly four.

### Section 1.3: Predicates and quantifiers

**Exercise 1.3-1.** (a) True: take $y = -x$. (b) False: for each $y$, the value $x = 1 - y$ gives $x + y = 1 \ne 0$. (c) False: $x = 2$ has no integer $y$ with $2y = 1$. (d) True: $x = 1$ gives $1 \cdot y = y$ for all $y$.

**Exercise 1.3-2.** The denial is "there is an even integer $n > 2$ that is not the sum of two primes". In symbols, $\exists n\ (n \text{ even} \wedge n > 2 \wedge \forall p\, \forall q\ (p, q \text{ prime} \to p + q \ne n))$. A counterexample is an even $n > 2$ with no such pair. No one has found one, and it is open whether one exists.

**Exercise 1.3-3.** (a) $\exists k \in \mathbb{Z}\ (n = km)$. (b) The greatest common divisor is a common divisor at least as large as every other: $d > 0 \wedge \exists a\, (m = ad) \wedge \exists b\, (n = bd) \wedge \forall e\ ((e \mid m \wedge e \mid n) \to e \le d)$, with $e$ and $d$ positive integers.

**Exercise 1.3-4.** Both directions work with an arbitrary element. Suppose $\forall x\, (P(x) \wedge Q(x))$. For each $a$, $P(a)$ holds and $Q(a)$ holds. So $\forall x\, P(x)$ and $\forall x\, Q(x)$ hold. Conversely, suppose both hold, and let $a$ be any element. Then $P(a)$ holds and $Q(a)$ holds, so $P(a) \wedge Q(a)$ holds. As $a$ is arbitrary, the left side holds.

**Exercise 1.3-5.** Because $x$ is not free in $R$, the instance of $P(x) \to R$ at an element $a$ is $P(a) \to R$, with the same $R$; both directions rest on this. Suppose $\forall x\, (P(x) \to R)$ and suppose $\exists x\, P(x)$ with witness $a$. Then $P(a) \to R$ holds, and $P(a)$ holds, so $R$ holds. Conversely suppose $(\exists x\, P(x)) \to R$ and let $a$ be any element with $P(a)$. Then $\exists x\, P(x)$ holds, so $R$ holds; hence $P(a) \to R$ holds for every $a$, which is $\forall x\, (P(x) \to R)$. If $x$ is free in $R$ the rule fails. Take $P(x)$ equal to "$x > 5$" and $R$ equal to "$x > 3$" over the integers. On the left, the quantifier $\forall x$ also binds the $x$ of $R$, and for every integer $a$ the statement "$a > 5 \to a > 3$" is true. The right side $(\exists x\, x > 5) \to x > 3$ has the free variable $x$: its hypothesis is T, and the conclusion is F at $x = 0$. So the two sides differ in meaning.

**Exercise 1.3-6.** The empty domain has no counterexample and no witness, so $\forall x\, P(x)$ is T and $\exists x\, P(x)$ is F, whatever $P$ is. Then $\forall x\, (x \ne x)$ is T and $\exists x\, (x = x)$ is F. The denial laws hold: $\neg \forall x\, P$ is F and $\exists x\, \neg P$ is F, so they agree; also $\neg \exists x\, P$ is T and $\forall x\, \neg P$ is T, so they agree.

**Exercise 1.3-7.** $\exists! x\, P(x)$ is $\exists x\, (P(x) \wedge \forall y\, (P(y) \to y = x))$. The first conjunct gives $P(x)$ for some $x$, so $\exists x\, P(x)$ follows. For $\forall x\, \exists! y\, (y = 2x)$ over $\mathbb{N}$: for given $x$ the number $y = 2x$ lies in $\mathbb{N}$ and satisfies the predicate. If $y'$ also satisfies it, then $y' = 2x = y$. So $y$ is unique.

**Exercise 1.3-8.** Each of the four rows of $P$ must have at least one T, and a row has $2^4 - 1 = 15$ such choices, so $\forall x\, \exists y\, P$ holds for $15^4 = 50625$ predicates. For $\exists y\, \forall x\, P$ some column must be full. By inclusion and exclusion over the set of full columns the count is $4 \cdot 2^{12} - 6 \cdot 2^8 + 4 \cdot 2^4 - 1 = 16384 - 1536 + 64 - 1 = 14911$. Listing all $2^{16}$ predicates by computer gives the same two numbers.

**Exercise 1.3-9.** Apply the denial rule to each quantifier of "the sequence has a limit", $\exists L\, \forall \varepsilon > 0\, \exists N\, \forall n \ge N\ (|a_n - L| < \varepsilon)$. The result, "the sequence has no limit", is $\forall L\, \exists \varepsilon > 0\, \forall N\, \exists n \ge N\ (|a_n - L| \ge \varepsilon)$. For $a_n = (-1)^n$ take $\varepsilon = 1$. Given $L$, the numbers $|1 - L|$ and $|-1 - L|$ add to at least $2$, by the triangle inequality, so one of them is at least $1$. If it is $|1 - L|$, then for each $N$ choose an even $n \ge N$, and if it is $|-1 - L|$ choose an odd $n \ge N$. In each case $|a_n - L| \ge 1$.

**Exercise 1.3-10.** The order of the quantifiers is the whole difference between "stops" and "stops within a fixed bound". Let $S(m, n, k)$ say that the algorithm has stopped after at most $k$ steps. The statement is $\forall m \ge 1\, \forall n \ge 1\, \exists k\, S(m, n, k)$. Its denial is $\exists m \ge 1\, \exists n \ge 1\, \forall k\ \neg S(m, n, k)$: for some inputs the algorithm never stops. The bounded statement is $\exists K\, \forall m \ge 1\, \forall n \ge 1\ S(m, n, K)$, which has $\exists K$ in front. It is stronger, and it is false for Algorithm 1.1E: with $m = F_{k+1}$ and $n = F_k$, the Fibonacci numbers, the division step runs $k - 1$ times for $k \ge 2$ (for $k = 5$: $m = 8$, $n = 5$ gives four runs), and so no single $K$ works.
