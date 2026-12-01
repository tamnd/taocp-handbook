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

**Exercise 2.1-1.** The run from $0$ is $0, 3, 6, 9, 2, 5, 8, 1, 4, 7, 0$, so it visits all ten states, because $\gcd(3, 10) = 1$ and $3k \bmod 10$ takes each value once for $k = 0, \dots, 9$. The run from $5$ is $5, 8, 1, 4, 7, 0, 3, 6, 9, 2, 5$, with the same cycle.

**Exercise 2.1-2.** A step must fix each element of $\Omega$. For $f(n) = n + 1$ we have $f(n) \ne n$ for each $n$, so no $n$ can be in $\Omega$. So $\Omega = \emptyset$, and then no run halts.

**Exercise 2.1-3.** Put $m \ge 0$. By the theorem on two runs in a row, $f^{j+m}(q) = f^m(f^j(q)) = f^m(f^{j'}(q')) = f^{j'+m}(q')$. So the run of $q$ after $j$ steps and the run of $q'$ after $j'$ steps are the same sequence.

**Exercise 2.1-4.** The set of $k$ with $f^k(q) \in \Omega$ is a set of natural numbers, and if it is not empty it has a least element, so the length is unique. If $q \in \Omega$ then $k = 0$ is in the set and it is the least. If the length is $0$ then $f^0(q) = q \in \Omega$.

**Exercise 2.1-5.** Let $Q = \{0, 1\}$, $\Omega = \{0\}$, $f(0) = 1$ and $f(1) = 0$. The state $f^0(0) = 0$ is in $\Omega$ but $f^1(0) = 1$ is not equal to it. The condition $f(q) = q$ for $q \in \Omega$ fails, and the conclusion of the theorem fails.

**Exercise 2.1-6.** The first rule: the machine faults, halts, and the state shows the status fault, as `TAOCP.MIX.State.step` does for `pc ≥ memSize`. The second rule: the counter wraps to $0$ and the program continues from the first cell. The first rule is the one that makes a missing HLT an error that can be seen.

**Exercise 2.1-7.** Take $q \in \Omega$. Then $f(q) = q$, and since $g$ also fixes $\Omega$, $g(f(q)) = g(q) = q$. So $g \circ f$ fixes each element of $\Omega$.

**Exercise 2.1-8.** The states $q_0, q_1, \dots, q_n$ are $n + 1$ states in a set of $n$, so two are equal by the pigeonhole principle, say $q_i = q_j$ with $i < j \le n$. By determinism $q_{i+m} = q_{j+m}$ for all $m$, so the run is periodic from $i$ with a period that divides $j - i$ (it has the period $j - i$). The run repeats a state within the first $n + 1$ states.

**Exercise 2.1-9.** Fetch: $w \leftarrow M[p]$. Decode: $op \leftarrow \lfloor w / 100 \rfloor$ and $a \leftarrow w \bmod 100$. Execute: do the effect of the operation $op$ with the address $a$, then $p \leftarrow p + 1$ unless the instruction jumped.

**Exercise 2.1-10.** Let $\mu$ be the least index with $q_\mu$ on the cycle, and $\lambda$ the period. The states $q_0, \dots, q_{\mu + \lambda - 1}$ are pairwise different: two states with indices below $\mu$ differ because the least index on a cycle is $\mu$, and the states $q_\mu, \dots, q_{\mu+\lambda-1}$ differ because $\lambda$ is the least period. A state with an index below $\mu$ is not equal to a state on the cycle, since then it would be on the cycle. So there are $\mu + \lambda$ different states, and $\mu + \lambda \le n$.

### Section 2.2: A small machine

**Exercise 2.2-1.** LDA 5 is $105$, ADD 12 is $312$, JN 3 is $703$ and HLT is $0$.

**Exercise 2.2-2.** The word $709$ is JN $9$. With $A = -4$ it jumps, so $p \leftarrow 9$. With $A = 0$ it does not jump, and $p \leftarrow p + 1$.

**Exercise 2.2-3.** With $x = -3$ and $y = 2$ the partial products are $-3$ and $-6$, all in the range. The result is $M[14] = -6$ and the time is $14 \cdot 2 + 4 = 32$. The simulation gives the same.

**Exercise 2.2-4.** Put the data in the cells $12$ and $13$ and the code at $0$ to $8$. The words are: cell 0: $112$ (LDA 12), cell 1: $413$ (SUB 13), cell 2: $706$ (JN 6), cell 3: $112$ (LDA 12), cell 4: $507$ (JMP 7), cell 6: $113$ (LDA 13), cell 7: $214$ (STA 14), cell 8: $0$ (HLT). The cell $5$ is not used. The difference $M[12] - M[13]$ is negative when $M[13]$ is larger, and then control goes to the cell $6$. For $M[12] = 4$ and $M[13] = 9$: LDA $2$, SUB $2$, JN taken $1$, LDA $2$, STA $2$, HLT $1$, total $10$. For $M[12] = 9$ and $M[13] = 4$: LDA $2$, SUB $2$, JN not taken $1$, LDA $2$, JMP $1$, STA $2$, HLT $1$, total $11$. Both runs give $M[14] = 9$.

**Exercise 2.2-5.** The cell $11$ holds $0$. Code: cell 0: $112$ (LDA 12), cell 1: $704$ (JN 4), cell 2: $213$ (STA 13), cell 3: $0$ (HLT), cell 4: $111$ (LDA 11), cell 5: $412$ (SUB 12), cell 6: $213$ (STA 13), cell 7: $0$ (HLT). For $M[12] = 5$ the time is $2 + 1 + 2 + 1 = 6$. For $M[12] = -5$ the path is $0, 1, 4, 5, 6, 7$ with the time $2 + 1 + 2 + 2 + 2 + 1 = 10$, and $M[13] = 5$.

**Exercise 2.2-6.** The instructions of T write the cells $13$ and $14$ only: the STA instructions at the cells $3$ and $6$ have the addresses $13$ and $14$. No instruction writes the cell $12$ or the cell $15$. By induction on the steps, those two cells keep their values.

**Exercise 2.2-7.** In each pass the SUB puts $r - 1$ in $A$ and STA stores it in the cell $13$, so the cell $13$ is the value $-1 - k$ after the $k$-th pass. The JZ never jumps, since $r < 0$. In each pass ADD adds $7$ to $M[14]$. After $k$ passes $M[14] = 7k$. The ADD of the pass $k = 143$ gives $A = 7 \cdot 143 = 1001 > 999$. This is the first ADD that leaves the range, since $7 \cdot 142 = 994$. The fault comes in the sixth instruction of the pass $143$, after $142 \cdot 8 + 6 = 1142$ instructions. The value of $r$ at that time is $-143$, so the SUB did not fault before.

**Exercise 2.2-8.** The pass number $k$ makes the partial product $x k$, and it leaves the range at the first $k$ with $|x| k > 999$, that is $k = \lfloor 999 / |x| \rfloor + 1$. The fault occurs in the ADD of the pass $k$ when $k \le y$. The cell $14$ holds $|x| (k - 1)$ in the sign of $x$, the last good partial product. For $x = 600$, $k = 2$: the second pass faults and $M[14] = 600$. For $x = 7$, $k = 143$.

**Exercise 2.2-9.** The program: cell 0: $112$, cell 1: $608$, cell 2: $415$, cell 3: $212$, cell 4: $113$, cell 5: $315$, cell 6: $213$, cell 7: $500$, cell 8: $0$. It is T with the cells $12$ and $13$ exchanged in the roles: $M[12]$ counts down, and $M[13]$ counts up by $M[15] = 1$. The time is $14 n + 4$, which is $74$ for $n = 5$. The simulation gives $74$ and $M[13] = 5$.

**Exercise 2.2-10.** A cell holds at most $999$, and $2^{9} = 512 \le 999 < 1024 = 2^{10}$. So no program can have the value $2^{20}$ in a cell or in $A$: a result outside $[-999, 999]$ is a fault. The largest power of $2$ that fits is $2^{9} = 512$.

**Exercise 2.2-11.** The accumulator has $1999$ values and each of the $16$ cells has $1999$ values. The counter $p$ has $16$ values for a running machine. The number of states is $16 \cdot 1999^{17}$, which is about $2.08 \cdot 10^{57}$. A run that does not repeat a state has at most that many different states, so its length is less than this number. No computer can run so many steps, so the bound says nothing about the practical length of a run.

### Section 2.3: Time and space

**Exercise 2.3-1.** For $M[12] = 9$ and $M[13] = 4$ the run executes the cells $0, 1, 2, 3, 4, 7, 8$, each once, and no other cell. The costs of these cells are $2, 2, 1, 2, 1, 2, 1$, with the sum $11$. This is the time of the solution of Exercise 2.2-4.

**Exercise 2.3-2.** Each step costs $\tau \ge 1$, so $T \ge m$. Each step costs at most $2$, so $T \le 2m$.

**Exercise 2.3-3.** For $y = 4$: $N_0 = N_1 = 5$, $N_2 = \dots = N_7 = 4$, $N_8 = 1$. The time is $2 \cdot 5 + 1 \cdot 5 + 4 \cdot (2 + 2 + 2 + 2 + 2 + 1) + 1 = 10 + 5 + 44 + 1 = 60 = 14 \cdot 4 + 4$.

**Exercise 2.3-4.** The cell $1$ is executed $5$ times. Each is entered from the cell $0$, so $in(1) = 5$. The first four executions leave to the cell $2$, and the last leaves to the cell $8$. So $out(1) = 4 + 1 = 5$, and $in(1) = out(1)$, with the cell $1$ neither the start nor the end.

**Exercise 2.3-5.** A pass costs $4 + 1 + 3 + 4 + 4 + 3 + 4 + 1 = 24$. The end costs $4 + 1 + 1 = 6$. The time is $24 y + 6$.

**Exercise 2.3-6.** The time is $14 y + 4$ and the mean of $y$ on $0, \dots, 9$ is $4.5$. By the linearity of the mean, the mean time is $14 \cdot 4.5 + 4 = 67$. A direct sum of $4, 18, \dots, 130$ divided by $10$ gives $67$.

**Exercise 2.3-7.** Each instruction has $N_a \le 1$. So the time $\sum_a N_a \tau_a \le \sum_a \tau_a$, the sum over all instructions of the program.

**Exercise 2.3-8.** The memory has $16$ cells. The code takes $9$, so at most $7$ cells remain for data.

**Exercise 2.3-9.** For $y = 3$: $0 \to 1$ four times, $1 \to 2$ three times, $1 \to 8$ once, and each of $2 \to 3$, $3 \to 4$, $4 \to 5$, $5 \to 6$, $6 \to 7$ and $7 \to 0$ three times. At the node $0$ the flow in is $3$ from the cell $7$ and $1$ from the start, and the flow out is $4$.

**Exercise 2.3-10.** The $m$ steps are split among $n$ addresses, $\sum_a N_a = m$. If all $N_a$ were less than $m / n$, the sum would be less than $m$. So some $N_a \ge m / n$, and as $N_a$ is an integer, $N_a \ge \lceil m / n \rceil$.

**Exercise 2.3-11.** The states along a run are the values of $A$, $p$ and the memory. A halting run that does not repeat a state visits distinct states, so the number of steps is less than the number $16 \cdot 1999^{17}$ of states. If the run has more steps than this, two of its states are equal, and by determinism the run is periodic from then on, so it cannot halt.
