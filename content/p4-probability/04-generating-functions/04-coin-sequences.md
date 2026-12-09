---
title: Waiting for a pattern in coin tosses
sources: [GKP94, MiUp17, SeFl13, Knu97]
reads_with: [GKP94:8.4, MiUp17:2.4, SeFl13:3.2]
requires: [P2.1, P2.6, P2.9, P4.1, P4.2, P4.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Waiting for a pattern in coin tosses

### Statement

A program that reads a stream of random bits can wait for a fixed block of bits, and the question is how long the wait is. Two patterns of the same length $m$ have the same chance, $2^{-m}$, to occur at a given place, yet they can have different waiting times. Waiting for $\mathsf{HT}$ takes $4$ tosses on average and waiting for $\mathsf{HH}$ takes $6$: a miss of $\mathsf{HT}$ that shows $\mathsf H$ keeps the $\mathsf H$ as a start for a new try, but a miss of $\mathsf{HH}$ shows $\mathsf T$ and wastes the whole try. The answer depends on how the pattern overlaps with itself.

**Definition P4.4.80 (the waiting time).** Toss a fair coin without end. Let $A = a_1 a_2 \cdots a_m$ be a word over $\{\mathsf H, \mathsf T\}$. The waiting time $T_A$ is the least $n$ such that the tosses $n - m + 1, \dots, n$ spell $A$.

**Example P4.4.81 (a pattern of two letters).** Let $A = \mathsf{HT}$. The outcome $\mathsf{HT}\cdots$ gives $T_A = 2$, with probability $\frac14$. The outcome $\mathsf{HHHT}\cdots$ gives $T_A = 4$, since the pairs at tosses $1, 2$ and $2, 3$ are $\mathsf{HH}$, which does not match, and the pair at tosses $3, 4$ is $\mathsf{HT}$.

**Example P4.4.82 (three letters).** Let $A = \mathsf{HHT}$. The outcome $\mathsf{THHHT}\cdots$ gives $T_A = 5$. The triples ending at tosses $3$ and $4$ are $\mathsf{THH}$ and $\mathsf{HHH}$, and the triple ending at toss $5$ is $\mathsf{HHT}$.

The overlap of a pattern with itself, or with another pattern, is recorded by a polynomial.

**Definition P4.4.83 (the correlation polynomial).** For words $X = x_1 \cdots x_m$ and $Y = y_1 \cdots y_m$ of the same length, the correlation of $X$ with $Y$ is
$$c_{X,Y}(w) = \sum_{j=0}^{m-1} [x_{j+1} \cdots x_m = y_1 \cdots y_{m-j}] \, w^j.$$
The term $w^j$ is present when the last $m - j$ letters of $X$ are the first $m - j$ letters of $Y$. The autocorrelation of $A$ is $c_A = c_{A,A}$. Its term $w^0$ is always present, since $A$ equals itself.

**Example P4.4.84 (autocorrelations).** For $A = \mathsf{HTH}$, $j = 2$ gives $\mathsf H = \mathsf H$, and $j = 1$ gives $\mathsf{TH} \ne \mathsf{HT}$. So $c_A(w) = 1 + w^2$. For $A = \mathsf{HHHH}$ every shift works, and $c_A(w) = 1 + w + w^2 + w^3$.

**Example P4.4.85 (cross-correlations).** For $A = \mathsf{HTH}$ and $B = \mathsf{HHT}$: $c_{A,B}(w) = w^2$, since only the last letter $\mathsf H$ of $A$ is a prefix of $B$. And $c_{B,A}(w) = w$, since the last two letters $\mathsf{HT}$ of $B$ are the prefix of $A$. The autocorrelation is $c_B(w) = 1$.

The autocorrelation is all that the waiting time needs from the pattern, and it gives the series in closed form.

**Theorem P4.4.86 (the series of the waiting time).** Let $Q_A(z) = \sum_n \Pr(T_A = n) z^n$. Then $T_A$ is finite with probability $1$, and
$$Q_A(z) = \frac{(z/2)^m}{(1 - z) \, c_A(z/2) + (z/2)^m}, \qquad \mathrm{E}[T_A] = 2^m c_A\!\left(\tfrac12\right) = \sum_{j : \, a_{j+1} \cdots a_m = a_1 \cdots a_{m-j}} 2^{m - j}.$$

**Example P4.4.87 (HTH).** $c_A(w) = 1 + w^2$, so $\mathrm{E}[T_A] = 2^3 (1 + \frac14) = 10$. The denominator is $(1 - z)(1 + \frac{z^2}{4}) + \frac{z^3}{8} = 1 - z + \frac{z^2}{4} - \frac{z^3}{8}$, so $Q_A(z) = \frac{z^3}{8 - 8z + 2z^2 - z^3}$. The coefficients $q_n$ obey $8 q_n = 8 q_{n-1} - 2 q_{n-2} + q_{n-3}$ for $n > 3$, and $q_3 = \frac18$. They give $q_4 = \frac18$, $q_5 = \frac3{32}$, $q_6 = \frac5{64}$. Listing all words of length $4$, $5$, $6$ whose first occurrence of $\mathsf{HTH}$ ends at the last letter gives the same three numbers. The mean $10$ also follows from a first-step system, which does not use the theorem. Let $e_0$, $e_1$, $e_2$ be the mean number of tosses still to come when the longest suffix of the tosses that is a prefix of $\mathsf{HTH}$ is the empty word, $\mathsf H$, $\mathsf{HT}$. Then $e_0 = 1 + \frac12 (e_1 + e_0)$, $e_1 = 1 + \frac12 (e_1 + e_2)$ and $e_2 = 1 + \frac12 e_0$. The second equation gives $e_1 = 2 + e_2$, and the first gives $e_0 = 2 + e_1 = 4 + e_2 = 5 + \frac{e_0}{2}$, so $e_0 = 10$.

**Example P4.4.88 (four letters).** The next values show how overlaps raise the mean above $2^m$. For $\mathsf{HHHH}$, $c_A(\frac12) = \frac{15}{8}$ and $\mathrm{E}[T_A] = 30$. For $\mathsf{HHTH}$, $c_A(w) = 1 + w^3$ and the mean is $16 (1 + \frac18) = 18$. For $\mathsf{HHHT}$, $c_A = 1$ and the mean is $16$. For $\mathsf{HHT}$, $c_A = 1$ and the mean is $8$, while $\mathsf{HTH}$ has the mean $10$ and $\mathsf{HHH}$ has $14$.

The examples suggest that the mean always lies between two bounds.

**Corollary P4.4.89 (the range of the mean).** For every pattern of length $m$, $2^m \le \mathrm{E}[T_A] \le 2^{m+1} - 2$. The lower bound holds exactly when $c_A = 1$, and the upper bound exactly for $\mathsf{HH \cdots H}$ and $\mathsf{TT \cdots T}$.

**Example P4.4.90 (the extreme means).** For $m = 4$ the bounds are $16$ and $30$. The pattern $\mathsf{HHHH}$ has $30$ and $\mathsf{HHHT}$ has $16$. The pattern $\mathsf{HTHT}$ has $c_A = 1 + w^2$ and the mean $16 (1 + \frac14) = 20$.

**Example P4.4.91 (a long overlap).** $\mathsf{HHTHH}$ has the overlaps $j = 3$ ($\mathsf{HH}$) and $j = 4$ ($\mathsf H$), so $c_A = 1 + w^3 + w^4$ and the mean is $32 + 4 + 2 = 38$.

When two patterns race, the same correlations decide which comes first.

**Theorem P4.4.92 (two patterns, which comes first).** Let $A$ and $B$ be different words of length $m$. Toss a fair coin until one of them occurs. Let $p_A$ and $p_B = 1 - p_A$ be the probabilities that $A$ is first and that $B$ is first, and let $T$ be the number of tosses. Write $c_{XY} = c_{X,Y}(\frac12)$. Then
$$\frac{p_A}{p_B} = \frac{c_{BB} - c_{BA}}{c_{AA} - c_{AB}}, \qquad \mathrm{E}[T] = 2^m \left( p_A c_{AA} + p_B c_{BA} \right).$$

**Example P4.4.93 (HTH against HHT).** Let $A = \mathsf{HTH}$ and $B = \mathsf{HHT}$. Then $c_{AA} = \frac54$, $c_{AB} = \frac14$, $c_{BA} = \frac12$ and $c_{BB} = 1$. The ratio is $\frac{1 - 1/2}{5/4 - 1/4} = \frac12$, so $p_A = \frac13$ and $p_B = \frac23$. The mean is $8 \left(\frac13 \cdot \frac54 + \frac23 \cdot \frac12\right) = 8 \cdot \frac{3}{4} = 6$. A first-step system on the suffix states gives the same two values, and the exact probabilities summed over the first $300$ tosses come within $10^{-37}$ of them.

**Example P4.4.94 (HHTH against THHT).** Here $c_{AA} = c_{BB} = \frac98$, $c_{AB} = \frac14$ and $c_{BA} = \frac12$. The ratio is $\frac{9/8 - 1/2}{9/8 - 1/4} = \frac{5/8}{7/8} = \frac57$, so $p_A = \frac5{12}$. The mean is $16 \left(\frac5{12} \cdot \frac98 + \frac7{12} \cdot \frac12\right) = 16 \cdot \frac{73}{96} = \frac{73}{6}$.

### Proof

The proofs use one idea: a word of length $\ell$ has the weight $(z/2)^\ell$, and a bijection relates the total weights of two sets of words. The bijection cuts a word at the end of the first occurrence of the pattern, and the overlap of the pattern with itself gives the factor $c_A$.

*Proof of the series theorem.* The proof has four steps: the wait is finite; the series of the words that avoid $A$ is tied to $Q_A$ by a difference; a bijection gives a second relation between the two; algebra then eliminates one of them. Let $P_n = \Pr(T_A > n)$ and $P(z) = \sum_{n \ge 0} P_n z^n$. Split the first $n$ tosses into blocks of $m$ tosses. Each block differs from $A$ with probability $1 - 2^{-m}$, independently, and a word with no occurrence of $A$ has no block equal to $A$. So $P_n \le (1 - 2^{-m})^{\lfloor n/m \rfloor}$. Hence $P_n \to 0$ geometrically, $T_A$ is finite with probability $1$, so $Q_A(1) = 1$, and $P(z)$ converges for $|z| \le 1$.

The first relation is about differences. Since $P_{n-1} - P_n = \Pr(T_A = n)$ for $n \ge 1$ and $P_0 = 1$, it follows that $(1 - z) P(z) = 1 - Q_A(z)$.

The second relation comes from the bijection. Let $w$ be a word of length $n$ with no occurrence of $A$, and let $u = wA$, of length $n + m$. Let $t$ be the end of the first occurrence of $A$ in $u$. Since $w$ has none, $n < t \le n + m$. Write $t = n + m - j$ with $0 \le j \le m - 1$. The occurrence ends $j$ places before the end of $u$, so its last $m - j$ letters are the first $m - j$ letters of the appended $A$. That is, $a_{j+1} \cdots a_m = a_1 \cdots a_{m-j}$, and the term $w^j$ is present in $c_A$. Let $v$ be the first $t$ letters of $u$. Its first occurrence of $A$ ends at its last letter, and $u$ is $v$ followed by the last $j$ letters of $A$. So $w \mapsto (v, j)$.

Conversely let $v$ be a word of length $t$ whose first occurrence of $A$ ends at its last letter, and let $j$ be such that $w^j$ is present in $c_A$. Let $u$ be $v$ followed by $a_{m-j+1} \cdots a_m$. The last $m$ letters of $u$ are $a_{j+1} \cdots a_m$ followed by $a_{m-j+1} \cdots a_m$, that is $a_1 \cdots a_{m-j} a_{m-j+1} \cdots a_m = A$. So $u = wA$ for a word $w$ of length $n = t + j - m$. This $w$ is a prefix of $v$, and it is shorter than $v$ because $j < m$, so $w$ has no occurrence of $A$. The two maps are inverse to each other.

Give each word of length $\ell$ the weight $(z/2)^\ell$. The words $w$ have the total weight $P(z)$, and the words $u = wA$ have the total weight $P(z) (z/2)^m$. The words $v$ have the total weight $Q_A(z)$, since $\Pr(T_A = t)$ is $2^{-t}$ times their number. The extra $j$ letters have the weight $(z/2)^j$. So $P(z) (z/2)^m = Q_A(z) \, c_A(z/2)$.

The last step is algebra. Eliminate $P$: $(1 - z) Q_A c_A (z/2)^{-m} = 1 - Q_A$, and the formula for $Q_A$ follows. For the mean, $\mathrm{E}[T_A] = \sum_{n \ge 0} P_n = P(1)$, and the second relation at $z = 1$ gives $P(1) 2^{-m} = Q_A(1) c_A(\frac12) = c_A(\frac12)$. $\square$

*Proof of the corollary.* The mean is a sum of the powers $2^{m-j}$ over the overlaps $j$, so the bounds count the overlaps. The term $j = 0$ of $2^m c_A(\frac12)$ is $2^m$ and all other terms are positive, so the lower bound holds, with equality exactly when $c_A = 1$. The sum over all $j = 0, \dots, m - 1$ is $2^m + \cdots + 2 = 2^{m+1} - 2$. If every $j$ occurs, then $j = 1$ gives $a_2 = a_1$, $a_3 = a_2$, and so on, so all letters are equal. Conversely a word of equal letters has every $j$. $\square$

*Proof of the two-pattern theorem.* Run the argument of the series theorem twice, appending $A$ and then $B$, and compare at $z = 1$. Let $P_n$ be the probability that the first $n$ tosses contain neither word and $P(z) = \sum P_n z^n$. Let $Q_A(z)$ and $Q_B(z)$ be the series whose coefficients are the probabilities that the first occurrence of either word ends at toss $n$ and that this word is $A$, respectively $B$. The bound on $P_n$ is as before, so $P(1)$ is finite and $p_A + p_B = 1$, where $p_A = Q_A(1)$ and $p_B = Q_B(1)$. Also $(1 - z) P(z) = 1 - Q_A(z) - Q_B(z)$.

Let $w$ have length $n$ and contain neither word. Let $u = wA$ and let the first occurrence of a word $X \in \{A, B\}$ in $u$ end at $t = n + m - j$ with $0 \le j \le m - 1$. The last $m - j$ letters of $X$ are the first $m - j$ letters of $A$, so $w^j$ is present in $c_{X,A}$. As in the one-pattern proof, $w \mapsto (v, j)$ is a bijection onto the pairs with $v$ ending at its first occurrence of $X$ and $w^j$ present in $c_{X,A}$. Hence
$$P(z) (z/2)^m = Q_A(z) \, c_{A,A}(z/2) + Q_B(z) \, c_{B,A}(z/2).$$
The same argument with $u = wB$ gives
$$P(z) (z/2)^m = Q_A(z) \, c_{A,B}(z/2) + Q_B(z) \, c_{B,B}(z/2).$$
At $z = 1$ the right sides are equal: $p_A c_{AA} + p_B c_{BA} = p_A c_{AB} + p_B c_{BB}$. This gives $p_A (c_{AA} - c_{AB}) = p_B (c_{BB} - c_{BA})$, which is the ratio. The factor $c_{AA} - c_{AB}$ is positive, since $c_{AA} \ge 1$ and $c_{AB}$ has no term $w^0$ (because $A \ne B$), so $c_{AB} \le \frac12 + \cdots + 2^{-(m-1)} < 1$. The same holds for $c_{BB} - c_{BA}$. The ratio is therefore well defined. The mean is $\mathrm{E}[T] = P(1) = 2^m (p_A c_{AA} + p_B c_{BA})$. $\square$

The means alone do not decide a race, and the theorem is needed for it. For $\mathsf{HHT}$ and $\mathsf{HTH}$ the means are $8$ and $10$, and $\mathsf{HHT}$ wins with probability $\frac23$. For $\mathsf{HHH}$ and $\mathsf{HHT}$ the means are $14$ and $8$, and each wins with probability $\frac12$: the first occurrence of $\mathsf{HH}$ is followed by $\mathsf H$ or $\mathsf T$ with equal chance. In the formula, $c_{AA} = \frac74$, $c_{AB} = \frac34$, $c_{BA} = 0$ and $c_{BB} = 1$ give the ratio $\frac{1 - 0}{7/4 - 3/4} = 1$.

### Examples

Three more cases show the series for a short pattern, a race that is a tie by symmetry, and a race that is lopsided.

**Example P4.4.95 (the series for HH).** $c_A(w) = 1 + w$, so $Q_A(z) = \frac{z^2/4}{(1 - z)(1 + z/2) + z^2/4} = \frac{z^2}{4 - 2z - z^2}$. The coefficients obey $4 q_n = 2 q_{n-1} + q_{n-2}$, and $q_2 = \frac14$, which gives $q_3 = \frac18$, $q_4 = \frac18$, $q_5 = \frac{3}{32}$. The mean is $6$. The variance is $22$, and the exact probabilities summed over the first $600$ tosses come within $10^{-49}$ of it.

**Example P4.4.96 (a symmetric race).** $\mathsf{THH}$ and $\mathsf{HTT}$ have $c_{AA} = c_{BB} = 1$ and $c_{AB} = c_{BA} = \frac14$, so $p_A = p_B = \frac12$ and the mean number of tosses is $8 (\frac12 + \frac18) = 5$.

**Example P4.4.97 (a lopsided race).** Let $A = \mathsf{HHH}$ and $B = \mathsf{THH}$. The tail of $A$ never matches the head $\mathsf T$ of $B$, so $c_{AB} = 0$. The tails $\mathsf{HH}$ and $\mathsf H$ of $B$ are prefixes of $A$, so $c_{BA} = \frac12 + \frac14 = \frac34$. With $c_{AA} = \frac74$ and $c_{BB} = 1$ the ratio is $\frac{1 - 3/4}{7/4 - 0} = \frac17$, so $p_A = \frac18$. In words, $\mathsf{HHH}$ wins only when the sequence starts with it. The mean is $8 (\frac18 \cdot \frac74 + \frac78 \cdot \frac34) = 7$.

### Exercises

Exercises 1, 2, 4 and 6 apply the series theorem to particular patterns, and Exercises 3, 5 and 8 the race theorem. Exercises 7 and 9 ask for proofs of a bound and of a parity.

1. [10] Find the autocorrelation and the mean waiting time of $\mathsf{HTHTH}$ and of $\mathsf{HHHT}$.
2. [M20] Find the series $Q_A$ for $A = \mathsf{HHT}$, the mean, $\Pr(T_A = 5)$ and $\Pr(T_A = 6)$.
3. [M20] Find the probability that $\mathsf{HTTH}$ comes before $\mathsf{HHTT}$ and the mean number of tosses until one of them comes.
4. [M20] Find the mean waiting time of each of the eight patterns of length $3$.
5. [M22] Let $B$ be the word $A$ with every $\mathsf H$ and $\mathsf T$ exchanged. Prove that $p_A = p_B = \frac12$ in a race between $A$ and $B$, and find the mean number of tosses for $A = \mathsf{HHT}$.
6. [M25] Find the variance of $T_A$ for $A = \mathsf{HT}$ from its series.
7. [M15] Prove that $P_n \le (1 - 2^{-m})^{\lfloor n/m \rfloor}$ for $P_n = \Pr(T_A > n)$.
8. [M25] Find all unordered pairs $\{A, B\}$ of different patterns of length $3$ for which $p_A = \frac12$, and the mean number of tosses for each pair.
9. [M15] Prove that $\mathrm{E}[T_A]$ is an even integer for every pattern $A$.

### Lean

Mathlib has power series, but the project has no definition of the waiting time for a pattern or of the correlation polynomial, so none of the theorems of this section is stated in Lean.

### Notes and history

The odds of a race between two patterns are known as the formula of Conway. The proof by words and weights follows the approach of `GKP94` Section 8.4, with its own notation and examples, and the series follow `SeFl13` Section 3.2.
