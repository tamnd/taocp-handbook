---
title: Solutions to Chapter 2
sources: [Knu97]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 2: A model machine and its instruction cycle

### Section 2.1: The state and the step

**Exercise 2.1-1.** The step adds $3$ modulo $10$. From $0$ the run is $0, 3, 6, 9, 2, 5, 8, 1, 4, 7, 0$, which visits all ten states because $\gcd(3, 10) = 1$, so $3k \bmod 10$ takes each value once for $k = 0, \dots, 9$. The run from $5$ is $5, 8, 1, 4, 7, 0, 3, 6, 9, 2, 5$, with the same cycle.

**Exercise 2.1-2.** A step must fix each element of $\Omega$, and $f(n) = n + 1$ fixes nothing, since $f(n) \ne n$ for each $n$. So $\Omega = \emptyset$, and then no run halts.

**Exercise 2.1-3.** Run both states $m$ steps further: $f^{j+m}(q) = f^m(f^j(q)) = f^m(f^{j'}(q')) = f^{j'+m}(q')$ for each $m \ge 0$. So the run of $q$ from step $j$ on and the run of $q'$ from step $j'$ on are the same sequence.

**Exercise 2.1-4.** The set of $k$ with $f^k(q) \in \Omega$ is a set of natural numbers, and if it is not empty it has a least element, so the length is unique. If $q \in \Omega$ then $0$ is in the set and is the least. If the length is $0$ then $f^0(q) = q \in \Omega$.

**Exercise 2.1-5.** A state of $\Omega$ that moves breaks the theorem. Let $Q = \{0, 1\}$, $\Omega = \{0\}$, $f(0) = 1$ and $f(1) = 0$. The state $f^0(0) = 0$ is in $\Omega$ but $f^1(0) = 1$ is not equal to it, and $f(q) = q$ fails for $q \in \Omega$.

**Exercise 2.1-6.** Two rules are natural. The first: the machine faults and halts, and the state shows the fault, as the MIX model of chapter 3 does when the counter leaves the memory. The second: the counter wraps to $0$ and the program continues from the first cell. The first rule makes a missing HLT an error that can be seen.

**Exercise 2.1-7.** Take $q \in \Omega$. Then $f(q) = q$, and since $g$ also fixes $\Omega$, $g(f(q)) = g(q) = q$. So $g \circ f$ fixes each element of $\Omega$.

**Exercise 2.1-8.** The states $q_0, q_1, \dots, q_n$ are $n + 1$ states in a set of $n$, so by the pigeonhole principle two are equal, say $q_i = q_j$ with $i < j \le n$. Determinism gives $q_{i+m} = q_{j+m}$ for all $m \ge 0$, so from the index $i$ on the run repeats with period $j - i$.

**Exercise 2.1-9.** Fetch: $w \leftarrow M[p]$. Decode: $op \leftarrow \lfloor w / 100 \rfloor$ and $a \leftarrow w \bmod 100$. Execute: do the effect of the operation $op$ with the address $a$, then $p \leftarrow p + 1$ unless the instruction jumped.

**Exercise 2.1-10.** Stop the run at its first repetition. Let $j$ be the least index with $q_j = q_i$ for some $i < j$, and put $\mu = i$ and $\lambda = j - i$. By the choice of $j$ the states $q_0, \dots, q_{j-1}$ are pairwise different, so $j \le n$, that is $\mu + \lambda \le n$. It remains to see that $\mu$ and $\lambda$ are the numbers of the exercise. By determinism $q_{m+\lambda} = q_m$ for $m \ge \mu$, so from $q_\mu$ on the run goes round $q_\mu, \dots, q_{j-1}$ and meets no other state. No $q_m$ with $m < \mu$ occurs again, for it would equal some $q_l$ with $\mu \le l \le j-1$, against the distinctness. So $\mu$ is the least index on the cycle. Finally a period $d > 0$ of the cycle has $q_{\mu+d} = q_\mu$, a repetition at the index $\mu + d$, which is at least $j$ because nothing repeats earlier. So $d \ge \lambda$, and $\lambda$ is the least period.

### Section 2.2: A small machine

**Exercise 2.2-1.** An instruction is $100 \cdot op + a$. So LDA 5 is $105$, ADD 12 is $312$, JN 3 is $703$ and HLT is $0$.

**Exercise 2.2-2.** The word $709$ is JN $9$. With $A = -4$ the test $A < 0$ holds and $p \leftarrow 9$. With $A = 0$ it fails, and $p \leftarrow p + 1$.

**Exercise 2.2-3.** The partial products $-3$ and $-6$ stay in the range. The result is $M[14] = -6$ and the time is $14 \cdot 2 + 4 = 32$.

**Exercise 2.2-4.** Branch on the sign of $M[12] - M[13]$. Put the data in the cells $12$ and $13$ and the code at $0$ to $8$. The words are: cell 0: $112$ (LDA 12), cell 1: $413$ (SUB 13), cell 2: $706$ (JN 6), cell 3: $112$ (LDA 12), cell 4: $507$ (JMP 7), cell 6: $113$ (LDA 13), cell 7: $214$ (STA 14), cell 8: $0$ (HLT); the cell $5$ is not used. The difference is negative when $M[13]$ is larger, and then control goes to cell $6$. For $M[12] = 4$ and $M[13] = 9$: LDA $2$, SUB $2$, JN taken $1$, LDA $2$, STA $2$, HLT $1$, total $10$. For $M[12] = 9$ and $M[13] = 4$: LDA $2$, SUB $2$, JN not taken $1$, LDA $2$, JMP $1$, STA $2$, HLT $1$, total $11$. Both runs give $M[14] = 9$.

**Exercise 2.2-5.** Compute $0 - M[12]$ only when $M[12]$ is negative. With cell $11$ holding $0$, the code is: cell 0: $112$ (LDA 12), cell 1: $704$ (JN 4), cell 2: $213$ (STA 13), cell 3: $0$ (HLT), cell 4: $111$ (LDA 11), cell 5: $412$ (SUB 12), cell 6: $213$ (STA 13), cell 7: $0$ (HLT). For $M[12] = 5$ the time is $2 + 1 + 2 + 1 = 6$. For $M[12] = -5$ the path is $0, 1, 4, 5, 6, 7$ with the time $2 + 1 + 2 + 2 + 2 + 1 = 10$, and $M[13] = 5$.

**Exercise 2.2-6.** Only a STA writes memory, and the STA instructions of T, at the cells $3$ and $6$, have the addresses $13$ and $14$. So by induction on the steps the cells $12$ and $15$ keep their values.

**Exercise 2.2-7.** With $y < 0$ the counter runs down forever, so the range stops the run. Write $r$ for $M[13]$ at the start of a pass. In each pass the JZ does not jump, since $r < 0$, the SUB and STA turn $r$ into $r - 1$, and the ADD adds $7$ to $M[14]$. Before pass $k$, $r = -k$ and $M[14] = 7(k-1)$, and the SUB never leaves the range before $k = 999$. The ADD of the pass $k = 143$ gives $A = 7 \cdot 143 = 1001 > 999$, and this is the first ADD that leaves the range, since $7 \cdot 142 = 994$. The fault comes at the sixth instruction of the pass $143$, after $142 \cdot 8 + 6 = 1142$ instructions.

**Exercise 2.2-8.** After $k$ passes the product is $xk$, so the fault comes at the first $k$ with $|x| k > 999$, that is $k = \lfloor 999 / |x| \rfloor + 1$. Since $|xy| > 999$, $k \le y$, and the fault occurs in the ADD of pass $k$. The cell $14$ then holds $x(k - 1)$, the last good partial product. For $x = 600$, $k = 2$: the second pass faults and $M[14] = 600$. For $x = 7$, $k = 143$.

**Exercise 2.2-9.** Count $M[12]$ down and $M[13]$ up, which is T with the roles of the two cells exchanged. The program: cell 0: $112$, cell 1: $608$, cell 2: $415$, cell 3: $212$, cell 4: $113$, cell 5: $315$, cell 6: $213$, cell 7: $500$, cell 8: $0$. Here $M[13]$ starts at $0$ and $M[15] = 1$. The time is $14 n + 4$, which is $74$ for $n = 5$, and $M[13] = 5$ at the end.

**Exercise 2.2-10.** A value of $A$ or of a cell is at most $999$ in size, and $2^{9} = 512 \le 999 < 1024 = 2^{10}$. So $2^{20}$ can be neither in a cell nor in $A$: a result outside $[-999, 999]$ is a fault. The largest power of $2$ that fits is $2^{9} = 512$.

**Exercise 2.2-11.** The state is $A$, sixteen cells and $p$, each over a finite set. The accumulator and each cell have $1999$ values and $p$ has $16$ values for a machine that has not faulted, so there are $16 \cdot 1999^{17} \approx 2.08 \cdot 10^{57}$ states. A run of $m$ steps that does not repeat a state has the pairwise different states $q_0, \dots, q_{m-1}$, none faulted, so $m$ is at most that number. No computer can make so many steps, so the bound says nothing about the practical length of a run.

### Section 2.3: Time and space

**Exercise 2.3-1.** Add the cost of each cell executed. For $M[12] = 9$ and $M[13] = 4$ the run executes the cells $0, 1, 2, 3, 4, 7, 8$ only. Their costs are $2, 2, 1, 2, 1, 2, 1$, with the sum $11$, the time found in Exercise 2.2-4.

**Exercise 2.3-2.** Each step costs at least $1$, so $T \ge m$, and at most $2$, so $T \le 2m$.

**Exercise 2.3-3.** For $y = 4$: $N_0 = N_1 = 5$, $N_2 = \dots = N_7 = 4$, $N_8 = 1$. The time is $2 \cdot 5 + 1 \cdot 5 + 4 \cdot (2 + 2 + 2 + 2 + 2 + 1) + 1 = 10 + 5 + 44 + 1 = 60 = 14 \cdot 4 + 4$.

**Exercise 2.3-4.** The cell $1$ is executed $5$ times, each time entered from the cell $0$, so $in(1) = 5$. The first four executions leave to the cell $2$ and the last to the cell $8$, so $out(1) = 4 + 1 = 5$. Hence $in(1) = out(1)$, which is the flow law for a cell that is neither the start nor the end.

**Exercise 2.3-5.** A pass costs $4 + 1 + 3 + 4 + 4 + 3 + 4 + 1 = 24$ and the end costs $4 + 1 + 1 = 6$, so the time is $24 y + 6$.

**Exercise 2.3-6.** The time is linear in $y$, so its mean is the time at the mean. It is $14 y + 4$, the mean of $y$ on $0, \dots, 9$ is $4.5$, and the mean time is $14 \cdot 4.5 + 4 = 67$. A direct average of $4, 18, \dots, 130$ gives $67$ as well.

**Exercise 2.3-7.** Each instruction has $N_a \le 1$, so $\sum_a N_a \tau_a \le \sum_a \tau_a$, the sum over all instructions of the program.

**Exercise 2.3-8.** The memory has $16$ cells and the code takes $9$, so at most $7$ cells remain for data.

**Exercise 2.3-9.** For $y = 3$ the edges are $0 \to 1$ four times, $1 \to 2$ three times, $1 \to 8$ once, and each of $2 \to 3$, $3 \to 4$, $4 \to 5$, $5 \to 6$, $6 \to 7$ and $7 \to 0$ three times. At the node $0$ the flow in is $3$ from the cell $7$ and $1$ from the start, and the flow out is $4$.

**Exercise 2.3-10.** The $m$ steps are shared among $n$ addresses, $\sum_a N_a = m$. If all $N_a$ were less than $m / n$ the sum would be less than $m$, so some $N_a \ge m / n$, and since $N_a$ is an integer, $N_a \ge \lceil m / n \rceil$.

**Exercise 2.3-11.** Count the states. A halting run of $m$ steps has $q_0, \dots, q_{m-1}$ not halted, so none has faulted and each has $p < 16$; they lie among $16 \cdot 1999^{17}$ states. If $m$ were larger, two would be equal, and by determinism the run would repeat and never halt. So $m \le 16 \cdot 1999^{17}$.
