---
title: Branches and subroutines
follows: "1.3.1"
sources: [Knu97, Knu05]
reads_with: []
requires: [P1, P7.1, P7.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Branches and subroutines

### Statement

Most instructions advance the program counter by $4$, because an instruction is a tetra. A program needs loops and subroutines, so some instructions must set it otherwise: the branches, the probable branches, the jumps, and the pair PUSHJ and POP that calls a subroutine and returns from it. A subroutine also needs GET and PUT to look after its return address, and they are treated here as well.

A loop closes by a conditional change of the counter, and that is the job of a branch.

**Definition P7.4.37 (branch).** A *branch* has the form B$xx$ $\$X$,Label. The test $xx$ is one of N (the signed value of $\$X$ is negative), Z (zero), P (positive), OD (odd), NN (not negative), NZ (not zero), NP (not positive) and EV (even). Let $a$ be the address of the branch. If the test holds, the next instruction is at $a + 4d$, where $d$ is the offset of the label. If the test fails, the next instruction is at $a + 4$. The offset is stored in the bytes YZ. In the forward form of the instruction, $d = YZ$. In the backward form, whose operation code is that of the forward form plus $1$, $d = YZ - 2^{16}$. Hence $d$ is in $[-2^{16}, 2^{16} - 1]$.

**Example P7.4.38.** BZ has the code $\#42$ and BNZ has the code $\#4A$. The instruction BZ $\$3$ with a target $5$ instructions forward is $\#42030005$. The instruction BNZ $\$5$ with a target $3$ instructions back has the backward code $\#4B$ and $YZ = 2^{16} - 3 = \#FFFD$, so it is $\#4B05FFFD$. Its target is $a - 12$.

A fast machine guesses a branch before it knows the outcome, and the guess is what the two forms of each branch are about.

**Definition P7.4.39 (probable branch).** A *probable branch* PB$xx$ has the same test, the same target and the same offset rule as B$xx$. The codes are those of B$xx$ plus $\#10$. The difference is the cost. The branch B$xx$ is guessed *not taken*, and the branch PB$xx$ is guessed *taken*. A good guess costs $\upsilon$. A bad guess costs $3\upsilon$.

**Example P7.4.40.** The code of PBZ is $\#52$. With $\$1 = 0$, the instruction BZ $\$1$,Lab costs $3\upsilon$ and PBZ $\$1$,Lab costs $\upsilon$. With $\$1 = 5$, BZ costs $\upsilon$ and PBZ costs $3\upsilon$. In both cases the next instruction is the same: the guess changes the time and not the result.

Which form is better for the branch that closes a loop depends on the number of passes, and the theorem gives the cost.

**Theorem P7.4.41 (the loop branch).** Let a loop body run $n \ge 1$ times and let it end with a branch to its first instruction that is taken $n - 1$ times and not taken once. The cost of this branch is $(3n - 2)\upsilon$ if it is a B$xx$ and $(n + 2)\upsilon$ if it is a PB$xx$. The probable branch is cheaper for $n \ge 3$, the two are equal for $n = 2$, and the plain branch is cheaper for $n = 1$.

*Proof.* Count the taken and the untaken executions separately. A plain branch costs $3\upsilon$ in each of the $n - 1$ taken passes and $\upsilon$ in the last pass, so $3(n-1) + 1 = 3n - 2$. A probable branch costs $\upsilon$ in each taken pass and $3\upsilon$ in the last, so $(n - 1) + 3 = n + 2$. The difference is $(3n - 2) - (n + 2) = 2n - 4$, which is positive for $n > 2$, zero for $n = 2$ and negative for $n = 1$.

**Example P7.4.42.** For $n = 1, 2, 3, 10$ the plain branch costs $1, 4, 7, 28$ and the probable branch costs $3, 4, 5, 12$, in units $\upsilon$.

**Definition P7.4.43 (jumps).** JMP Label, at the address $a$, has the bytes XYZ as a $24$ bit offset. The target is $a + 4\,\text{XYZ}$ in the forward form (code $\#F0$) and $a + 4(\text{XYZ} - 2^{24})$ in the backward form (code $\#F1$). It costs $\upsilon$. GO $\$X,\$Y,\$Z$ puts the address $a + 4$ in $\$X$, jumps to $\$Y + \$Z$, and costs $3\upsilon$. GETA $\$X$,Label puts the address of the label in $\$X$ and costs $\upsilon$.

**Example P7.4.44.** A forward JMP reaches $4(2^{24} - 1) = 67108860$ bytes ahead, and a backward JMP reaches $4 \cdot 2^{24} = 67108864$ bytes behind. After GETA $\$5$,Lab the instruction GO $\$6,\$5,0$ jumps to Lab and keeps the return address $a + 4$ in $\$6$.

A subroutine call must save the registers of the caller, and on MMIX the machine does this by a stack of frames.

**Definition P7.4.45 (the register stack).** In this chapter a *frame* is the list of the local registers $\$0, \dots, \$(\text{rL} - 1)$ at a moment. The machine keeps a stack of *saved frames*. Let $X < \text{rL}$. The instruction PUSHJ $\$X$,Label does these four things. (1) It saves the registers $\$0, \dots, \$(X-1)$ and the number $X$ as a new entry on the stack. (2) It makes the old registers $\$(X+1), \dots, \$(\text{rL}-1)$ the new local registers $\$0, \dots, \$(\text{rL}-X-2)$, so that the new rL is $\text{rL} - X - 1$. The old value of $\$X$ is not passed. (3) It puts the address $a + 4$ in the special register rJ, where $a$ is the address of the PUSHJ. (4) It jumps to the label. It costs $\upsilon$.

The instruction POP $k$,YZ, for $k = 0$ or $k = 1$, removes the top entry of the stack, with the saved registers $s_0, \dots, s_{X-1}$ and the number $X$. If $k = 1$ and the callee has at least one local register, let $v$ be the callee's $\$0$ (it is $0$ otherwise). Then POP (1) makes the saved registers the local registers $\$0, \dots, \$(X-1)$, (2) puts $v$ in $\$X$ if $k = 1$, (3) sets rL to $X + k$, and (4) jumps to $\text{rJ} + 4\,\text{YZ}$. The callee's registers are lost. It costs $3\upsilon$. The usual return is POP $1$,$0$ for a function and POP $0$,$0$ for a procedure. A real MMIX also has POP with $k > 1$ and a spill of the stack to memory. They are outside this chapter, and the spill does not change any value that a program can read.

**Example P7.4.46.** Let rL $= 6$ and the registers $\$0, \dots, \$5$ hold $10, 11, 12, 13, 14, 15$. The instruction PUSHJ $\$2$,Sub saves $10, 11$ and $X = 2$. The callee has rL $= 6 - 2 - 1 = 3$ and its registers $\$0, \$1, \$2$ hold $13, 14, 15$. The old $\$2 = 12$ is not passed. If the callee changes $\$0$ to $99$ and runs POP $1$,$0$, the caller has rL $= 3$ and $\$0, \$1, \$2$ hold $10, 11, 99$. With POP $0$,$0$ instead, the caller has rL $= 2$, and $\$0, \$1$ hold $10, 11$.

The stack is useful because a call cannot damage the registers of its caller, as the next theorem states.

**Theorem P7.4.47 (frames are preserved).** Let PUSHJ $\$X$,Sub run in a state with rL $= l > X$ and local registers $a_0, \dots, a_{l-1}$. Suppose the run of Sub ends with the POP that matches this PUSHJ, with $k = 1$ and with the register $\$0$ of the callee holding $v$ at that moment. Then after the POP, rL $= X + 1$, the registers $\$0, \dots, \$(X-1)$ hold $a_0, \dots, a_{X-1}$, the register $\$X$ holds $v$, and the program counter is $\text{rJ} + 4\,\text{YZ}$, where rJ is the value at the moment of the POP. POP does not restore rJ, and every PUSHJ of the callee changes it. So this value of rJ is the address after the PUSHJ only if rJ holds at the POP the value that it had when the callee started: the callee runs no PUSHJ and no PUT to rJ, or it saves rJ with GET and puts it back with PUT before the POP.

*Proof.* The idea is that matched calls and returns nest like brackets. The stack is a last in first out structure, and a POP removes the top entry. Between the PUSHJ and its matching POP, every other PUSHJ adds an entry and every POP removes one, and by the matching the stack is the same as after the given PUSHJ when the matching POP runs. So the top entry at that moment is the one that this PUSHJ made, with the saved $a_0, \dots, a_{X-1}$ and the number $X$. The rules of POP then give the values of the claim. A run of Sub cannot change the saved registers, because no instruction reads or writes a saved entry. The last sentence follows from the rule of PUSHJ that rJ is $a + 4$ when the callee starts.

One thing the stack does not save is rJ, and a procedure that calls another is the case in which this matters.

**Theorem P7.4.48 (the return address).** Let a procedure A run a PUSHJ for a procedure B, and let the instruction after that PUSHJ be POP $0$,$0$. Let A not save and restore rJ. Then the POP does not return to the caller of A.

*Proof.* The PUSHJ in A sets rJ to the address $r$ of the instruction that follows it, and this address is in A. The procedure B returns, and B does not change rJ unless it runs a PUSHJ. So when A runs its POP, rJ $= r$ and the POP jumps to $r$, which is in A, and not to the address with which A was called. If B runs a PUSHJ, rJ is an address in B, which is no better.

The remedy is a pair of special instructions: GET $\$k$,rJ copies rJ in a local register, and PUT rJ,$\$k$ copies it back. Each costs $\upsilon$. A procedure that runs a PUSHJ keeps rJ in a local register below the one of the PUSHJ, and it puts it back before its POP.

**Example P7.4.49.** This is the remedy in code. A calls B:

| step | instruction | effect |
|---|---|---|
| 1 | GET $\$2$,rJ | $\$2 \leftarrow$ the address with which A was called |
| 2 | PUSHJ $\$3$,B | rJ $\leftarrow$ the address of step 3 |
| 3 | PUT rJ,$\$2$ | rJ is the return address of A again |
| 4 | POP $0$,$0$ | back to the caller of A |

Without steps 1 and 3, step 4 would follow the PUSHJ at once, rJ would be the address of step 4 itself, and the POP would jump back to itself, and not to the caller of A. With the two steps, rJ holds the return address of A again at step 4.

Lean: no model of the register stack exists in the project. The MIX counterpart is the register J, which holds one return address and is set by every jump taken. The Lean model of MIX has the field `j` of `TAOCP.MIX.State`. A model of the stack of MMIX would have a list of saved entries in the state and the two functions PUSHJ and POP of this section.

### Examples

**A two level call.** Let rL $= 4$ with $\$0, \$1, \$2, \$3 = 5, 6, 7, 8$. The instruction PUSHJ $\$1$,F saves $5$ and $X = 1$, and the callee has rL $= 2$ with $\$0 = 7$ and $\$1 = 8$. Let F write $\$4$ with $9$. The registers $\$2$ and $\$3$ become $0$ and rL becomes $5$. Then F runs PUSHJ $\$1$,G. It saves $7$ and $X = 1$, and G has rL $= 5 - 1 - 1 = 3$ with $\$0, \$1, \$2 = 0, 0, 9$. When G ends with POP $1$,$0$ and the value $v$ in its $\$0$, the registers of F come back with rL $= 2$, $\$0 = 7$ and $\$1 = v$. When F ends with POP $1$,$0$, the main program has rL $= 2$, $\$0 = 5$ and $\$1$ holds the result of F. This return to the main program needs rJ: since F runs a PUSHJ, it must save rJ with GET before the call of G and put it back with PUT before its own POP (P7.4.48). The trace follows the registers only and leaves these two steps out.

**The cost of a call.** A call of a leaf function, one that runs no PUSHJ, costs $\upsilon$ for the PUSHJ and $3\upsilon$ for the POP, so $4\upsilon$ without the body. A function that calls others also runs one GET and one PUT for rJ, and it costs $6\upsilon$ without the body.

### Exercises

Exercises 1, 2, 4, 5 and 9 are computations with the formats and with PUSHJ and POP. Exercise 3 generalises the loop theorem, exercise 6 tests the proof of the theorem on frames, and exercises 7 and 8 concern rJ and the value returned by POP.

1. [10] Give the tetra of BZ $\$3$ that jumps $5$ instructions forward and the tetra of BN $\$2$ that jumps $1$ instruction back. The code of BN is $\#40$.
2. [15] Give the cost of the closing branch of a loop of $n = 1, 2, 3, 10$ passes for BNZ and for PBNZ.
3. [M20] A loop is closed by a branch that is taken in $t$ of its $n$ passes, with $0 \le t \le n$. Give the cost of the branch for B$xx$ and for PB$xx$ as functions of $t$ and $n$, and say when the probable branch is better.
4. [15] With rL $= 7$, what is the rL of the callee after PUSHJ $\$3$,Sub? Which old register is the new $\$0$? What is rL of the caller after POP $1$,$0$ and after POP $0$,$0$?
5. [15] The main program has $\$0, \$1, \$2$ and rL $= 3$ and runs PUSHJ $\$0$,Sub. Which registers does it keep and which does the callee see?
6. [M20] Prove the first claim of the theorem on frames for two nested calls A, B, C: A calls B and B calls C, and both return by POP $1$,$0$. Show that the registers of A are the same before the call of B and after it.
7. [20] A procedure A calls B twice, saves rJ once before the first call, and ends with POP $0$,$0$. Show with the model that the second call of B returns correctly even if A does not put rJ back between the two calls, and that A must put it back before its POP.
8. [20] A function returns an error by POP $1$,$0$ and a success by POP $1$,$1$. Write the lines after the PUSHJ in the caller so that the success skips one instruction.
9. [10] Give the number of bytes that a BZ can reach forward and backward.

### Lean

No Lean file models MMIX. A model would add to the MIX model a list of saved entries in the state and the two functions PUSHJ and POP of P7.4.45; the theorem on frames would then be proved by induction on the length of a run in which each PUSHJ has a matching POP.

### Notes and history

MIX has one register J for a return address, and a subroutine of MIX must store it in its own code. MMIX replaces this by the register stack: the machine, not the program, moves the registers of the caller. What remains for the programmer is rJ, as P7.4.48 shows. Guessing branches is a feature of fast machines, and it is the reason for the two forms of each branch; the cost model of the chapter keeps only its main effect.
