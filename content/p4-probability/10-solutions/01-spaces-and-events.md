---
title: Solutions to Chapter 1
sources: [GKP94, MiUp17]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 1: Finite probability spaces and events

### Section 1.1: Sample spaces, events and probability

**Exercise 1.1-1.** It is easier to count the odd products. The product is odd only when both numbers are odd, which has $3 \cdot 3 = 9$ outcomes out of $36$. So the product is even with probability $1 - \frac{9}{36} = \frac34$, which is $27$ of the $36$ outcomes.

**Exercise 1.1-2.** Split the two events into the disjoint parts $A \setminus B$, $A \cap B$ and $B \setminus A$. Then $A \mathbin{\triangle} B = (A \setminus B) \cup (B \setminus A)$, and the two parts are disjoint, so $\Pr(A \mathbin{\triangle} B) = \Pr(A \setminus B) + \Pr(B \setminus A)$. Rule 4 of the rules of probability gives $\Pr(A \setminus B) = \Pr(A) - \Pr(A \cap B)$, because $A \cap B \subseteq A$, and the same for $B$. Add the two: $\Pr(A) + \Pr(B) - 2\Pr(A \cap B)$. For the two dice, with $A$ "red is $6$" and $B$ "sum at least $10$", the value is $\frac{6 + 6 - 6}{36} = \frac16$, the $3 + 3 = 6$ outcomes that lie in exactly one event.

**Exercise 1.1-3.** The event $k \ge 5$ is $\{5, 6\}$, with probability $\frac{5 + 6}{21} = \frac{11}{21}$. The multiples of $3$ are $3$ and $6$, with probability $\frac{3 + 6}{21} = \frac{9}{21} = \frac37$.

**Exercise 1.1-4.** Of the $16$ words, exactly $8$ have no $HH$, so the probability is $\frac{8}{16} = \frac12$. For the recurrence, sort the words by their last letter: let $a_n$ count the words of length $n$ without $HH$. A word of length $n \ge 2$ ends in $T$ or in $H$. If it ends in $T$, the first $n - 1$ letters form any word without $HH$, which gives $a_{n-1}$ words. If it ends in $H$, the letter before it must be $T$, and the first $n - 2$ letters form any word without $HH$, which gives $a_{n-2}$ words. So $a_n = a_{n-1} + a_{n-2}$. With $a_0 = 1$ and $a_1 = 2$ the values are $1, 2, 3, 5, 8$, and $a_4 = 8$ agrees with the count.

**Exercise 1.1-5.** Exchanging the entries at the positions $i$ and $j$ turns one event into the other. Let $\tau(\sigma)$ be $\sigma$ with these two entries exchanged. The map $\tau$ is its own inverse, so it is a bijection of $\mathfrak{S}_n$. The entries are distinct, so $\sigma_i < \sigma_j$ holds exactly when $\tau(\sigma)_i > \tau(\sigma)_j$. So $\tau$ maps the event $A$: "$\sigma_i < \sigma_j$" onto the event $B$: "$\sigma_i > \sigma_j$", and $|A| = |B|$. The events are disjoint, and since the entries are distinct they cover the space. So each has $\frac{n!}{2}$ outcomes and probability $\frac12$. For $n = 3$, $i = 1$ and $j = 3$, the permutations with $\sigma_1 < \sigma_3$ are $123$, $132$ and $213$, which is half of the six.

**Exercise 1.1-6.** Subtracting $1$ from each number turns the problem into a count of solutions with an upper limit. Write $x_i = a_i - 1$, so that $0 \le x_i \le 5$ and $x_1 + x_2 + x_3 = 7$. Without the upper limit there are $\binom92 = 36$ solutions. A solution with $x_1 \ge 6$ has $y = x_1 - 6$ and $y + x_2 + x_3 = 1$, which has $3$ solutions. The same holds for $x_2$ and $x_3$, and two of the $x_i$ cannot both be at least $6$. So $36 - 3 \cdot 3 = 27$ solutions remain, and the probability is $\frac{27}{216} = \frac18$.

**Exercise 1.1-7.** In a uniform space $\Pr(A) = |A| / 6$, so $\Pr(A) = \frac12$ means $|A| = 3$. The number of $3$-subsets of a $6$-set is $\binom63 = 20$.

**Exercise 1.1-8.** The events $A_k$ grow, so the sum of the new parts telescopes. Since $A_{k-1} \subseteq A_k$, rule 4 gives $\Pr(A_k) = \Pr(A_{k-1}) + \Pr(A_k \setminus A_{k-1})$. Add the equations for $k = 2, \dots, m$. The terms $\Pr(A_2), \dots, \Pr(A_{m-1})$ occur on both sides, and what is left is $\Pr(A_m) = \Pr(A_1) + \sum_{k=2}^{m} \Pr(A_k \setminus A_{k-1})$. Now let $A_k$ be $\sigma_1 \ge n - k + 1$. Then $A_1$ is $\sigma_1 = n$, and $A_k \setminus A_{k-1}$ is $\sigma_1 = n - k + 1$. Each of these events has $(n-1)!$ permutations, so probability $\frac1n$. So $\Pr(\sigma_1 \ge n - k + 1) = \frac kn$ (for $k = 0$ the event is empty). For $n = 5$ and $k = 2$ the probability that $\sigma_1 \ge 4$ is $\frac25$.

### Section 1.2: Inclusion and exclusion

**Exercise 1.2-1.** Inclusion and exclusion gives the count $40 + 30 + 25 - 12 - 10 - 8 + 5 = 70$, so the probability is $\frac{70}{100} = \frac{7}{10}$.

**Exercise 1.2-2.** The probability of no fixed point is $p_5 = 1 - 1 + \frac12 - \frac16 + \frac1{24} - \frac1{120} = \frac{44}{120} = \frac{11}{30}$. For exactly one fixed point, choose the fixed position in $5$ ways. The other four positions must have no fixed point, which is true for $9$ permutations of the four. So there are $45$ permutations, and the probability is $\frac{45}{120} = \frac38$. Counting the $120$ permutations gives $44$ and $45$.

**Exercise 1.2-3.** Choose the fixed positions first. There are $\binom nk$ ways to choose the set of $k$ fixed positions. The remaining $n - k$ numbers must be arranged with no fixed point, which is true for $(n-k)!\, p_{n-k}$ arrangements. So the probability is $\binom nk (n-k)!\, p_{n-k} / n! = \frac{1}{k!} p_{n-k} = \frac{1}{k!} \sum_{j=0}^{n-k} \frac{(-1)^j}{j!}$. For $n = 4$ and $k = 1$: $p_3 = 1 - 1 + \frac12 - \frac16 = \frac13$, and the probability is $\frac13$. Of the $24$ permutations, $8$ have exactly one fixed point, and $\frac{8}{24} = \frac13$.

**Exercise 1.2-4.** By the corollary on words that use every letter with $r = 6$ and $m = 8$, the count is $6^8 - 6 \cdot 5^8 + 15 \cdot 4^8 - 20 \cdot 3^8 + 15 \cdot 2^8 - 6 \cdot 1^8 = 1679616 - 2343750 + 983040 - 131220 + 3840 - 6 = 191520$. The probability is $\frac{191520}{1679616} = \frac{665}{5832} \approx 0.114$.

**Exercise 1.2-5.** By the union bound, $\Pr(A_1 \cup \cdots \cup A_n) \le \sum_i \Pr(A_i) \le n \cdot \frac{1}{2n} = \frac12$. The event "none occurs" is the complement of the union, so it has probability at least $1 - \frac12 = \frac12$.

**Exercise 1.2-6.** Let $A_i$ be "bit $i$ equals bit $i + 1$" for $i = 1, 2, 3$. Each event has probability $\frac12$, so $S_1 = \frac32$. The event $A_1 \cap A_2$ says that bits $1, 2, 3$ are equal, which has $2$ words out of $8$, so probability $\frac14$. The same holds for $A_2 \cap A_3$. The event $A_1 \cap A_3$ fixes two independent pairs, so it has $4$ words out of $16$, probability $\frac14$. So $S_2 = \frac34$. All three events together need four equal bits, so $S_3 = \frac{2}{16} = \frac18$. The union has probability $\frac32 - \frac34 + \frac18 = \frac78$. Directly, only $0101$ and $1010$ have no two equal adjacent bits, so $14$ of the $16$ words have a pair, and $\frac{14}{16} = \frac78$.

**Exercise 1.2-7.** The inequalities hold outcome by outcome, so bound one outcome and then average. Fix an outcome $\omega$ that lies in exactly $m \ge 1$ of the events. It adds $\binom mj$ to $S_j$. The partial sum $T_k = \sum_{j=1}^{k} (-1)^{j+1} \binom mj$ equals $1 - \sum_{j=0}^{k} (-1)^j \binom mj$. By the alternating partial sums of Theorem P2.6.43, $\sum_{j=0}^{k} (-1)^j \binom mj = (-1)^k \binom{m-1}{k}$. So $T_k = 1 - (-1)^k \binom{m-1}{k}$. For odd $k$ this is $1 + \binom{m-1}{k} \ge 1$, and for even $k$ it is $1 - \binom{m-1}{k} \le 1$, while $\omega$ adds exactly $1$ to the union; an outcome in three events, for instance, has $T_1, T_2, T_3 = 3, 0, 1$. For an outcome in no event, all terms are $0$ and the union has $0$. Multiply by $\Pr(\omega)$ and add over all outcomes: $\sum_{j=1}^{k} (-1)^{j+1} S_j \ge \Pr(\bigcup A_i)$ for odd $k$ and $\le$ for even $k$. A random test agrees: for 2000 families of four uniformly random subsets of a ten-element set with the uniform probability, every truncated sum with $k \le 4$ lay on the side that the parity of $k$ says.

**Exercise 1.2-8.** The terms $\frac{1}{j!}$ decrease to $0$ and the signs alternate, so the sum $\sum_{j \ge 0} \frac{(-1)^j}{j!} = e^{-1}$ lies between two consecutive partial sums, and $|p_n - e^{-1}|$ is less than the distance between them, $\frac{1}{(n+1)!}$. For $n = 8$ the bound is $\frac{1}{9!} = 2.76 \cdot 10^{-6}$, too large. For $n = 9$ it is $\frac1{10!} = 2.76 \cdot 10^{-7} < 10^{-6}$. So the least $n$ is $9$.

### Section 1.3: Product spaces and independent trials

**Exercise 1.3-1.** The eight sequences have the weight $\frac18$, so $\Pr(HHT) = \frac18$.

**Exercise 1.3-2.** $b(5, 2; \frac12) = \binom52 / 2^5 = \frac{10}{32} = \frac5{16}$.

**Exercise 1.3-3.** Adding $(q + p)^n$ and $(q - p)^n$ cancels the odd terms. Expand $(q + p)^n = \sum_k \binom nk p^k q^{n-k}$ and $(q - p)^n = \sum_k \binom nk (-p)^k q^{n-k}$. The terms with even $k$ are equal in the two sums, and the terms with odd $k$ have opposite signs. The sum of the two is twice the sum of the even terms. Since $(q + p)^n = 1$, the probability of an even number of successes is $\frac12 (1 + (q - p)^n)$. For $n = 7$ and $p = \frac14$, $q - p = \frac12$ and the probability is $\frac12 (1 + \frac1{128}) = \frac{129}{256}$. Summing the terms with $k = 0, 2, 4, 6$ gives the same value.

**Exercise 1.3-4.** There are $2^{2n}$ sequences, and $\binom{2n}{n}$ of them have $n$ heads, so the probability is $\binom{2n}{n} / 4^n$. Call it $u_n$. Then $u_{n+1} / u_n = \frac{(2n+2)(2n+1)}{(n+1)^2 \cdot 4} = \frac{2n+1}{2n+2} < 1$, so $u_n$ decreases. For $n = 3$ it is $\frac{20}{64} = \frac5{16}$. The first values for $n = 1, \dots, 5$ are $\frac12, \frac38, \frac5{16}, \frac{35}{128}, \frac{63}{256}$.

**Exercise 1.3-5.** The exact probability of a repeat is $0.4968$ for $n = 12$ and $0.5572$ for $n = 13$, so the least $n$ is $13$. The bound proves a repeat probability of at least $\frac12$ when $n(n-1) \ge 200 \ln 2 \approx 138.6$. This holds for $n = 13$ (as $156$) and fails for $n = 12$ (as $132$), so the bound gives the same $13$.

**Exercise 1.3-6.** The $120$ ordered samples contain each $3$-subset in $3! = 6$ orders, and exactly one of the six orders is increasing. So there are $\binom63 = 20$ increasing samples, and the probability is $\frac{20}{120} = \frac16$.

**Exercise 1.3-7.** In the product of two uniform spaces each outcome has the weight $\frac{1}{|\Omega_1|} \cdot \frac{1}{|\Omega_2|} = \frac{1}{|\Omega_1 \times \Omega_2|}$, which is the uniform weight of the set $\Omega_1 \times \Omega_2$. So the uniform space on the product set is the product of the two uniform spaces. The event $r + b = 7$ is the union of the six rectangles $\{r\} \times \{7 - r\}$, and they are disjoint. It is not a rectangle $A \times B$: if it were, it would contain with $(1, 6)$ and $(2, 5)$ also $(1, 5)$, which has sum $6$.

**Exercise 1.3-8.** The lower bound is $1 - \frac{23 \cdot 22}{730} = \frac{112}{365} \approx 0.3068$. The exact value is $P_{365,23} \approx 0.4927$. The upper bound is $\exp(-\frac{506}{730}) \approx 0.49999$. The upper bound is much closer: its error is about $0.007$, while the error of the lower bound is about $0.186$.

### Section 1.4: Random choices in programs and the input model

**Exercise 1.4-1.** The steps give $\mathsf{abdc}$, then $\mathsf{dbac}$, then $\mathsf{dbac}$. After the step $i = 4$, $j = 3$, the entries in positions $3$ and $4$ are exchanged. After $i = 3$, $j = 1$, the entries in positions $1$ and $3$ are exchanged, which gives $\mathsf d \mathsf b \mathsf a \mathsf c$. The step $i = 2$, $j = 2$ changes nothing.

**Exercise 1.4-2.** The counts are $\mathsf{abc}: 4$, $\mathsf{acb}: 5$, $\mathsf{bac}: 5$, $\mathsf{bca}: 5$, $\mathsf{cab}: 4$, $\mathsf{cba}: 4$, and they add to $27$. For example the identity arrangement comes from the choice sequences $(1,2,3)$, $(1,3,2)$, $(2,1,3)$ and $(3,2,1)$. The probability is $\frac{4}{27} \approx 0.148$, not $\frac16$, and no arrangement could have $\frac16$, since $\frac{27}{6}$ is not an integer.

**Exercise 1.4-3.** There are exactly as many choice sequences as permutations, so it is enough to show that the result determines the choices. The choice $j_i \in \{i, \dots, n\}$ for $i = 1, \dots, n-1$ gives $n (n-1) \cdots 2 = n!$ choice sequences. Step $i = 1$ puts $a[j_1]$ in position $1$. The later steps swap positions $i$ and $j$ with $i \ge 2$ and $j \ge i$, so they never touch position $1$. The first entry of the result is therefore $a[j_1]$, and it determines $j_1$ because the entries are distinct. So two choice sequences with the same result agree in $j_1$, their arrays after step $1$ are equal, and the remaining steps are an ascending shuffle of the positions $2, \dots, n$. By induction on $n$ the rest of the choices are determined. So the map is a bijection onto the $n!$ rearrangements, and the theorem on equal fibres gives uniformity. For $n = 4$ the $24$ choice sequences give $24$ different results.

**Exercise 1.4-4.** For $S = \{1, 5\}$ the factors are: $t = 1$ is selected with probability $\frac25$; $t = 2$ ($m = 1$) is not selected with probability $1 - \frac14 = \frac34$; $t = 3$ is not selected with probability $1 - \frac13 = \frac23$; $t = 4$ is not selected with probability $1 - \frac12 = \frac12$; $t = 5$ is selected with probability $\frac11 = 1$. The product is $\frac25 \cdot \frac34 \cdot \frac23 \cdot \frac12 \cdot 1 = \frac{12}{120} = \frac1{10}$.

**Exercise 1.4-5.** A round ends with an output with probability $\frac68 = \frac34$, and each of the six accepted values has probability $\frac18$ in a round. The probability that the output is the value $v$ is $\sum_{r \ge 1} \bigl(\frac14\bigr)^{r-1} \cdot \frac18 = \frac18 \cdot \frac{1}{1 - 1/4} = \frac16$, for each $v$, so the output is uniform. The number of rounds is $r$ with probability $\bigl(\frac14\bigr)^{r-1} \frac34$, so its mean is $\sum_{r \ge 1} r \bigl(\frac14\bigr)^{r-1} \frac34 = \frac34 \cdot \frac{1}{(1 - 1/4)^2} = \frac43$.

**Exercise 1.4-6.** Every probability that such a program produces is a multiple of $2^{-s}$, and $\frac13$ is not. After the program has made $s$ choices of one bit each, its run is a sequence of bits, and each sequence has the probability $2^{-s}$. The program may stop early or choose its next step from the earlier bits. Pad each stopped run with arbitrary bits to length $s$. Then each result is reached by a set of $c$ bit sequences of length $s$, and its probability is $c / 2^s$ with an integer $c$. If a result had the probability $\frac13$, then $2^s = 3c$, but $3$ does not divide $2^s$. So no such program exists. This is why the rejection method of the previous exercise has no bound on the number of rounds.

**Exercise 1.4-7.** Reversing a permutation turns each inversion into a non-inversion. Let $\rho(\sigma)$ be the reversal $(\sigma_n, \dots, \sigma_1)$. The map $\rho$ is a bijection of $\mathfrak{S}_n$. A pair of positions $i < j$ is an inversion of $\sigma$ when $\sigma_i > \sigma_j$. In $\rho(\sigma)$ the two entries are at the positions $n + 1 - j < n + 1 - i$ in the order $\sigma_j, \sigma_i$, which is an inversion exactly when $\sigma_j > \sigma_i$. So each pair is an inversion of exactly one of $\sigma$ and $\rho(\sigma)$, and $\mathrm{inv}(\sigma) + \mathrm{inv}(\rho(\sigma)) = \binom n2$. Add over all $\sigma$: $2 \sum_\sigma \mathrm{inv}(\sigma) = n! \binom n2$, so the average is $\frac12 \binom n2 = \frac{n(n-1)}{4}$. For $n = 3$ it is $\frac32$, as the list in the section shows.

**Exercise 1.4-8.** An assignment with distinct keys is a sequence $(k_1, \dots, k_n)$ of distinct elements of $\{1, \dots, K\}$, and there are $K (K-1) \cdots (K - n + 1)$ of them. Fix an order $\pi$ of the items, meaning that the item $\pi_1$ has the least key, then $\pi_2$ and so on. An assignment with this order is the same as a choice of the set of $n$ key values, which can then be placed on the items in the only increasing way along $\pi$. So each order has $\binom Kn$ assignments. The count $n! \binom Kn = K (K-1) \cdots (K-n+1)$ agrees. For $n = 3$ and $K = 5$ each of the six orders has $10 = \binom53$ assignments. So the order of the items is uniform among the assignments with distinct keys. Two keys are equal with the probability $1 - \frac{K^{\underline n}}{K^n}$, which is at most $\frac{n(n-1)}{2K}$ by the bound of Section 1.3.
