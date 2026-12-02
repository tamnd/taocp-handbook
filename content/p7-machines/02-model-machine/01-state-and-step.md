---
title: The state and the step
sources: [Knu97]
reads_with: []
requires: [P1, P7.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The state and the step

### Statement

A proof about a program needs only the least that a machine offers: everything it holds at one moment is its state, one tick moves it to the next state, and a halted machine stays where it is. That is all the following definition says.

**Definition P7.2.1 (machine).** A *machine* is a set $Q$ of *states*, a subset $\Omega \subseteq Q$ of *halted* states, and a function $f : Q \to Q$, the *step*, with $f(q) = q$ for each $q \in \Omega$. The step of a halted state is the state itself.

Lean: `TAOCP.CompMethod`, a structure with the fields `Q`, `I`, `Ω`, `f` and `fixes : ∀ q ∈ Ω, f q = q`. It has the set `I` of input states that the definition above leaves out.

**Example P7.2.2.** A countdown machine has $Q = \mathbb{N}$, $\Omega = \{0\}$ and $f(n) = n - 1$ for $n > 0$, $f(0) = 0$. The step of $0$ is $0$, so the condition holds.

**Example P7.2.3.** A machine with a program counter has $Q = \mathbb{N} \times \mathbb{Z}$, a state $(p, v)$, $\Omega = \{(p, v) : p \ge 3\}$ and $f(p, v) = (p + 1, v + p)$ for $p < 3$ and $f(p, v) = (p, v)$ otherwise. It adds $0, 1, 2$ to $v$ and stops at $p = 3$.

**Definition P7.2.4 (run).** The *run* from $q$ is the sequence $q_0 = q$, $q_{k+1} = f(q_k)$. Write $f^k(q) = q_k$ for the state after $k$ steps. The run *halts* if $f^k(q) \in \Omega$ for some $k$, and its *length* is the least such $k$.

Lean: `TAOCP.CompMethod.run`, with `run_zero`, `run_succ`, and `TAOCP.CompMethod.Terminates` for halting.

**Example P7.2.5.** The countdown machine from $5$ has the states $5, 4, 3, 2, 1, 0$. It halts with length $5$.

**Example P7.2.6.** The second machine from $(0, 10)$ has the states $(0, 10)$, $(1, 10)$, $(2, 11)$, $(3, 13)$. It halts with length $3$ and the value $13$.

Proofs about a run often cut it in the middle, and this law justifies the cut.

**Theorem P7.2.7 (two runs in a row).** For all $j, k \ge 0$, $f^{j+k}(q) = f^k(f^j(q))$.

Lean: `TAOCP.CompMethod.run_add` (proved in the project).

*Proof.* Induction on $j$, moving one application of $f$ across the cut at a time. For $j = 0$ both sides are $f^k(q)$. Suppose the claim for $j$. Then $f^{j+1+k}(q) = f^{j+k+1}(q) = f(f^{j+k}(q))$, and by the hypothesis this is $f(f^k(f^j(q))) = f^{k+1}(f^j(q))$. This is $f^k(f(f^j(q))) = f^k(f^{j+1}(q))$, since both sides apply $f$ $k+1$ times to $f^j(q)$. $\square$

A halted run can be continued without harm, and this is why $f$ must fix $\Omega$.

**Theorem P7.2.8 (halted states stay).** If $f^j(q) \in \Omega$ then $f^k(q) = f^j(q)$ for all $k \ge j$. So the state at the end of a halting run does not depend on how many extra steps are made.

Lean: `TAOCP.CompMethod.run_of_mem_Ω` and `TAOCP.CompMethod.run_eq_of_le`.

*Proof.* Cut the run at step $j$, then use that $\Omega$ is fixed. Let $k = j + m$. By the previous theorem $f^k(q) = f^m(f^j(q))$. Since $f^j(q) \in \Omega$ and $f$ fixes each element of $\Omega$, $f^m(f^j(q)) = f^j(q)$ by induction on $m$. $\square$

For a stored program machine the step has a standard shape, the instruction cycle.

**Definition P7.2.9 (the instruction cycle).** The state of a stored program machine has a register part, a memory $M$, and a program counter $p$. The step is the composition of three parts. *Fetch* reads the word $M[p]$. *Decode* splits the word into an operation and its operands. *Execute* changes the registers, the memory and the program counter by the rule of the operation, with the program counter set to $p + 1$ unless the operation jumps. A fault, for example an address outside the memory, leaves the machine in a halted state.

Lean: `TAOCP.MIX.State.fetch`, `TAOCP.MIX.Word.decode`, `TAOCP.MIX.State.exec` and `TAOCP.MIX.State.step`, which fetch the word at `pc`, add its time to the clock and run its instruction; a fault gives the status `fault`.

**Example P7.2.10.** Take a machine with the word $M[3] = 213$ meaning "store the accumulator at the cell $13$". Fetch with $p = 3$ reads $213$. Decode gives the operation $2$ and the address $13$. Execute puts the accumulator into $M[13]$ and sets $p = 4$.

**Example P7.2.11.** A jump word $508$ at the cell $7$ sets $p$ to $8$ and no more. A word with the operation $9$, which is no instruction, makes a fault, and the state is halted at once.

**Theorem P7.2.12 (determinism).** From one state the machine has one run. Two runs that start at the same state agree at each step, and two runs that meet at one state agree from then on.

*Proof.* The step is a function, so $f^{k}(q)$ has one value for each $q$ and $k$. If $f^{j}(q) = f^{j'}(q')$ then $f^{j + m}(q) = f^m(f^{j}(q)) = f^m(f^{j'}(q')) = f^{j' + m}(q')$ for each $m$, by the theorem on two runs in a row. $\square$

### Examples

The table gives $f^k(0, 10)$ for the second machine. The state at $k = 4$ equals the state at $k = 3$, as the theorem on halted states says.

| $k$ | state | in $\Omega$ |
|---|---|---|
| 0 | $(0, 10)$ | no |
| 1 | $(1, 10)$ | no |
| 2 | $(2, 11)$ | no |
| 3 | $(3, 13)$ | yes |
| 4 | $(3, 13)$ | yes |

For two runs in a row take $j = 2$ and $k = 1$: $f^{3}(0, 10) = f^1(f^2(0, 10)) = f^1(2, 11) = (3, 13)$.

Not every machine halts. Take $Q = \mathbb{N}$, $\Omega = \emptyset$ and $f(n) = n + 1$. No state is halted, so no run halts, and a program that loops for ever is a machine of this type.

### Exercises

Exercises 1 and 2 are drills on the definition. Exercises 3 to 5 test the laws of the run, and exercise 5 asks why $f$ must fix $\Omega$. Exercises 8 and 10 show that a run of a finite machine that does not halt must cycle.

1. [10] The machine $Q = \{0, \dots, 9\}$, $f(n) = (n + 3) \bmod 10$ has $\Omega = \emptyset$. Does the run from $0$ visit every state? What is the run from $5$?
2. [10] Show that $f(n) = n + 1$ on $\mathbb{N}$ is the step of a machine only when $\Omega$ is empty.
3. [M15] Prove that if two states $q, q'$ have $f^j(q) = f^{j'}(q')$ then the runs from $q$ and $q'$ agree after a shift.
4. [M18] Prove that the length of a halting run is unique, and that it is $0$ if and only if $q \in \Omega$.
5. [M20] Show by an example that the condition "$f$ fixes $\Omega$" is needed for the theorem on halted states.
6. [15] A machine has 100 cells and a program counter $p$ with $0 \le p < 100$. What happens when the step of the instruction at $p = 99$ sets $p \leftarrow 100$? Give two reasonable rules.
7. [M22] Let $f$ and $g$ be two steps on $Q$ with the same $\Omega$. Prove that $g \circ f$ is also a step on $Q$ with this $\Omega$.
8. [M20] A finite machine with $|Q| = n$ states does not halt from $q$. Prove that its run from $q$ repeats a state within the first $n + 1$ states, and that from then on it cycles.
9. [20] Write the instruction cycle of the machine S8 of the next section in three lines, one for fetch, one for decode and one for execute.
10. [M25] Let $q_0, q_1, \dots$ be a run in a finite machine and let $\mu$ be the least index and $\lambda$ the least period of the cycle. Show that $\mu + \lambda \le n$, where $n = |Q|$.

### Lean

The project states the machine of TAOCP Section 1.1 as a structure in `TAOCP/Algorithm/CompMethod.lean`, defines the run and halting on it, and proves two runs in a row and that a halted state stays. The MIX machine refines this structure, with the law of two runs in a row proved for the MIX run; a state whose status is not running is halted, and the step leaves it unchanged.

### Notes and history

The idea of a machine as a state and a step function goes back to Turing in 1936, who described the step by a table of rules. TAOCP Section 1.1 defines an algorithm as a computational method with a step and a set of final states, and the handbook uses the same form for the machines. Fetch, decode and execute are the names of the three phases of the cycle of a stored program computer.
