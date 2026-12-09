---
title: Solutions to Chapter 2
sources: [GKP94, MiUp17]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 2: Conditional probability and independence

### Section 2.1: Conditional probability

**Exercise 2.1-1.** The event "the red die is even" has $18$ outcomes. Of these, $(2, 6)$, $(4, 4)$ and $(6, 2)$ have the sum $8$. So the probability is $\frac{3}{18} = \frac16$. A list of the $36$ outcomes agrees.

**Exercise 2.1-2.** The permutations with $\sigma_1 < \sigma_2$ are $123$, $132$ and $231$. Only $123$ has $\sigma_2 < \sigma_3$. So the probability is $\frac13$.

**Exercise 2.1-3.** The cases are $BB$, $BG$, $GB$, $GG$ with probability $\frac14$ each. "At least one boy" leaves $BB$, $BG$, $GB$, and one of the three is $BB$, so the probability is $\frac13$. "The older is a boy" leaves $BB$ and $BG$, so the probability is $\frac12$. They differ because the first condition also admits $GB$, in which the older child is a girl, and this extra case lowers the share of $BB$.

**Exercise 2.1-4.** The denominator $\Pr(B)$ is fixed, so the rules for $\Pr$ carry over. By the definition, $\Pr(A \cup C \mid B) = \Pr((A \cup C) \cap B) / \Pr(B)$. The set $(A \cup C) \cap B$ is the union of $A \cap B$ and $C \cap B$, and the intersection of these two is $A \cap C \cap B$. The rule for a union of two events gives $\Pr(A \cap B) + \Pr(C \cap B) - \Pr(A \cap C \cap B)$. Divide by $\Pr(B)$ to get the formula. If $A \subseteq A'$, then $A \cap B \subseteq A' \cap B$, so $\Pr(A \cap B) \le \Pr(A' \cap B)$. Divide by $\Pr(B) > 0$.

**Exercise 2.1-5.** Multiply the conditional probabilities of the cards in order. The first card has any suit. The second must avoid its suit: $\frac{39}{51}$. The third must avoid the two suits: $\frac{26}{50}$. The fourth must have the last suit: $\frac{13}{49}$. The product is $\frac{39 \cdot 26 \cdot 13}{51 \cdot 50 \cdot 49} = \frac{2197}{20825} \approx 0.105$. Counting subsets gives $13^4 = 28561$ hands with four different suits out of $\binom{52}{4} = 270725$, and $\frac{28561}{270725} = \frac{2197}{20825}$.

**Exercise 2.1-6.** Let $F$ be "the item has the fault" and $T$ be "the test is positive". The rule of Bayes turns the given $\Pr(T \mid F)$ into $\Pr(F \mid T) = \frac{\frac1{50} \cdot \frac{19}{20}}{\frac1{50} \cdot \frac{19}{20} + \frac{49}{50} \cdot \frac1{10}} = \frac{0.019}{0.117} = \frac{19}{117} \approx 0.162$.

**Exercise 2.1-7.** The inequality $\Pr(A \mid B) > \Pr(A)$ means $\Pr(A \cap B) > \Pr(A) \Pr(B)$, because $\Pr(B) > 0$. The inequality $\Pr(B \mid A) > \Pr(B)$ means $\Pr(A \cap B) > \Pr(A) \Pr(B)$ in the same way, because $\Pr(A) > 0$. The two conditions are the same.

**Exercise 2.1-8.** The leaves of the tree are: coin $F$ and $k$ heads, with probability $\frac12 \cdot 2^{-k}$, and coin $D$ and $k$ heads, with probability $\frac12 \cdot 1$. By the rule of Bayes, $\Pr(F \mid k \text{ heads}) = \frac{2^{-k}}{2^{-k} + 1} = \frac{1}{1 + 2^k}$. For $k = 3$ the value is $\frac19$.

### Section 2.2: Independence

**Exercise 2.2-1.** Pass to complements. By independence, $\Pr(A \cup B) = 1 - \frac23 \cdot \frac34 = \frac12$. The probability of the exclusive union is $\Pr(A) + \Pr(B) - 2 \Pr(A \cap B) = \frac13 + \frac14 - \frac16 = \frac5{12}$.

**Exercise 2.2-2.** Three events can be pairwise independent without being mutually independent. The words with $x_1 = x_2$ are $000$, $001$, $110$, $111$. The words with $x_2 = x_3$ are $000$, $100$, $011$, $111$. The words with $x_1 = x_3$ are $000$, $010$, $101$, $111$. Each event has probability $\frac48 = \frac12$. The pair of the first two events has the words $000$ and $111$, which gives $\frac28 = \frac14$, and the other pairs give the same. All three events together have the words $000$ and $111$, so the probability is $\frac14$ and not $\frac18$.

**Exercise 2.2-3.** If $\Pr(A) = 0$, then $0 \le \Pr(A \cap B) \le \Pr(A) = 0$, so $\Pr(A \cap B) = 0 = \Pr(A) \Pr(B)$. If $\Pr(A) = 1$, then $\Pr(\overline{A}) = 0$, so $\Pr(\overline{A} \cap B) = 0$, and $\Pr(A \cap B) = \Pr(B) - 0 = \Pr(A) \Pr(B)$. An event is independent of itself when $\Pr(A) = \Pr(A)^2$. The roots of $p = p^2$ are $0$ and $1$.

**Exercise 2.2-4.** Distribute the intersection with $C$ over the union, and use the product rule on each piece. Write $p_A$, $p_B$, $p_C$ for the three probabilities. Then $\Pr((A \cup B) \cap C) = \Pr(A \cap C) + \Pr(B \cap C) - \Pr(A \cap B \cap C) = p_C (p_A + p_B - p_A p_B)$. The factor in brackets is $\Pr(A \cup B)$, because $\Pr(A \cap B) = p_A p_B$. So $\Pr((A \cup B) \cap C) = \Pr(A \cup B) \Pr(C)$.

**Exercise 2.2-5.** Each of $\sigma_1 < \sigma_2$ and $\sigma_3 < \sigma_4$ holds for $12$ of the $24$ permutations, and both hold for the $6$ permutations $1234$, $1324$, $1423$, $2314$, $2413$, $3412$. So $\Pr(A \cap B) = \frac14 = \frac12 \cdot \frac12$. The reason is that exchanging $\sigma_1$ with $\sigma_2$, or $\sigma_3$ with $\sigma_4$, permutes the four combinations of the two orders, so all four are equally likely.

**Exercise 2.2-6.** The event "red is $3$" has probability $\frac16$. The joint probability with "sum is $s$" is $\frac1{36}$ for $4 \le s \le 9$, because one blue value fits, and $0$ otherwise. Independence needs $\Pr(\text{sum} = s) \cdot \frac16$ to be the joint probability. For $4 \le s \le 9$ this needs $\Pr(\text{sum} = s) = \frac16$, which holds only for $s = 7$. For the other $s$ the joint probability is $0$ but the product is positive. So $s = 7$ is the only value, as a list over $s = 2, \dots, 12$ confirms.

**Exercise 2.2-7.** By Theorem P4.2.24 the probability that none occurs is at most $e^{-n \cdot (1/n)} = e^{-1}$, so the probability that at least one occurs is at least $1 - e^{-1}$. For $n \ge 2$ the probability that none occurs is $(1 - \frac1n)^n > 0$, so the probability of at least one is less than $1$. For $n = 10$ it is $1 - 0.9^{10} \approx 0.6513$, and $1 - e^{-1} \approx 0.6321$.

**Exercise 2.2-8.** After three heads the coin is $G$ with probability $\frac{\frac12 \cdot \frac{27}{64}}{\frac{35}{128}} = \frac{27}{35}$, where $\Pr(HHH) = \frac12 \cdot \frac18 + \frac12 \cdot \frac{27}{64} = \frac{35}{128}$. The probability of four heads is $\frac12 \cdot \frac1{16} + \frac12 \cdot \frac{81}{256} = \frac{97}{512}$. The ratio $\frac{97/512}{35/128} = \frac{97}{140} \approx 0.693$ is the probability of a fourth head given three heads.

### Section 2.3: Randomized checks

**Exercise 2.3-1.** The check accepts exactly when $Dx = 0$ for $D = AB - C$. The product is $AB = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$, so $D = AB - C = \begin{pmatrix} 0 & 0 \\ 0 & -1 \end{pmatrix}$ and $Dx = (0, -x_2)$. The check accepts when $x_2 = 0$, that is for $x = (0, 0)$ and $x = (1, 0)$. Comparing $A(Bx)$ with $Cx$ for the four vectors gives the same two.

**Exercise 2.3-2.** The error after $k$ vectors is at most $2^{-k}$. Now $2^{-29} \approx 1.86 \cdot 10^{-9}$ is too large and $2^{-30} \approx 9.3 \cdot 10^{-10}$ is below $10^{-9}$. So $k = 30$.

**Exercise 2.3-3.** One wrong entry is enough to reach the bound $\frac12$. Let $A = B = I$ be the identity matrix and let $C = I + E$, where $E$ has the entry $1$ at the place $(1, 1)$ and zeros elsewhere. Then $D = AB - C = -E$ and $Dx = (-x_1, 0, \dots, 0)$. The check accepts exactly when $x_1 = 0$, which holds for $2^{n-1}$ vectors, half of all.

**Exercise 2.3-4.** Choose $j$ with $d_j \ne 0$ and fix all coordinates of $x$ except $x_j$. As $x_j$ runs through $0, 1, \dots, s - 1$, the sum $d \cdot x$ takes $s$ different values, because the values differ by multiples of $d_j \ne 0$. At most one of them is $0$. So for each choice of the other $n - 1$ coordinates, at most one of the $s$ values of $x_j$ gives a zero sum, and the probability is at most $\frac1s$. For $s = 2$ this is Lemma P4.2.35.

**Exercise 2.3-5.** The difference is $f - g = (x - 1)(x - 2)((x - 3) - (x - 4)) = (x - 1)(x - 2)$. The roots in $\{0, \dots, 9\}$ are $1$ and $2$. So the probability is $\frac2{10} = \frac15$, which is below the bound $\frac3{10}$. The bound is not reached because the difference has degree $2$.

**Exercise 2.3-6.** The error after $k$ independent points is at most $\left(\frac3{10}\right)^k$. Now $0.3^{17} \approx 1.29 \cdot 10^{-9}$ is too large and $0.3^{18} \approx 3.87 \cdot 10^{-10}$ is below $10^{-9}$. So $18$ points are needed.

**Exercise 2.3-7.** The sum $x_1 - x_2 + x_3 - x_4$ is $0$ when $x_1 + x_3 = x_2 + x_4$. The sum $x_1 + x_3$ takes the values $0, 1, 2$ in $1, 2, 1$ ways, and the same holds for $x_2 + x_4$. The number of vectors is $1 \cdot 1 + 2 \cdot 2 + 1 \cdot 1 = 6$ of $16$, so the probability is $\frac38$. For $n = 2m$ the sums of the $m$ odd places and of the $m$ even places must be equal. Each sum equals $k$ in $\binom mk$ ways, so the count is $\sum_k \binom mk^2 = \binom{2m}{m}$ by Vandermonde's convolution. The probability is $\binom{2m}{m} / 4^m$. For $m = 2$ it is $\frac6{16}$.

**Exercise 2.3-8.** A polynomial with $d$ roots in $S$ attains the bound. Let $S = \{0, 1, \dots, s - 1\}$ and let $f = \prod_{i=0}^{d-1} (x - i)$ and $g = 0$. Both have degree at most $d$ and $f \ne g$. Since $d \le s$, the numbers $0, \dots, d - 1$ lie in $S$. They are $d$ roots of $f$, so $f(r) = g(r)$ for $d$ values of $r$ in $S$, and the probability is $\frac ds$.

### Section 2.4: Urns and sampling

**Exercise 2.4-1.** The probability is $\frac4{10} \cdot \frac39 = \frac{12}{90} = \frac2{15}$. Counting subsets gives $\binom42 / \binom{10}{2} = \frac6{45} = \frac2{15}$.

**Exercise 2.4-2.** The probability that the first two cards are aces is $\frac4{52} \cdot \frac3{51} = \frac1{221}$. Counting subsets gives $\binom42 / \binom{52}2 = \frac{6}{1326} = \frac1{221}$. By Theorem P4.2.52 the $j$-th card is an ace with probability $\frac4{52} = \frac1{13}$ for each $j$.

**Exercise 2.4-3.** The hand has $2$ of the $4$ aces and $3$ of the $48$ other cards, so the probability is $\binom42 \binom{48}3 / \binom{52}5 = \frac{6 \cdot 17296}{2598960} = \frac{2162}{54145} \approx 0.0399$.

**Exercise 2.4-4.** The probabilities of Theorem P4.2.55 add to $1$ over $k = 0, \dots, m$, since the events "exactly $k$ red balls" are disjoint and cover the space. Multiply by $\binom nm$ to get $\sum_k \binom rk \binom b{m-k} = \binom{r+b}{m}$. For the sum, take $r = 5$, $b = 7$ and $m = 4$. The value is $\binom{12}4 = 495$. Directly, $1 \cdot 35 + 5 \cdot 35 + 10 \cdot 21 + 10 \cdot 7 + 5 \cdot 1 = 495$.

**Exercise 2.4-5.** A sample whose largest label is $t$ consists of $t$ and $m - 1$ labels from $\{1, \dots, t - 1\}$, so $\binom{t-1}{m-1}$ of the $\binom nm$ equally likely samples have it, and the probability is $\binom{t-1}{m-1} / \binom nm$. The largest label is one of $m, \dots, n$, so these probabilities add to $1$, which is the sum formula. For $n = 10$ and $m = 4$ the largest label is at most $8$ exactly when the sample is a subset of $\{1, \dots, 8\}$. There are $\binom84 = 70$ such subsets, so the probability is $\frac{70}{210} = \frac13$. The sum $\frac{1 + 4 + 10 + 20 + 35}{210} = \frac{70}{210}$ agrees.

**Exercise 2.4-6.** The ordered samples with the two given balls $u \ne v$ at the positions $j$ and $j'$ are the sequences of $m - 2$ distinct labels from the other $n - 2$ balls, so there are $(n - 2)^{\underline{m-2}}$ of them. There are $r (r - 1)$ choices of two different red balls for the two positions. The probability is $\frac{r (r - 1) (n - 2)^{\underline{m-2}}}{n^{\underline m}} = \frac{r (r - 1)}{n (n - 1)}$. For $r = 5$ and $n = 8$ the value is $\frac{20}{56} = \frac5{14}$.

**Exercise 2.4-7.** With replacement the probability is $\left(\frac{40}{100}\right)^3 = \frac8{125} = 0.064$. Without replacement it is $\frac{40 \cdot 39 \cdot 38}{100 \cdot 99 \cdot 98} = \frac{494}{8085} \approx 0.0611$. The value without replacement is smaller, and the two are close because the urn is large compared with the sample.

**Exercise 2.4-8.** For two red balls without replacement, urn $A$ gives $\frac34 \cdot \frac23 = \frac12$ and urn $B$ gives $\frac14 \cdot \frac03 = 0$. By the rule of Bayes the probability of $A$ is $\frac{\frac12 \cdot \frac12}{\frac12 \cdot \frac12 + 0} = 1$, because urn $B$ cannot show two red balls. For one red ball, urn $A$ gives $\frac34$ and urn $B$ gives $\frac14$, so the probability of $A$ is $\frac{3/4}{3/4 + 1/4} = \frac34$.
