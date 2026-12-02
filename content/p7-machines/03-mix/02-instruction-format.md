---
title: Instruction format and timing
follows: "1.3.1"
sources: [Knu97]
reads_with: []
requires: [P1, P7.1, P7.2, P7.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Instruction format and timing

### Statement

An instruction of MIX is a word of the memory, so program and data share the same cells, and the step function must decode a word before it can run it: cut it into parts, compute the cell it uses, and find its group, which fixes its time.

**Definition P7.3.18 (the instruction word).** The word $+\,|\,a_1\,|\,a_2\,|\,I\,|\,F\,|\,C$ or $-\,|\,a_1\,|\,a_2\,|\,I\,|\,F\,|\,C$ is the instruction with the *address* $\pm AA$ where $AA = a_1 b + a_2$, the *index specification* $I$, the *modification* $F$ and the *operation code* $C$. In the field notation of P7.1, $\pm AA$ is the field $(0:2)$, $I$ is $(3:3)$, $F$ is $(4:4)$ and $C$ is $(5:5)$.

Lean: `TAOCP.MIX.Instr` is the structure with `sign`, `aa`, `i`, `f` and `c`. The functions are `TAOCP.MIX.Word.decode` and `TAOCP.MIX.Instr.encode`, the signed address is `TAOCP.MIX.Instr.addr`, and `TAOCP.MIX.Instr.mk'` builds an instruction from a signed address.

**Example P7.3.19.** With $b = 64$ the instruction that loads A from the cell $2000 + \text{rI2}$ with the field $(0:3)$ has $AA = 2000 = 31 \cdot 64 + 16$, $I = 2$, $F = 8 \cdot 0 + 3 = 3$ and $C = 8$. Its word is $+\,|\,31\,|\,16\,|\,2\,|\,3\,|\,8$. In the listings of this chapter it is written LDA $2000,2(0:3)$: the name, the address, the index after a comma, and the field in parentheses, with the index left out when it is $0$ and the field left out when it is the usual one for the instruction.

**Example P7.3.20.** The instruction that stores X into the field $(2:2)$ of the cell $-100 + \text{rI4}$ has $AA = 100 = 1 \cdot 64 + 36$, the sign $-$, $I = 4$, $F = 8 \cdot 2 + 2 = 18$ and $C = 31$. Its word is $-\,|\,1\,|\,36\,|\,4\,|\,18\,|\,31$.

**Theorem P7.3.21 (decode and encode).** Every word is the encoding of its decoding. Every instruction whose parts fit in their bytes, that is $AA < b^2$, $I < b$, $F < b$ and $C < b$, is the decoding of its encoding.

*Proof.* Encoding and decoding are the two directions of writing a number below $b^2$ with two digits in radix $b$. The encoding writes $AA$ as the two bytes $\lfloor AA / b \rfloor$ and $AA \bmod b$, and the other parts as bytes. The decoding forms $a_1 b + a_2$ again, and the identity $b \lfloor AA / b \rfloor + (AA \bmod b) = AA$ of the division gives back $AA$. The bytes $I$, $F$ and $C$ are copied. For a word, the decoding gives $a_1 b + a_2$, and dividing by $b$ gives $a_1$ and the remainder $a_2$, because $a_2 < b$. The sign is copied in both directions. $\square$

Lean: `TAOCP.MIX.Word.encode_decode` and `TAOCP.MIX.Instr.decode_encode` with the four hypotheses above.

Adding an index register to the address lets one instruction walk along a table.

**Definition P7.3.22 (the effective address).** Let $i = I$. The *effective address* of the instruction is $M = \pm AA + \text{rI}_i$ when $1 \le i \le 6$, and $M = \pm AA$ when $i = 0$. The sum must have a magnitude below $b^2$, and $i \le 6$. The model stops with the fault *index* if one of the two fails. A memory instruction needs $0 \le M \le 3999$, and the model stops with the fault *address* if it fails.

Lean: `TAOCP.MIX.State.effAddr`, `TAOCP.MIX.State.readCell` and `TAOCP.MIX.State.writeCell`, with the faults `TAOCP.MIX.Fault.index` and `TAOCP.MIX.Fault.address`.

**Example P7.3.23.** The instruction $+\,|\,15\,|\,40\,|\,3\,|\,5\,|\,8$ has $AA = 15 \cdot 64 + 40 = 1000$ and $I = 3$. With rI3 $= +104$ the address is $M = 1104$. With rI3 $= -104$ the address is $M = 896$. With $I = 0$ the address is $1000$ for any rI3.

**Example P7.3.24.** With rI2 $= -30$ the instruction LDA $20,2$ has $M = -10$. The cell $-10$ does not exist, so the model stops with the fault *address*. In the same machine ENTA $20,2$ has $M = -10$ and does no memory access, so it sets A to $-10$ and does not fault.

Most codes come in groups of eight, one per register, so a remainder names the register.

**Definition P7.3.25 (the register code).** The operation codes $8$ to $15$ are the loads LDA, LD1 to LD6, LDX in this order. The codes $16$ to $23$ are the negative loads, $24$ to $31$ are the stores of the same registers, $40$ to $47$ are the jumps on a register, $48$ to $55$ are the address transfers INC, DEC, ENT and ENN, and $56$ to $63$ are the comparisons. In each of these groups the register is determined by $C \bmod 8$: the value $0$ is A, the values $1$ to $6$ are I1 to I6 and the value $7$ is X.

Lean: `TAOCP.MIX.Reg.ofOffset` maps $C \bmod 8$ to the register, and `TAOCP.MIX.State.exec` dispatches on $\lfloor C / 8 \rfloor$.

**Example P7.3.26.** The code $26$ has $\lfloor 26 / 8 \rfloor = 3$, a store, and $26 \bmod 8 = 2$, so it is ST2. The code $63$ has $63 \bmod 8 = 7$ in the comparison group, so it is CMPX. The code $48$ is in the transfer group with $48 \bmod 8 = 0$, so it is one of INCA, DECA, ENTA and ENNA, chosen by $F = 0, 1, 2, 3$.

**Theorem P7.3.27 (load by field).** Let the cell $M$ hold the word $w$ and let the field be $(L:R)$. The instruction LD$r$ with this field puts into the register $r$ the word whose magnitude is the field magnitude of $w$, right justified, and whose sign is the sign of $w$ if $L = 0$ and $+$ otherwise. The instruction LD$r$N puts the same magnitude with the opposite sign. For an index register the instruction needs the bytes $1$ to $3$ of the result to be zero.

*Proof.* A load extracts a field and right justifies it, so the claim is the definition of load in P7.1 with the rule of the negative load. The magnitude is $\lfloor |w| / b^{5-R} \rfloor \bmod b^{\ell}$ by the theorem on fields, and a value below $b^{\ell}$ is a row of the bytes $b_f \dots b_R$ with zero bytes to the left. If $\ell \le 2$ these zero bytes include the bytes $1$ to $3$ of the register. $\square$

Lean: `TAOCP.MIX.Word.load` with `TAOCP.MIX.Word.mag_load`, `TAOCP.MIX.Word.sign_load` and `TAOCP.MIX.Word.value_load`. The model executes it in `TAOCP.MIX.State.execLoad` and stops with the fault *register* when an index register would get a non-zero byte $1$ to $3$.

**Example P7.3.28.** The cell holds $-\,|\,17\,|\,0\,|\,5\,|\,63\,|\,2$. LDA with $(2:4)$ puts $+\,|\,0\,|\,0\,|\,0\,|\,5\,|\,63$ in A: the bytes $0, 5, 63$ right justified, the sign plus because $L = 2$. The value is $383$. LDA with $(0:2)$ gives $-\,|\,0\,|\,0\,|\,0\,|\,17\,|\,0$ with the value $-1088$. LDAN with $(0:2)$ gives $+\,|\,0\,|\,0\,|\,0\,|\,17\,|\,0$.

**Example P7.3.29.** LD1 with $(4:5)$ on the same cell puts $+\,|\,63\,|\,2$ in I1, the value $63 \cdot 64 + 2 = 4034$. LD1 with $(1:5)$ would need the bytes $17, 0, 5$ of the register to be zero, and they are not, so the model stops with the fault *register*.

**Theorem P7.3.30 (store by field).** The instruction ST$r$ with the field $(L:R)$ puts the $\ell$ low bytes of the register into the field of the cell, and it puts the sign of the register in the sign of the cell only if $L = 0$. No other part of the cell changes. STZ stores a word of zeros in the same way. STJ is ST of the register J with the sign plus, and the default field of STJ is $(0:2)$.

*Proof.* A store moves bytes the other way and leaves the rest of the cell alone, so the claim is the theorem on store of P7.1 applied to the word of the register. For STJ, J holds two bytes, so the word of J has the bytes $1$ to $3$ equal to zero, and the field $(0:2)$ takes its low bytes $b_4, b_5$ into the bytes $1$ and $2$ of the cell, which is the address part of an instruction. $\square$

Lean: `TAOCP.MIX.Word.store`, with `TAOCP.MIX.Word.mag_store`, `TAOCP.MIX.Word.sign_store`, `TAOCP.MIX.Word.store_high`, `TAOCP.MIX.Word.store_low` and `TAOCP.MIX.Word.load_store`. The model has `TAOCP.MIX.State.execStore`.

**Theorem P7.3.31 (multiplication).** Let $v$ be the value of the field $F$ of the cell $M$. The instruction MUL takes the product of the magnitudes $|a|\,|v|$, writes its high five bytes into A and its low five bytes into X. Both signs are the product of the sign of A and the sign of $v$, also for the product zero. No overflow is possible, because $|a|\,|v| \le (b^5 - 1)^2 < b^{10}$.

*Proof.* Division by $b^5$ splits the product into its two halves. Write $P = |a|\,|v|$. Then $P = qb^5 + r$ with $q = \lfloor P / b^5 \rfloor$ and $0 \le r < b^5$, and $q < b^5$ since $P < b^{10}$. A gets $q$ and X gets $r$. $\square$

Lean: `TAOCP.MIX.Word.mul` returns the pair and `TAOCP.MIX.State.execMul` executes it.

**Example P7.3.32.** A holds $+1073741823$ and the cell holds $+3$. The product is $3221225469 = 2 \cdot 64^5 + 1073741821$. So A gets $+2$ and X gets $+1073741821$. If the cell holds $-3$, both A and X get the sign minus.

**Theorem P7.3.33 (division).** Let the pair A, X have the magnitude $N = |a|\,b^5 + |x|$ and let the divisor have the value $v$. If $|v| > |a|$ the instruction DIV puts the quotient $\lfloor N / |v| \rfloor$ in A with the sign of the product of the sign of A and the sign of $v$, and it puts the remainder $N \bmod |v|$ in X with the sign of A. If $|v| \le |a|$ the quotient does not fit in a word. The model then sets OV and leaves A and X unchanged.

*Proof.* The test compares $N$ with $|v|\,b^5$. The claim is that $\lfloor N / |v| \rfloor < b^5$ exactly when $|a| < |v|$. If $|a| \le |v| - 1$ then $N \le (|v| - 1) b^5 + (b^5 - 1) < |v|\,b^5$, so the quotient is below $b^5$. If $|a| \ge |v|$ then $N \ge |v|\,b^5$, so the quotient is at least $b^5$. When the quotient fits, $N = q|v| + r$ with $0 \le r < |v|$ is the division with remainder. $\square$

Lean: `TAOCP.MIX.Word.div` returns `none` when the magnitude of the divisor is at most the magnitude of A, and `TAOCP.MIX.State.execDiv` then sets `ov`.

**Example P7.3.34.** A holds $-\,|\,0\,|\,0\,|\,0\,|\,0\,|\,2$, X holds $+\,|\,0\,|\,0\,|\,0\,|\,0\,|\,6$ and the divisor is $+7$. Then $N = 2 \cdot 64^5 + 6 = 2147483654 = 306783379 \cdot 7 + 1$. A becomes $-306783379$ (sign minus times plus) and X becomes $-1$ (the sign of A). If the divisor is $+2$ then $|v| \le |a|$, so OV goes on and A, X stay.

**Definition P7.3.35 (address transfer).** The instructions INC$r$ and DEC$r$ add $M$ to the register or subtract $M$ from it, as ADD and SUB do for A and X. The instructions ENT$r$ and ENN$r$ put $M$ or $-M$ in the register. For an index register the result must have a magnitude below $b^2$, or the model stops with the fault *register*. These instructions use $M$ as a number and do not read the memory.

Lean: `TAOCP.MIX.State.execEnter`, `TAOCP.MIX.State.addReg` and `TAOCP.MIX.State.enterReg`.

**Example P7.3.36.** ENT1 $4095$ is allowed and ENT1 $4096$ is a fault for $b = 64$, since $4096 = b^2$. INC1 $1$ on a register that holds $4095$ is also a fault. INCA $1$ on A $= 1073741823$ sets OV and leaves $+0$.

**Theorem P7.3.37 (the time of an instruction).** The time of an instruction of operation code $C$ and modification $F$ is given by this table, in units $u$.

| $C$ | instruction | time |
|---|---|---|
| $0$ | NOP | $1$ |
| $1, 2$ | ADD, SUB | $2$ |
| $3$ | MUL | $10$ |
| $4$ | DIV | $12$ |
| $5$ | NUM, CHAR ($F = 0, 1$) | $10$ |
| $5$ | HLT ($F = 2$) | $1$ |
| $6$ | shifts | $2$ |
| $7$ | MOVE | $1 + 2F$ |
| $8$ to $33$ | loads, negative loads, stores, STJ, STZ | $2$ |
| $34$ to $38$ | JBUS, IOC, IN, OUT, JRED | $1$ plus the wait of the device |
| $39$ | the jumps on OV and CI | $1$ |
| $40$ to $55$ | jumps on a register, address transfers | $1$ |
| $56$ to $63$ | comparisons | $2$ |

*Proof.* The table is the definition of the time of the machine. The definition of the model has the same cases in the same order. $\square$

Lean: `TAOCP.MIX.Instr.time`, with `TAOCP.MIX.Instr.time_load` (codes $8$ to $23$), `TAOCP.MIX.Instr.time_store` (codes $24$ to $33$), `TAOCP.MIX.Instr.time_cmp` (codes $56$ to $63$), `TAOCP.MIX.Instr.time_jump` (codes $34$ to $55$) and `TAOCP.MIX.Instr.time_move`. The model does not run the input and output instructions, so it does not model the wait, and the codes $34$ to $38$ have the time $1$ in the model.

**Example P7.3.38.** The three instructions LDA $1000$, MUL $1001$, STX $1002$ take $2 + 10 + 2 = 14$ units. The two instructions LDA $1000$ and ADD $1001$ take $4$. The pair ENTA $5$ and DIV $1000$ take $1 + 12 = 13$.

**Theorem P7.3.39 (time of a run).** The time of a run of $m$ steps is the sum of the times of the executed instructions, and the clock of the model adds the time of an instruction at its fetch. A step that faults has still added its time.

*Proof.* The time of a run is a sum over its steps, as in chapter 2, with the cost of a step taken from the table. The model adds `ins.time` to the clock before it runs the instruction, so a faulting instruction has been charged. $\square$

Lean: `TAOCP.MIX.State.step` adds the time at the head, and `TAOCP.MIX.State.run_add` splits a run in two runs.

### Examples

**Decode a word.** Take $b = 64$ and the word $+\,|\,2\,|\,0\,|\,3\,|\,13\,|\,24$. The address is $2 \cdot 64 + 0 = 128$, $I = 3$, $F = 13 = 8 \cdot 1 + 5$, so the field is $(1:5)$, and $C = 24$, which is STA. The instruction is STA $128,3(1:5)$. With rI3 $= 100$ it stores the magnitude of A into the cell $228$ and keeps the sign of that cell. Its time is $2u$.

**A line of code.** The block LD1 $50$, LDA $1000,1$, MUL $1000,1$, STA $1001,1$ with the cell $50$ holding $+3$ and the cells $1003$ and $1004$ holding $+6$ and $+7$ puts $3$ in I1. LDA loads the cell $1003$ ($+6$), MUL gives $6 \cdot 6 = 36$ in X and $0$ in A, STA stores A $= 0$ in the cell $1004$. The time is $2 + 2 + 10 + 2 = 16$. A reader who wants the product in the cell must store X, not A.

### Exercises

Exercises 1 to 4, 7, 8 and 10 apply the format, the addresses and the times to concrete words; Exercises 5, 6 and 9 prove facts of this section.

1. [10] Write the word of LD3 $500,1(1:2)$ for $b = 64$.
2. [10] Decode the word $+\,|\,1\,|\,2\,|\,0\,|\,5\,|\,26$.
3. [15] With rI2 $= -30$ and $b = 64$, what does the model do for LDA $20,2$, for ENTA $20,2$ and for LDA $-20,2$?
4. [15] Give the time of LDA $1000$, MUL $1001$, STA $1002$, STX $1003$.
5. [M20] Show that $F = 8L + R$ determines the pair $(L, R)$ for $0 \le L \le R \le 5$, and count the valid pairs and their largest code.
6. [M20] After a DIV that does not overflow, show that the dividend $N$ equals $q|v| + r$ and that $0 \le r < |v|$.
7. [15] A holds $+5 \cdot 64^4$ and the cell holds $+64$. Run MUL and give A and X.
8. [20] A holds $+0$, X holds $+1000$ and the cell holds $+64$. Run DIV and give A and X.
9. [M20] Show that LDA $m$ followed by STA $m$, both with the default field, leaves the cell $m$ unchanged.
10. [20] Which of ENT1 $5000$, ENT1 $4095$, INC1 $1$ with rI1 $= 4095$ is a fault, and why?

### Lean

The Lean model defines the instruction with its five parts, the encoding and decoding with their two inverse laws, the semantics of each group, and the time as a function of the instruction, charged before the instruction runs. The theorems on MUL and DIV are not proved in Lean, though the model defines both operations.

### Notes and history

The format with an address, an index, a modification and a code is the format of many machines of the period. The field specification $(L:R)$ is the feature of MIX that has no use on a binary machine. The times are in the units $u$ of TAOCP, and the same table serves all later analyses. The model leaves out the wait of the input and output.
