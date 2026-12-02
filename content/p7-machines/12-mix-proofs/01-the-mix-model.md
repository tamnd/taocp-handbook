---
title: The MIX model
sources: [Knu97]
reads_with: []
requires: [P7.3, P7.11]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The MIX model

### Statement

A theorem about a machine program needs a machine that is a mathematical object. The model of MIX in the project is one: a state, and a function that changes it by one instruction. The definitions come in the order in which each needs the one before: the word, the instruction, the state, the step, the run and the time.

**Definition P7.12.1 (the word).** In `TAOCP/MIX/Word.lean`, the structure `TAOCP.MIX.Word b` has a sign and five bytes `b1` to `b5`. A byte is a number below `b` (the type `Byte b` is `Fin b`). The sign is `Sign.plus` or `Sign.minus`. The magnitude `Word.mag` is the number $((((b_1 b + b_2) b + b_3) b + b_4) b + b_5)$, and the value `Word.value` is the magnitude with the sign, as an integer. The structure `Half b` has a sign and two bytes, and it is the type of an index register.

**Example P7.12.2.** Let $b = 64$ and let the word be the sign minus with the bytes $0, 0, 0, 3, 5$. Its magnitude is $3 \cdot 64 + 5 = 197$, so its value is $-197$. With $b = 100$ the same bytes give $-305$. The words plus zero and minus zero have different fields and the same value $0$, so the equality of words in Lean is finer than the equality of values.

**Example P7.12.3.** The number of words is $2 b^5$, with the two zeros counted twice. For $b = 64$ this is $2 \cdot 64^5 = 2147483648$, and the number of different values is one less, $2147483647$.

A program is stored as words in memory, so an instruction has to be turned into a word and back.

**Definition P7.12.4 (the instruction).** In `TAOCP/MIX/Instr.lean`, the structure `TAOCP.MIX.Instr` has the five parts of an instruction word: the sign `sign` of the address, of type `Sign`, and four natural numbers: the magnitude `aa` of the address, the index `i`, the modification `f` and the operation code `c`. The function `Word.decode` cuts a word into these parts, with $aa = b_1 b + b_2$. The function `Instr.encode` builds the word, and it cuts each part modulo `b`. The theorem `Instr.decode_encode` says that decoding the encoding gives the instruction back when each part fits, and `Word.encode_decode` says that encoding the decoding gives every word back. The function `Instr.mk'` builds an instruction from a signed address.

**Example P7.12.5.** The instruction `LDA 2000,4(1:5)` has the address $2000$, the index $4$, the modification $F = 8 \cdot 1 + 5 = 13$ and the code $8$. With $b = 64$ the address is $31 \cdot 64 + 16$, so the word is plus with the bytes $31, 16, 4, 13, 8$. With $b = 100$ the address is $20 \cdot 100 + 0$, so the bytes are $20, 0, 4, 13, 8$.

**Example P7.12.6.** The project checks two encodings with `decide`: `(Instr.mk' 2000 0 5 8).encode (b := 64) = ⟨.plus, 31, 16, 0, 5, 8⟩` and `(Instr.mk' (-2000) 4 5 8).encode (b := 100) = ⟨.minus, 20, 0, 4, 5, 8⟩`. The first is `LDA 2000` with the whole word, $F = 5$. The second is `LDA -2000,4`.

**Definition P7.12.7 (the state).** In `TAOCP/MIX/Machine.lean`, the structure `TAOCP.MIX.State b` has the fields `a` and `x` (words), `i : Fin 6 → Half b` (the registers rI1 to rI6 at the places $0$ to $5$), `j`, `ov` (the overflow toggle), `cmp` (the comparison indicator, an `Ordering`), `mem` (the memory), `pc` (the address of the next instruction), `time` (the time used so far, in units of `u`) and `status`. The memory `Mem b` is a function from `Fin memSize` to `Word b`, with `memSize = 4000`. The status is `running`, `halted` or `fault f`, where `f` is a `Fault`: `address`, `fetch`, `index`, `field`, `opcode`, `register`, `shift` or `io`. A `Program b` is a memory image `image` and a start address `start`, and `Program.init` makes the state with all registers plus zero, the toggle off, the indicator `.eq`, the clock zero and `pc = start`.

**Example P7.12.8.** For a program `p` with start $3000$, the state `p.init` has `pc = 3000`, `time = 0`, `status = .running`, and every register has value $0$. The project proves `Program.init_time`, `Program.init_status` and `Program.init_pc` by `rfl`, so each of the three facts is a computation. The book does not give an initial state. The comment in the source says that the choice is a convention, and a proof about a program should not use it.

**Example P7.12.9.** The functions `State.rA`, `State.rX`, `State.rI` and `State.rJ` give the values of the registers as integers, and `State.cell s m` gives the value of the cell `m`, or $0$ if `m` is not a cell. The project checks `((Program.init ⟨Mem.zero, 0⟩).setCell 5 ⟨.minus, 0, 0, 0, 0, 7⟩).cell 5 = -7` with `decide`. The cell $5$ holds the word minus $7$, whose value is $-7$.

**Definition P7.12.10 (the step and the run).** In `TAOCP/MIX/Semantics.lean`, the function `State.step` does one instruction. If the status is not `running`, the state does not change. If `pc` is not below `memSize`, the status becomes `fault .fetch`, and the time does not change. Otherwise the word at `pc` is decoded to `ins`, and the state `s0` has `pc + 1` as its new address and `time + ins.time` as its new time. Then `s0.exec ins` runs the instruction. If it returns `ok s1`, the result is `s1`. If it returns an error `f`, the result is `s0` with the status `fault f`. The function `State.run n s` does `n` steps: `run 0 s = s` and `run (n+1) s = run n s.step`. The function `Program.run p n` is `State.run n p.init`.

**Example P7.12.11.** Let a machine run the three instructions `LDA 1000`, `INCA 1` and `STA 1000` from `pc = 3000`, with the cell $1000$ holding $41$. After `run 1` the register rA is $41$, `pc` is $3001$ and `time` is $2$. After `run 2` the register rA is $42$, `pc` is $3002$ and `time` is $3$. After `run 3` the cell $1000$ holds $42$, `pc` is $3003$ and `time` is $5$. The project checks the last state in `TAOCP/MIX/Examples.lean` by `decide +kernel`.

**Example P7.12.12.** A machine with `pc = 4000` is running, and `step` gives the status `fault .fetch` with the same time. A machine that has halted stays as it is, since `State.step_of_ne_running` says `s.step = s` when the status is not `running`. So `State.run n s = s` for every `n` once the machine has halted, and the clock stops. The project proves this as `State.run_of_ne_running`, in `TAOCP/MIX/Logic/Hoare.lean`: if the status is not `running`, then `State.run n s = s` for every `n`.

**Theorem P7.12.13 (the run is additive).** The project states it as `State.run_add`: for all `m`, `n` and `s`, `State.run (m + n) s = State.run n (State.run m s)`.

*Proof.* Induct on `m`. For `m = 0` the left side is `State.run n s` and the right side is `State.run n (State.run 0 s) = State.run n s`. For the step, `run (m + 1 + n) s = run (m + n) s.step` by the equation of `run`, which is `run n (run m s.step)` by the hypothesis applied to the state `s.step`, which is `run n (run (m+1) s)`. $\blacksquare$

The idea is that `run` applies `step` one instruction at a time, so running $m$ steps and then $n$ steps is the same as running $m+n$. The theorem lets a proof split a run in two pieces and reason about each. Section 2 uses it for the rule of the sequence.

Last, a theorem about running time needs a clock, and the clock runs on the cost of each instruction.

**Definition P7.12.14 (the time of an instruction).** In `TAOCP/MIX/Timing.lean`, the function `Instr.time` gives the time of an instruction in units of `u`, from its code `c` and its modification `f`. The values are: $1$ for NOP ($c = 0$), $2$ for ADD and SUB ($c = 1, 2$), $10$ for MUL ($c = 3$), $12$ for DIV ($c = 4$), $10$ for NUM and CHAR ($c = 5$, $f = 0, 1$) and $1$ for the other values of $f$ with $c = 5$, among them HLT with $f = 2$, $2$ for the shifts ($c = 6$), $1 + 2f$ for MOVE ($c = 7$), $2$ for the loads and stores ($c = 8$ to $33$), $1$ for the jumps and the transfers ($c = 34$ to $55$), $2$ for the comparisons ($c = 56$ to $63$), and $1$ for any other code.

**Example P7.12.15.** The instruction `ENT3 0,1` has $c = 51$, so its time is $1$. The instruction `LDA 1000,1` has $c = 8$, so its time is $2$. The instruction `CMPA 1000,3` has $c = 56$, so its time is $2$. The instruction `MOVE` with $f = 3$ takes $1 + 6 = 7$.

**Example P7.12.16.** The project checks that `LDA 1000`, `INCA 1` and `STA 1000` take $2 + 1 + 2 = 5$ units. The same sum is the clock in the last example of the step.

The time of `HLT` is $1$ in the model. A comment in the source explains the choice: the table of the book gives $10$ to the whole row of $c = 5$, and the model follows the text of the section, which gives $1$ to HLT. A proof that counts the HLT at its end should say so, and section 3 does.

### Examples

To see the step function at work, read one step by hand. Let `s.pc = 3002`, let the cell $3002$ hold `LDA 1000,1` and let rI1 be $7$. The step reads the word, decodes it to $c = 8$, $f = 5$, address $1000$, index $1$. It adds $2$ to the time and sets `pc` to $3003$. The address is $M = 1000 + 7 = 1007$, so rA gets the word of the cell $1007$. If rI1 were $3000$, then $M = 4000$ is not a cell, and the step returns the status `fault .address`, with the time already increased by $2$ and with `pc = 3003`.

A run can also end in a fault. The memory has the word `LDA 4000` at the cell $0$ and `pc = 0`. One step gives `fault .address`. The project has this as an example with `decide +kernel`. The status is then not `running`, so every later step leaves the state alone.

### Exercises

1. [10] Give the times of `LDA 1000,1`, `ENT1 0`, `CMPA 1000`, `JMP 3004`, `MOVE 1000(3)`, `MUL 1000` and `HLT`, from the table of `Instr.time`.
2. [15] Give the word of `LDA 2000,4(1:5)` for $b = 64$ and for $b = 100$, as the sign and five bytes.
3. [10] Give the value of the word minus with the bytes $0, 0, 0, 3, 5$ for $b = 64$ and for $b = 100$.
4. [M20] Prove `State.run_add` by induction, and prove that `State.run 1 s = s.step`.
5. [15] Give the time of the straight piece `ENT1 0`, `LDA 1000,1`, `ADD 1001,1`, `STA 1002`, `MUL 1003`.
6. [15] Give the number of words and the number of values of a MIX word for $b = 100$.
7. [20] A running machine has `pc = 3999` and the cell $3999$ holds `NOP`. Give the state after one step, and after two steps. Say which fields change.

### Lean

The model is spread over five files of `TAOCP/MIX`, none of which contains `sorry`. `Word.lean` has the words and halves with their magnitude and value, `Instr.lean` the instructions with `Instr.encode`, `Word.decode` and the two theorems that they undo each other, `Machine.lean` the state, the memory and the programs, `Semantics.lean` the step and the run with `State.step_of_ne_running` and `State.run_add`, and `Timing.lean` the time of an instruction. The model does not run the input and output instructions, nor the floating point operations with $F = 6$. They stop the machine with a fault. A theorem about a program that uses only the other instructions is complete.

### Notes and history

A machine as a state and a step function is the idea of chapter 2. The model of the project keeps the time in the state, so that the running time is a property of a state, and a theorem can say it. The choice to run the machine with an explicit fault status, and not to leave the undefined cases open, lets a proof show that a program never reaches a case that the book calls undefined.
