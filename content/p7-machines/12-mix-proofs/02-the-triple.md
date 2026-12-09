---
title: The triple and its rules
sources: [Knu97]
reads_with: []
requires: [P7.9, P7.10, P7.12]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The triple and its rules

### Statement

A proof about a MIX program has to say more than a proof about a while program: where the code starts and ends, how long it takes, and which cells it may change. The logic of the project, in `TAOCP/MIX/Logic/Hoare.lean`, differs from the logic of chapter 9 in exactly these three ways: its program is machine code with an entry and an exit address, and its triple gives the exact time and names the cells that the code may write.

A triple speaks about a piece of code that sits in memory, so that must be said first.

**Definition P7.12.17 (code and loaded code).** A piece of code is a list of pairs of an address and an instruction: `abbrev Code := List (ℕ × Instr)`. The code `c` is *loaded* in the memory `m`, written `c.Loaded m` (`Code.Loaded c m`), when each pair `(p, ins)` of `c` has `p < memSize` and the cell `p` of `m` decodes to `ins`. A state is *ready* at `e` for the code `c`, written `State.Ready c e s`, when the status is `running`, the program counter is `e` and the code is loaded.

**Example P7.12.18.** The code `[(3000, ins1), (3001, ins2)]` is loaded in a memory whose cell $3000$ is the word of `ins1` and whose cell $3001$ is the word of `ins2`. The code is not loaded in a memory where the cell $3001$ holds another word, even if all other cells agree.

**Example P7.12.19.** A state with `pc = 3000`, status `running` and the code of the example loaded is ready at $3000$. The same state is not ready at $3001$, since the counter is wrong. A halted state is not ready at any address.

A triple must also promise that the code leaves some of memory alone, or no fact about the data could survive it. The promise is stated by comparing two memories.

**Definition P7.12.20 (agreement outside a set).** For a set `W` of addresses, `Mem.Agree W m m'` says that `m' k = m k` for every cell `k` whose address is not in `W`. The set `W` is the *write set* of a triple.

**Example P7.12.21.** With `W = {1003}`, the memories `m` and `m'` agree outside `W` when they differ at most in the cell $1003$. With `W = ∅` they agree outside `W` exactly when they are equal.

**Example P7.12.22.** The relation `Mem.Agree W` is reflexive, transitive and monotone in `W`. The project proves the three facts as `Mem.Agree.refl`, `Mem.Agree.trans` and `Mem.Agree.mono`.

**Definition P7.12.23 (the triple).** In the project, `Triple c W P e t x Q` is the statement: for every state `s` ready at `e` for `c` with `P s`, there is a number `n` of steps such that `State.run n s` is ready at `x` for `c`, its time is `s.time + t`, its memory agrees with the memory of `s` outside `W`, and `Q (State.run n s)` holds. Here `P` and `Q` are properties of states, `e` and `x` are addresses, `t` is a natural number, and `W` is a set of addresses.

The triple is a statement about a run from `e` to an arrival at `x`, and it says that the run does not fault, since the final state is `running` and ready. The time `t` is a *number*, not a function of the state. A time that depends on the data is stated with a ghost variable, so that for each value of the data there is a triple with its own number.

**Example P7.12.24.** The triple `Triple c ∅ P 3004 1 3011 Q` says: from every ready state at $3004$ with `P`, the machine reaches $3011$ after exactly one unit of time and with `Q`, and the memory is the same. This is the exit of the loop of section 3.

**Example P7.12.25.** The program `ENT1 5` at the cell $200$, with the exit $201$, has the triple `Triple c ∅ (fun _ => True) 200 1 201 (fun s => s.rI 0 = 5)`. The time is $1$ and the postcondition says that rI1 has the value $5$. The proof of such a triple for one instruction is the rule `Triple.instr`, below.

Now the rules by which triples are combined. The simplest is the program that does nothing.

**Theorem P7.12.26 (the empty program, `Triple.refl`).** For every `c`, `W`, `P` and `e`, `Triple c W P e 0 e P`.

*Proof.* Zero steps do nothing, so take `n = 0`. Then `State.run 0 s = s`, which is ready at `e`, has time `s.time + 0`, and agrees with itself by `Mem.Agree.refl`. The postcondition is `P s`, which is the hypothesis. $\blacksquare$

**Example P7.12.27.** With `P` equal to "rA is $4$", the triple from $3000$ to $3000$ of time $0$ keeps "rA is $4$". It is the identity of the sequence rule.

Pieces of code run one after another, and their triples add.

**Theorem P7.12.28 (sequence, `Triple.seq`).** If `Triple c W P e t1 y R` and `Triple c W R y t2 x Q`, then `Triple c W P e (t1 + t2) x Q`.

The middle assertion `R` is the hand-over: the first run ends in a state that satisfies the precondition of the second. The proof joins the two runs with `State.run_add`; the times add, and agreement outside `W` passes from one run to the next.

*Proof.* Let `s` be ready at `e` with `P s`. The first triple gives `n1` such that `s1 = run n1 s` is ready at `y`, with time `s.time + t1`, agreeing with `s` outside `W`, and with `R s1`. The second triple, applied to `s1`, gives `n2` such that `s2 = run n2 s1` is ready at `x`, with time `s1.time + t2`, agreeing with `s1` outside `W`, and with `Q s2`. By `State.run_add`, `run (n1 + n2) s = run n2 (run n1 s) = s2`. Its time is `s.time + t1 + t2`. The memory of `s2` agrees with that of `s1` and that of `s1` with that of `s` outside `W`, so `s2` agrees with `s` by `Mem.Agree.trans`. The postcondition is `Q s2`. $\blacksquare$

**Example P7.12.29.** Two instructions at $3000$ and $3001$ take $1$ and $2$ units. If the first has the triple from $3000$ to $3001$ with time $1$ and the second from $3001$ to $3002$ with time $2$, the pair has time $3$. The assertion `R` between them is the state after the first instruction.

**Example P7.12.30.** A sequence of the four instructions of the start of the program of section 3 has the times $1, 1, 2, 1$, so the triple of the whole has time $5$. The project writes it as three uses of `Triple.seq`.

A triple proved for one place is often too specific for the next step, where the precondition is weaker or the postcondition is wanted in another form. The consequence rule adjusts it.

**Theorem P7.12.31 (consequence, `Triple.conseq`).** If `Triple c W P e t x Q`, and `P'` implies `P`, and `Q` implies `Q'`, and `W ⊆ W'`, then `Triple c W' P' e t x Q'`.

*Proof.* Let `s` be ready at `e` with `P' s`. Then `P s`, and the first triple gives `n` with the four properties and `Q` of the final state. The final state satisfies `Q'` since `Q` implies `Q'`. The memory agrees with `s` outside `W`, and so outside the larger set `W'`, by `Mem.Agree.mono`. The other properties do not change. $\blacksquare$

**Example P7.12.32.** From `Triple c ∅ (rA = 4) 3000 1 3001 (rA = 4)` and the facts that `rA = 4 ∧ rI1 = 0` implies `rA = 4`, and `rA = 4` implies `rA ≥ 0`, the rule gives the triple with `P' = (rA = 4 ∧ rI1 = 0)` and `Q' = (rA ≥ 0)`.

**Example P7.12.33.** The project has the two special cases `Triple.pre` (change only the precondition) and `Triple.post` (change only the postcondition), and `Triple.time_eq`, which replaces the time `t` by a number `t'` that is equal to it. The last is used when the sum of two times has another form.

Loops are the difficulty: the number of rounds is not known when the code is written, so the rule must give a time that is a sum over the rounds.

**Theorem P7.12.34 (the loop, `Triple.loop`).** Let `I : ℕ → State b → Prop` be a family of properties. Suppose that for every `k`, `Triple c W (I (k+1)) h (tb k) h (I k)`, and that `Triple c W (I 0) h te x Q`. Then for every `n`, `Triple c W (I n) h ((∑ k ∈ range n, tb k) + te) x Q`.

Here `k` counts the rounds that are left, so one round takes `I (k+1)` to `I k`. One round followed by the rest is a sequence, so the proof is an induction on the rounds that remain, by the rule of the sequence.

*Proof.* Induct on `n`, with the cases `zero` and `succ`. For `n = 0` the sum is empty, and the claim is the second hypothesis. For `n + 1`, the first hypothesis for `k = n` takes `I (n+1)` to `I n` in time `tb n`. The induction hypothesis takes `I n` to `Q` at `x` in time `∑ k ∈ range n, tb k + te`. The rule of the sequence gives the time `tb n + (∑ k ∈ range n, tb k + te)`, and the sum over `range (n+1)` is the sum over `range n` plus `tb n`, so the two times are equal. $\blacksquare$

The index `k` is the variant of chapter 10, a natural number that falls by one in each iteration, and the invariant `I k` is the assertion at the head `h` of the loop. This is why the rule needs no separate argument for termination: the family is indexed by the number of rounds, and a proof for `n` rounds exists for each `n`.

**Example P7.12.35.** A loop has $6$ units for each round, and $1$ for the exit. The sum over `n` rounds is $6n$, so the time is $6n + 1$. For $n = 4$ it is $25$.

**Example P7.12.36.** The body takes `tb k = 6 + 3 * (if Change X n (k+1) then 1 else 0)`, as in the program of section 3. The sum over the rounds is $6n$ plus $3$ times the number of rounds with a change.

The write set pays off in the next rule: a fact about cells that the code cannot write should survive the code.

**Theorem P7.12.37 (the frame, `Triple.frame`).** Let `R` be a property of the memory that is kept by any change inside `W`, that is, `Mem.Agree W m m'` and `R m` imply `R m'`. If `Triple c W P e t x Q`, then `Triple c W (fun s => P s ∧ R s.mem) e t x (fun s => Q s ∧ R s.mem)`.

*Proof.* Let `s` be ready at `e` with `P s` and `R s.mem`. The triple gives `n` with the properties and `Q`. The memory of the final state agrees with that of `s` outside `W`, so `R` of the final memory holds by the hypothesis on `R`. $\blacksquare$

**Example P7.12.38.** With `W = ∅`, every property `R` of the memory is kept, since agreement outside the empty set is equality. A program with an empty write set keeps the input table as it is.

**Example P7.12.39.** The project gives the special case `Triple.frame_cells`: if the cells of a set `K` are not in `W`, then the statement "the cell `k` holds `v k`, for all `k` in `K`" is kept. A program that writes only in the cell $1003$ keeps the cells $1000$ to $1002$.

The rules so far only combine triples; the instruction rule makes the first ones.

**Definition P7.12.40 (the instruction rule, `Triple.instr`).** For one instruction `ins` at the address `e` of the code, the triple of time `ins.time` from `e` to `x` holds if for each ready state with `P s` the execution `(s.advance ins).exec ins` gives `ok s'` with `s'` ready at `x`, agreeing with `s` outside `W`, and with `Q s'`. The function `State.advance` moves the counter and adds the time of the instruction, as the step does. The project has rules for the groups of instructions that follow from it: `Triple.instr_next` (an instruction that is not a store, MOVE, a jump or HLT, which leaves the memory alone and goes to the next cell), `Triple.jmp`, `Triple.cmpJump_taken`, `Triple.cmpJump_not`, `Triple.regJump_taken` and `Triple.regJump_not` (the jumps, each with the time $1$) and `Triple.halts` (HLT at the exit).

**Example P7.12.41.** The instruction `ENT1 5` at $200$ is not a store, MOVE, jump or HLT. By `Triple.instr_next` the triple goes to $201$ in time `ins.time = 1`, and the only work is to show that the execution gives the register the value $5$.

**Example P7.12.42.** A jump that is taken, `JMP 3004` at $3010$, has the rule `Triple.jmp`: the triple goes to $3004$ in time $1$ with the precondition "`Q` holds of the state with the new counter and with rJ equal to $3011$". A conditional jump has two rules, one for each outcome, and both take the time $1$.

Gathered into one system, the rules raise the question whether it proves only true triples.

**Definition P7.12.43 (the proof system and its soundness).** The inductive type `Derives c W P e t x Q` has one constructor for each rule: `seq`, `refl`, `conseq`, `cases` (split on a property `B` of the state), `ex` (an existential in the precondition), `instr`, `loop` and `frame`. The theorem `Derives.sound` says that `Derives c W P e t x Q` implies `Triple c W P e t x Q`.

**Example P7.12.44.** The derivation of the triple of the empty program is the constructor `refl`. The derivation of two instructions is `seq` of two `instr`.

**Example P7.12.45.** The soundness theorem is proved by induction on the derivation. Each case uses one theorem of this section: `seq` uses `Triple.seq`, `refl` uses `Triple.refl`, `conseq` uses `Triple.conseq` with `W ⊆ W`, `cases` uses `Triple.cases`, `ex` uses `Triple.exists`, `instr` uses `Triple.instr`, `loop` uses `Triple.loop` and `frame` uses `Triple.frame`.

*Proof of `Derives.sound`.* Each constructor was built from one theorem above, so the induction on the derivation has only to quote it. In each case the hypotheses of the rule are triples that the induction hypothesis gives, and the corresponding theorem gives the triple of the conclusion. For `refl` and `instr` there is no hypothesis triple. The eight cases agree with the eight theorems. $\blacksquare$

### Examples

A time that does not depend on the data still allows a result that does. The three instructions `LDA 1000`, `ADD 1000` and `STA 1000` at the cells $3000$ to $3002$ double the content of the cell $1000$, and they take $2 + 2 + 2 = 6$ units for every content. Let `v` be the value of the cell, with $2|v|$ below $b^5$ so that the sum does not overflow. The triple has the form `Triple c W (fun s => s.cell 1000 = v) 3000 6 3003 (fun s => s.cell 1000 = 2 * v)` with `W = {1000}`, for each `v`. The statement is this family of triples, a theorem with the parameter `v`. The rule `Triple.exists` does not merge them into one triple with the precondition `∃ v, s.cell 1000 = v`, since it needs one postcondition for all witnesses and this postcondition names `v`. The time $6$ does not depend on `v`, so one number serves for all `v`. A time that depends on `v` is a function of `v`, and then the statement is a family of triples, one for each `v`.

For a concrete count, suppose a loop takes $4$ units per round and $2$ units to leave. The rule `Triple.loop` with `tb k = 4` and `te = 2` gives the time $4n + 2$ for `n` rounds. For $n = 0$ the time is $2$ and for $n = 3$ it is $14$.

### Exercises

Exercises 1, 5 and 8 are arithmetic with the times of the rules. Exercises 2, 3, 4 and 6 prove rules, and Exercise 3, on `Triple.seq`, is the best test of the section. Exercise 7 matches the cases of the soundness proof to the rules.

1. [10] A triple has the time $3$ and a second one has the time $4$. Give the time of their sequence.
2. [15] Prove `Triple.refl` in your own words, using `State.run 0 s = s`.
3. [M20] Prove `Triple.seq` in your own words, from `State.run_add`, `Mem.Agree.trans` and the two triples.
4. [M20] Prove `Triple.conseq` in your own words.
5. [15] A loop takes $6$ units per round and $1$ unit to leave. Give the time for $n = 0, 1, 4$ rounds.
6. [M20] Prove `Triple.frame` for the write set `W = ∅` and the property `R m := (m ⟨1001, h⟩ = w)`, where `h : 1001 < memSize`.
7. [15] Name, for each of the eight constructors of `Derives`, the theorem of this section that gives its case in the proof of soundness.
8. [20] A loop has the body time `tb k = 5 + k` for `k` rounds left and the exit time $1$. Give the time for $n = 4$.

### Lean

All the definitions and theorems of this section are declarations of `TAOCP/MIX/Logic/Hoare.lean`, which has no `sorry`, except that `State.fetch` and `State.advance` are in `TAOCP/MIX/Logic/Step.lean`. The file also has the rules that split cases, fix a witness, move facts free of the state into the context, and change the code. The statement of the loop rule in the source is

```lean
theorem loop {I : ℕ → State b → Prop} {h te : ℕ} {tb : ℕ → ℕ}
    (body : ∀ k, Triple c W (I (k + 1)) h (tb k) h (I k)) (exit : Triple c W (I 0) h te x Q) :
    ∀ n, Triple c W (I n) h ((∑ k ∈ range n, tb k) + te) x Q
```

and it is the theorem `TAOCP.MIX.Triple.loop`. Its proof is the induction of the text, with the cases `zero` and `succ`.

### Notes and history

Hoare introduced the triple in 1969, and chapter 9 gives its history. The addition of an exact time follows the analysis of programs in TAOCP Section 1.3.2, where the time of a program is a sum of the products of the frequency of a step and its time. The write set `W` plays the role of the frame rule of separation logic: it states which part of the state may change, so that a proof can keep a fact about the rest.
