---
title: Solutions to Chapter 12
sources: [Knu97]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 12: Proofs about MIX programs in Lean

The times below add the times of the instructions, from the table of `Instr.time` and the instruction list of Section 12.3.

### Section 12.1: The MIX model

**Exercise 12.1-1.** `LDA 1000,1` has $c = 8$, so $2$. `ENT1 0` has $c = 49$, so $1$. `CMPA 1000` has $c = 56$, so $2$. `JMP 3004` has $c = 39$, so $1$. `MOVE 1000(3)` has $c = 7$ and $f = 3$, so $1 + 2 \cdot 3 = 7$. `MUL 1000` has $c = 3$, so $10$. `HLT` has $c = 5$ and $f = 2$, so $1$.

**Exercise 12.1-2.** The address is $2000$, the index $4$, $F = 8 \cdot 1 + 5 = 13$, the code $8$. For $b = 64$: $2000 = 31 \cdot 64 + 16$, so the word is plus with the bytes $31, 16, 4, 13, 8$. For $b = 100$: $2000 = 20 \cdot 100 + 0$, so the word is plus with the bytes $20, 0, 4, 13, 8$.

**Exercise 12.1-3.** For $b = 64$ the magnitude is $3 \cdot 64 + 5 = 197$, so the value is $-197$. For $b = 100$ it is $3 \cdot 100 + 5 = 305$, so the value is $-305$.

**Exercise 12.1-4.** The function `run` recurses on its first argument, so the claim `State.run (m + n) s = State.run n (State.run m s)` is proved by induction on `m`, for all `s`. For `m = 0` both sides are `State.run n s`, since `State.run 0 s = s`. For `m + 1`, `run (m + 1 + n) s` equals `run (m + n) s.step` by the equation of `run` (after the rewrite of `m + 1 + n` as `(m + n) + 1`). By the hypothesis for the state `s.step` this is `run n (run m s.step)`, and `run (m + 1) s = run m s.step` by the equation again, so it is `run n (run (m+1) s)`. For the second claim, `run 1 s = run 0 s.step = s.step`.

**Exercise 12.1-5.** `ENT1 0` takes $1$, `LDA 1000,1` takes $2$, `ADD 1001,1` takes $2$, `STA 1002` takes $2$ and `MUL 1003` takes $10$. The sum is $17$.

**Exercise 12.1-6.** A word has a sign and five bytes, so there are $2 \cdot 100^5 = 20000000000$ words. Plus zero and minus zero have the same value, and every other word has its own value, so there are $20000000000 - 1 = 19999999999$ values.

**Exercise 12.1-7.** Follow the step function through the end of the memory. After one step: the instruction `NOP` ($c = 0$) runs with `exec` giving `ok s`. The state `s0` has `pc = 4000` and `time = s.time + 1`, and the status is `running`. So the fields `pc` and `time` change and the others do not. After the second step: `pc = 4000` is not below `memSize`, so the step gives the status `fault .fetch`. The time stays `s.time + 1` and `pc` stays $4000$. Only the status changes in the second step.

### Section 12.2: The triple and its rules

**Exercise 12.2-1.** The time of the sequence is the sum, $3 + 4 = 7$.

**Exercise 12.2-2.** A run of no steps is a witness. Let `s` be ready at `e` with `P s`. Take `n = 0`. Then `State.run 0 s = s` is ready at `e`, its time is `s.time + 0`, its memory agrees with that of `s` by `Mem.Agree.refl`, and `P s` holds. This is `Triple c W P e 0 e P`.

**Exercise 12.2-3.** Run the first piece and then the second, and add the steps. Let `s` be ready at `e` with `P s`. The first triple gives `n1` with `s1 = run n1 s` ready at `y`, `s1.time = s.time + t1`, `Mem.Agree W s.mem s1.mem` and `R s1`. The second triple applied to `s1` gives `n2` with `s2 = run n2 s1` ready at `x`, `s2.time = s1.time + t2`, `Mem.Agree W s1.mem s2.mem` and `Q s2`. By `State.run_add`, `run (n1 + n2) s = run n2 (run n1 s) = s2`. The time of `s2` is `s.time + t1 + t2`, which is `s.time + (t1 + t2)`. By `Mem.Agree.trans` the memories of `s` and `s2` agree outside `W`. So `n1 + n2` witnesses the triple of the sequence.

**Exercise 12.2-4.** The same run serves, read with weaker claims. Let `s` be ready at `e` with `P' s`. The hypothesis `P' ⊆ P` gives `P s`. The triple gives `n` with the final state ready at `x`, the time `s.time + t`, the agreement outside `W` and `Q`. The hypothesis `Q ⊆ Q'` gives `Q'` of the final state. The agreement outside `W` gives the agreement outside `W'`, since `W ⊆ W'` (`Mem.Agree.mono`: a cell outside `W'` is outside `W`). The same `n` is a witness for the new triple.

**Exercise 12.2-5.** The time is $6n + 1$: for $n = 0$ it is $1$, for $n = 1$ it is $7$ and for $n = 4$ it is $25$.

**Exercise 12.2-6.** With an empty write set no cell changes. Let `W = ∅`, and let `Mem.Agree ∅ m m'` and `R m`, that is `m ⟨1001, h⟩ = w`. The agreement with `W = ∅` says that `m' k = m k` for every cell `k`, since each cell is outside the empty set. In particular `m' ⟨1001, h⟩ = m ⟨1001, h⟩ = w`, so `R m'` holds. This is the hypothesis of `Triple.frame` for this `R`, and the rule gives the triple with `R` added to the precondition and the postcondition.

**Exercise 12.2-7.** Each case of the soundness proof quotes the theorem of the rule that the constructor names.

| constructor | theorem |
|---|---|
| `seq` | `Triple.seq` |
| `refl` | `Triple.refl` |
| `conseq` | `Triple.conseq` (with `W ⊆ W`, by `subset_rfl`) |
| `cases` | `Triple.cases` |
| `ex` | `Triple.exists` |
| `instr` | `Triple.instr` |
| `loop` | `Triple.loop` |
| `frame` | `Triple.frame` |

**Exercise 12.2-8.** The body times are $5, 6, 7, 8$ for $k = 0, 1, 2, 3$. The sum is $26$, and the exit adds $1$. The time is $27$.

### Section 12.3: A worked proof

**Exercise 12.3-1.** For $X = (3, 9, 4, 9, 2)$ and $n = 5$ the set of changes is $\{4\}$, so `changes X 5 = 1`. The time is $6 \cdot 5 + 3 \cdot 1 = 33$, and with the HLT it is $34$. A run of the twelve instructions on this table gives the same numbers, with the final rI2 $= 4$ and rA $= 9$.

**Exercise 12.3-2.** For $(5, 4, 3, 2, 1)$ each $k = 1, \dots, 4$ is a change, so the time is $30 + 12 = 42$. For $(1, 2, 3, 4, 5)$ there is no change, so the time is $30$.

**Exercise 12.3-3.** The time is $6n + 3A$, so the question is the range of $A$. The count `changes X n` is a number of $k$ in $1, \dots, n - 1$, so $0 \le A \le n - 1$. The smallest time is $6n$ and the largest is $6n + 3(n-1) = 9n - 3$. The largest time is reached when every $k$ from $1$ to $n - 1$ is a change, which is the case of a strictly decreasing table by Exercise 12.3-4. The smallest time is reached when $X_n$ is a largest word: then no $X_k$ is larger than all later words, since $X_n$ is among them. Conversely, if $A = 0$ then $X_{n-1} \le X_n$, and by induction downward each $X_k$ is at most the maximum of $X_{k+1}, \dots, X_n$, which is $X_n$. For $n = 5$ the two times are $30$ and $42$.

**Exercise 12.3-4.** A change at $k$ needs $X_k > X_{k+1}$, and in a decreasing table that is enough. The change set is a subset of $\{1, \dots, n - 1\}$, so $A \le n - 1$. If $A = n - 1$ then $X_k > \max(X_{k+1}, \dots, X_n)$ for each $k < n$, and in particular $X_k > X_{k+1}$, so the table is strictly decreasing. Conversely, if $X_1 > \dots > X_n$, then $X_k > X_{k+1}$ and $X_{k+1}$ is the maximum of the later words, so $X_k$ is larger than all of them, and every $k < n$ is a change.

**Exercise 12.3-5.** Take $m = 2$ and $n = m + 1 = 3$, the claim `Best X 3 2 3`. (1) $2 < 3$. (2) $3 \le 3$. (3) For each $i$ with $2 < i \le 3$, that is $i = 3$, the value of $X_3$ is at most the value of $X_3$. (4) There is no $i$ with $3 < i \le 3$, so the last condition holds with no case to check.

**Exercise 12.3-6.** By linearity of the mean, add the probabilities of the changes. Let the values be distinct. The word $X_k$ with $k < n$ is a change if it is the largest of the $n - k + 1$ words $X_k, \dots, X_n$. In a random order this has the probability $1/(n - k + 1)$. The mean of $A$ is $\sum_{k=1}^{n-1} 1/(n-k+1) = 1/2 + 1/3 + \dots + 1/n = H_n - 1$. The mean time is $6n + 3(H_n - 1)$. For $n = 5$, $H_5 = 137/60$, so $6 \cdot 5 + 3 \cdot 77/60 = 30 + 77/20 = 677/20 = 33.85$. Running the twelve instructions on all $120$ permutations of $1, \dots, 5$ gives the total mean $677/20$, and the permutations of $1, \dots, n$ give $27/2$, $41/2$, $109/4$ for $n = 2, 3, 4$, the values of the formula.

**Exercise 12.3-7.** With `JG`, the jump goes to $3009$ only if rA is larger than $X_k$, so a tie is now a change. Run on $X = (3, 9, 4, 9, 2)$: setup rI3 $= 4$, rI2 $= 5$, rA $= 2$. At $k = 4$: $2 < 9$, no jump, so rI2 $= 4$, rA $= 9$. At $k = 3$: $9 > 4$, jump. At $k = 2$: $9 > 9$ is false, no jump, so rI2 $= 2$, rA $= 9$. At $k = 1$: $9 > 3$, jump. The result is rI2 $= 2$ and rA $= 9$. The changes are at $k = 4$ and $k = 2$, so $A = 2$ and the time is $30 + 6 = 36$, or $37$ with the HLT.

**Exercise 12.3-8.** For $1 \le k \le n \le 1999$ the number $1000 + k$ is at least $1001$ and at most $2999$, so it is less than $4000$ and it is a cell. It is also less than $3000$, so it is none of the cells $3000$ to $3011$ of the code.
