---
title: A worked proof
sources: [Knu97]
reads_with: []
requires: [P7.9, P7.10, P7.12]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## A worked proof

### Statement

The rules of section 2 are worth only what they prove, so this section puts them to work on a whole program, with the exact time. The file `TAOCP/MIX/Logic/Example.lean` has the proof. The program is not a listing of the book, and it is in the namespace `TAOCP.MIX.MaxExample`. The order here is the order of the file: the program, what it is to do, the loop invariant, the proof of each piece, and the final theorem.

**Definition P7.12.46 (the program).** The program finds the largest of the words $X_1, \dots, X_n$ in the cells $1001$ to $1000 + n$. On entry rI1 holds $n$ with $1 \le n < 2000$. The code is in the cells $3000$ to $3011$. At the end rA holds the largest value and rI2 holds its place. The program scans from $X_n$ down to $X_1$.

| cell | instruction | time |
|---|---|---|
| 3000 | `ENT3 0,1` | 1 |
| 3001 | `ENT2 0,1` | 1 |
| 3002 | `LDA 1000,1` | 2 |
| 3003 | `DEC3 1` | 1 |
| 3004 | `J3Z 3011` | 1 |
| 3005 | `CMPA 1000,3` | 2 |
| 3006 | `JGE 3009` | 1 |
| 3007 | `ENT2 0,3` | 1 |
| 3008 | `LDA 1000,3` | 2 |
| 3009 | `DEC3 1` | 1 |
| 3010 | `JMP 3004` | 1 |
| 3011 | `HLT` | 1 |

The registers are: rI3 is the place $k$ that the scan reads next, rI2 is the place of the largest word so far, and rA is that word. The first four instructions copy $n$ to rI3 and rI2, load $X_n$, and lower rI3 to $n - 1$.

Two runs show the two ways through the loop: a word that is not larger than the maximum so far, and a word that is.

**Example P7.12.47.** Let $n = 3$ and $X = (7, 2, 9)$. The setup gives rI3 $= 2$, rI2 $= 3$, rA $= 9$. At $3004$ the register rI3 is not zero, so the loop goes on. The comparison of rA $= 9$ with $X_2 = 2$ gives `greater`, so `JGE` jumps to $3009$. The register rI3 becomes $1$, and `JMP` returns to $3004$. The comparison of $9$ with $X_1 = 7$ again jumps. The register rI3 becomes $0$. At $3004$ the jump `J3Z` is taken to $3011$. The result is rA $= 9$ and rI2 $= 3$.

**Example P7.12.48.** Let $n = 3$ and $X = (7, 9, 2)$. The setup gives rI3 $= 2$, rI2 $= 3$, rA $= 2$. The comparison of $2$ with $X_2 = 9$ gives `less`, so `JGE` does not jump. The instructions at $3007$ and $3008$ set rI2 $= 2$ and rA $= 9$. The next comparison of $9$ with $X_1 = 7$ jumps. The result is rA $= 9$ and rI2 $= 2$.

Before the proof, the claim must be said exactly: what largest means when words tie, and what the count $A$ of changes is.

**Definition P7.12.49 (the specification).** In the file, the following are defined (all in `TAOCP.MIX.MaxExample`). `Data n X m` says that for $1 \le k \le n$ the word in the cell $1000 + k$ of the memory `m` is `X k`. `Best X n k j` says that `j` is the last place of the largest of `X (k+1)`, ..., `X n`, that is, $k < j \le n$, every `X i` with $k < i \le n$ has a value at most that of `X j`, and every `X i` with $j < i \le n$ has a value below it. `Change X n k` says that `X k` is larger than each of `X (k+1)`, ..., `X n`. The number `changes X n` is the number of $k$ with $1 \le k < n$ for which `Change X n k` holds. `Pre n X s` says that $1 \le n < 2000$, that rI1 has the value $n$, and that `Data n X s.mem`. `Post n X s` says that there is a `j` with `Best X n 0 j`, with rI2 equal to `j`, rA equal to `X j`, and the data unchanged.

With ties, `Best` asks for the last place of the largest word and `Change` for a strictly larger word, so a word equal to the maximum is not a change.

**Example P7.12.50.** For $X = (3, 9, 4, 9, 2)$ and $n = 5$: `Best X 5 4 5` holds since `X 5 = 2` is the largest of $X_5$ alone. `Best X 5 3 4` holds with `X 4 = 9`. `Best X 5 0 4` holds too, since $X_4 = 9$ is the last place of the largest $9$ in the whole table. The set of $k$ with `Change` is $\{4\}$: $X_4 = 9 > 2$, but $X_3 = 4$ is not larger than $9$, $X_2 = 9$ is not larger than $9$, and $X_1 = 3$ is not. So `changes X 5 = 1`.

**Example P7.12.51.** For $X = (5, 4, 3, 2, 1)$ every $k$ from $1$ to $4$ is a change, so `changes X 5 = 4`. For $X = (1, 2, 3, 4, 5)$ there is no change, so `changes X 5 = 0`.

The loop rule needs an assertion for the head of the loop. When $k$ rounds are left, the words $X_{k+1},\dots,X_n$ have been scanned, and the registers must say which of them is the largest, so the assertion is about the words above $k$.

**Definition P7.12.52 (the loop invariant).** The assertion `Inv n X k` holds of a state `s` when there is a `j` with `Best X n k j`, rI3 equal to `k`, rI2 equal to `j`, rA equal to `X j`, and `Data n X s.mem`. It is the assertion at the head of the loop, the cell $3004$, when $k$ rounds are left. The file writes `Inv n X k s = ∃ j, Best X n k j ∧ Regs n X k j (X j) s`.

**Example P7.12.53.** After the setup with $n = 5$ and $X = (3, 9, 4, 9, 2)$ the state has rI3 $= 4$, rI2 $= 5$, rA $= X_5 = 2$. This is `Inv 5 X 4` with `j = 5`, since `Best X 5 4 5` holds.

**Example P7.12.54.** After one round, at $k = 3$, rI3 $= 3$, rI2 $= 4$, rA $= 9$, which is `Inv 5 X 3` with `j = 4`. At $k = 0$ the invariant says that rA is the largest, and rI2 is its last place. This is the postcondition.

The proof splits the program at the loop: the setup, one round, and the exit are proved separately and then combined by the loop rule.

**Theorem P7.12.55 (the proof pieces).** The file proves the following triples, with the program `code` and the write set `∅`.

1. `init`: from $3000$ to $3004$ in time $5$, from the precondition (rI1 $= m + 1$, the data, $m + 1 < 2000$) to `Inv (m+1) X m`.
2. `body`: for every `k`, from `Inv n X (k+1)` at $3004$ back to `Inv n X k` at $3004$, in time `6 + 3 * (if Change X n (k + 1) then 1 else 0)`.
3. `exit`: from `Inv n X 0` at $3004$ to `Post n X` at $3011$, in time $1$.
4. `maxSpec`: from `Pre n X` at $3000$ to `Post n X` at $3011$, in time `6 * n + 3 * changes X n`.

Each piece is a short run of instructions, so its triple is a sequence of one-instruction triples, and only the body has two cases. The invariant makes the pieces fit: `init` establishes it, `body` preserves it, and `exit` turns it into the postcondition.

*Proof.* Each piece is a sequence of the one-instruction triples (`t3000`, `t3001`, and so on in the file), glued by `Triple.seq`.

Step 1, `init`. The four instructions at $3000$ to $3003$ take $1 + 1 + 2 + 1 = 5$ units. After them rI3 $= m$, rI2 $= m + 1$ and rA $= X_{m+1}$. The fact `best_init`, `Best X (m+1) m (m+1)`, says that $X_{m+1}$ alone is the largest of the words $X_{m+1}$. Its four parts are: $m < m + 1$, $m + 1 \le m + 1$, every `X i` with $m < i \le m+1$ is at most `X (m+1)`, and no `i` lies above $m + 1$ and at most $m + 1$.

Step 2, `body`, first case. Take `j` with `Best X n (k+1) j` and rI3 $= k + 1$, rI2 $= j$, rA $= X_j$. The instruction `J3Z` does not jump because $k + 1 \ne 0$ (time $1$). `CMPA 1000,3` compares $X_j$ with $X_{k+1}$ (time $2$). Suppose there is no change: `Change X n (k+1)` is false. By `best_keep`, `Best X n k j` holds and $X_{k+1}$ is at most $X_j$ in value. So the comparison does not give `less`, `JGE` jumps to $3009$ (time $1$), `DEC3 1` gives rI3 $= k$ (time $1$), and `JMP 3004` returns (time $1$). The time is $1 + 2 + 1 + 1 + 1 = 6$, and the state satisfies `Inv n X k` with the same `j`.

Step 3, `body`, second case. Suppose there is a change: `Change X n (k+1)` is true. By `best_change`, `Best X n k (k+1)` holds and $X_j < X_{k+1}$ in value. The comparison gives `less`, so `JGE` does not jump. The instructions at $3007$ and $3008$ take $1 + 2$ units and give rI2 $= k + 1$ and rA $= X_{k+1}$. Then `DEC3` and `JMP` take $2$. The time is $1 + 2 + 1 + 1 + 2 + 1 + 1 = 9 = 6 + 3$, and the state satisfies `Inv n X k` with `j = k + 1`.

Step 4, `exit`. From `Inv n X 0` with `j`, rI3 is $0$, so `J3Z` jumps to $3011$ in time $1$. The state satisfies `Post`, with `Best X n 0 j`.

Step 5, `maxSpec`. Write $n = m + 1$. The rule `Triple.loop` with the family `Inv n X`, the body and the exit gives the triple from `Inv n X m` at $3004$ to `Post` at $3011$ in time `(∑ k ∈ range m, tb k) + 1`, with `tb k = 6 + 3 * (if Change X n (k+1) then 1 else 0)`. The lemma `sum_body` says that the sum is $6m + 3\,\mathrm{changes}\,X\,n$. The sequence with `init` gives the time $5 + 6m + 3A + 1 = 6(m + 1) + 3A = 6n + 3A$. $\blacksquare$

The formula can be checked on the tables above.

**Example P7.12.56.** For $X = (3, 9, 4, 9, 2)$ and $n = 5$ the formula gives $6 \cdot 5 + 3 \cdot 1 = 33$. A run by hand agrees: the setup takes $5$, four rounds of $6$ give $24$, one change adds $3$, and the exit takes $1$, in total $5 + 24 + 3 + 1 = 33$.

**Example P7.12.57.** For $X = (5, 4, 3, 2, 1)$ the formula gives $6 \cdot 5 + 3 \cdot 4 = 42$, and for $X = (1, 2, 3, 4, 5)$ it gives $30$. These are the extremes: every round is a change, or none is.

The time of `maxSpec` stops at the arrival at $3011$, but the machine still executes the HLT.

**Theorem P7.12.58 (the halting form, `maxHalts`).** Let `s` be ready at $3000$ with `Pre n X s`. Then there is `N` such that `State.run N s` has the status `halted`, its time is `s.time + (6 * n + 3 * changes X n + 1)`, and `Post n X` holds of it.

*Proof.* The rule `Triple.halts`, with the HLT at the exit $3011$, turns the triple of `maxSpec` into the statement about the halted state. The HLT takes $1$ unit in the model, so the time is one more than in `maxSpec`. $\blacksquare$

**Example P7.12.59.** For the first table above, the machine halts at the time $34$, the time $33$ of `maxSpec` plus the HLT.

### Examples

The proof of `body` shows which tools a proof of this kind uses. It uses `Triple.exists` to fix the `j`, `Triple.hyp` to put the facts that do not depend on the state into the context, and `Triple.seq` for each instruction. The two cases of a change are split by `by_cases` on `Change X n (k+1)`. In each case, `time_eq` turns the sum of the times into the number of the statement, with `simp [hc]`.

Changing one instruction shows how much a proof depends on the program. If `JGE` at $3006$ is replaced by `JG` (jump if rA is greater), a tie also changes the maximum, and rI2 holds the first place of the largest word. The count of changes becomes the number of $k$ with $X_k$ at least as large as each later word. For $X = (3, 9, 4, 9, 2)$ this number is $2$ ($k = 4$ and $k = 2$), so the time would be $36$. The project does not prove the new program, and a proof would need a changed invariant.

### Exercises

Exercises 1, 2, 5 and 7 evaluate the formula, the invariant and the `JG` variant on small tables. Exercises 3, 4 and 6 study the count $A$: its range, its extremes and its mean. Exercise 8 checks a fact about addresses that the proof uses without comment.

1. [10] Give `changes X n` and the time of the program for $X = (3, 9, 4, 9, 2)$, and the time with the HLT.
2. [10] Give the time for the strictly decreasing table $(5, 4, 3, 2, 1)$ and for the increasing table $(1, 2, 3, 4, 5)$.
3. [15] Give the largest and the smallest possible time for a table of $n$ words, as functions of $n$. Say which tables reach them.
4. [M20] Prove that `changes X n` is at most $n - 1$, and that the equality holds exactly when the values satisfy $X_1 > X_2 > \dots > X_n$.
5. [15] Check the four parts of `Best X (m+1) m (m+1)` for $m = 2$.
6. [M25] Let the values of $X$ be a permutation of $1, \dots, n$, all orders equally likely. Give the mean time of the program, and give its value for $n = 5$.
7. [20] The program with `JG` in place of `JGE` is run on $X = (3, 9, 4, 9, 2)$. Give the final rI2, rA and the time, by hand.
8. [15] Show that for $1 \le n < 2000$ every cell $1000 + k$ with $1 \le k \le n$ is a memory cell, and that none of these cells is one of the cells $3000$ to $3011$ of the code.

### Lean

The file `TAOCP/MIX/Logic/Example.lean` has no `sorry`. It proves the main theorem `TAOCP.MIX.MaxExample.maxSpec` and the halting form `TAOCP.MIX.MaxExample.maxHalts`, the three pieces of the proof, and the lemmas for the invariant and for the sum of the body times. The specification and the code are definitions of the file, with one definition for each instruction; the same definition serves for `DEC3 1` at both $3003$ and $3009$. The statement of the main theorem in the source is

```lean
theorem maxSpec (n : ℕ) (X : ℕ → Word b) :
    Triple code ∅ (Pre n X) 3000 (6 * n + 3 * changes X n) 3011 (Post n X)
```

with the variables `b`, `[NeZero b]` and `[ByteSize b]` of the section. The proof is parametric in the byte size, so it holds for $b = 64$, $b = 100$ and every byte size between. The count in `changes` has the same meaning as the number $A$ of the text.

### Notes and history

The program is not a program of the book. The shape of the proof follows the method that Floyd and Knuth use for flow charts, and it is the analysis of TAOCP Section 1.3.2 made formal: the frequency of each instruction is read off from the loop rule, and the time is the sum. The book proves the running time of its maximum program by Kirchhoff's law. The Lean proof gets the same count from the induction of the loop rule, and the lemma `sum_body` is the Lean form of the count of the changes.
