---
title: Instructions and their cost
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
## Instructions and their cost

### Statement

MMIX keeps its instructions uniform: each is a tetra of memory, cut into four bytes. This section asks what each byte means, what the arithmetic instructions compute in the corner cases, and what each group costs in $\upsilon$ and $\mu$.

**Definition P7.4.16 (the instruction word).** An *instruction* is a tetra $\text{OP}\cdot 2^{24} + X\cdot 2^{16} + Y\cdot 2^{8} + Z$, where the four bytes OP, X, Y and Z are numbers from $0$ to $255$. The byte OP is the *operation code*. In the usual instruction the byte X names the register $\$X$ that gets the result, and the bytes Y and Z name the registers $\$Y$ and $\$Z$ that give the operands. Most operation codes come in pairs: the *immediate form* has the operation code of the first form plus $1$, and takes the *number* Z, a constant from $0$ to $255$, as second operand instead of the register $\$Z$.

Some instructions use the bytes in another way. The wyde instructions SETH, SETMH, SETML, SETL, INCH, INCMH, INCML and INCL, and the branches, use YZ as a $16$ bit number. The jump JMP uses XYZ as a $24$ bit number.

**Example P7.4.17.** ADD has the code $\#20$ and SUB has the code $\#24$. The instruction ADD $\$1,\$2,\$3$ is the tetra $\#20010203$. The instruction ADDI $\$1,\$2,3$ adds the constant $3$ and is $\#21010203$. The instruction SUBI $\$5,\$5,1$ is $\#25050501$.

**Example P7.4.18.** Some names are shorthand for other instructions. The instruction SET $\$3,\$4$ is a name for OR $\$3,\$4,0$, in the immediate form ORI with the code $\#C1$. Its tetra is $\#C1030400$. The instruction SETL $\$2,\#1234$ has the code $\#E3$ and is $\#E3021234$. The instruction LDO $\$1,\$2,8$ loads from the address $\$2 + 8$ and has the code $\#8D$ in the immediate form, so it is $\#8D010208$.

**Theorem P7.4.19 (decoding).** Every tetra is the instruction of exactly one quadruple (OP, X, Y, Z). The four bytes are $\lfloor w / 2^{24} \rfloor$, $\lfloor w / 2^{16} \rfloor \bmod 256$, $\lfloor w / 2^{8} \rfloor \bmod 256$ and $w \bmod 256$.

*Proof.* Decoding is reading the digits of $w$ in base $256$ (P7.1.1). Each $w$ with $0 \le w < 2^{32}$ has exactly one representation with $4$ digits, and the digits are those of the formulas.

Lean: no model. The MIX counterpart is `TAOCP.MIX.Word.decode` with the structure `TAOCP.MIX.Instr`. A model of MMIX would have a structure with four bytes, and a decode function with this theorem.

**Definition P7.4.20 (the groups).** The instructions that this volume uses fall into these groups. A *load* ($\text{LDB}$, $\text{LDW}$, $\text{LDT}$, $\text{LDO}$, their unsigned forms, and LDA) puts a value of memory, or an address, in $\$X$. A *store* (STB, STW, STT, STO, and the unsigned forms) puts the register $\$X$ in memory. The address of a load or of a store is $\$Y + \$Z$ or $\$Y + Z$ in the immediate form. The *arithmetic* group has ADD, SUB, MUL, DIV, the unsigned forms ADDU, SUBU, MULU and DIVU, NEG, and the four forms $2$ADDU, $4$ADDU, $8$ADDU and $16$ADDU. The *shift and logic* group has SL, SLU, SR, SRU, AND, OR, XOR, ANDN, ORN, NAND, NOR and NXOR. The *compare and select* group has CMP, CMPU, and the two families CSxx (conditional set) and ZSxx (zero or set), with xx one of N, Z, P, NN, NZ, NP, OD and EV. The *wyde* group is the eight instructions of P7.4.16. The *branch* group has the branches BN to BEV, the probable branches PBN to PBEV, JMP, GO and GETA. The *subroutine* group has PUSHJ, PUSHGO and POP. The *special* group has GET and PUT. Floating point, the trap instructions and the other instructions do not appear in this volume.

The programs of the next sections are compared by their cost, so the cost needs a fixed table.

**Definition P7.4.21 (the cost).** The cost of a run is a pair, a number of $\upsilon$ and a number of $\mu$. The table gives the cost of each instruction, with no stall and no cache miss.

| instruction | cost |
|---|---|
| load (LDB to LDOU) | $\mu + \upsilon$ |
| store (STB to STOU) | $\mu + \upsilon$ |
| LDA, ADD, SUB, NEG and the unsigned forms, $2$ADDU to $16$ADDU | $\upsilon$ |
| SL, SLU, SR, SRU, AND, OR, XOR and the others of the logic group | $\upsilon$ |
| CMP, CMPU, CSxx, ZSxx | $\upsilon$ |
| SETH to INCL, GETA, GET, PUT | $\upsilon$ |
| MUL, MULU | $10\upsilon$ |
| DIV, DIVU | $60\upsilon$ |
| branch BN to BEV, taken | $3\upsilon$ |
| branch BN to BEV, not taken | $\upsilon$ |
| probable branch PBN to PBEV, taken | $\upsilon$ |
| probable branch PBN to PBEV, not taken | $3\upsilon$ |
| JMP, PUSHJ | $\upsilon$ |
| GO, PUSHGO, POP | $3\upsilon$ |

The fetch of an instruction costs nothing in this model. A run costs the sum of the costs of the instructions that it executes. The two units are not compared, so a statement of cost is a pair, such as $4\upsilon + 2\mu$.

**Example P7.4.22.** The block LDO $\$1,\$0,0$, $2$ADDU $\$1,\$1,\$1$, ADDI $\$1,\$1,1$, STO $\$1,\$0,8$ loads $x$ from the address in $\$0$, forms $3x$ and $3x + 1$, and stores it in the next octa. It costs $(\mu + \upsilon) + \upsilon + \upsilon + (\mu + \upsilon) = 4\upsilon + 2\mu$.

**Example P7.4.23.** A block with one MUL and one DIV and nothing else costs $70\upsilon$. If the factor and the divisor are powers of two, the shifts SLI and SRI do the same work and cost $2\upsilon$ for the pair.

The arithmetic instructions need exact meanings, above all when a result does not fit in 64 bits.

**Definition P7.4.24 (signed addition).** The instruction ADD $\$X,\$Y,\$Z$ reads $\$Y$ and $\$Z$ as signed values, forms the integer sum $s$, and puts in $\$X$ the octa $s \bmod 2^{64}$. If $s$ is not in $[-2^{63}, 2^{63})$, the instruction also sets the overflow flag V in rA. The instruction ADDU does the same without the flag. SUB and SUBU are the same for the difference.

Overflow can be read off the signs alone.

**Theorem P7.4.25 (overflow).** ADD has an overflow if and only if the two operands have the same sign and the sum has the other sign. If the operands have opposite signs, or one operand is $0$, there is no overflow. When there is an overflow, the signed value of the result is $s - 2^{64}$ if $s \ge 2^{63}$ and $s + 2^{64}$ if $s < -2^{63}$.

*Proof.* The idea is to split on the signs of the operands. Let $y$ and $z$ be in $[-2^{63}, 2^{63})$. If $y \ge 0 > z$ then $-2^{63} \le z \le y + z \le y < 2^{63}$, and the case $z \ge 0 > y$ is the same. So a sum of opposite signs does not overflow. If $y, z \ge 0$ then $s \ge 0$ so $s \ge -2^{63}$, and the overflow is $s \ge 2^{63}$. In this case $s \le 2^{64} - 2$ so the octa $s$ has the signed value $s - 2^{64} < 0$. The case $y, z < 0$ is the mirror: $s \le -2$, the overflow is $s < -2^{63}$ and $s \ge -2^{64}$, so the value of the octa is $s + 2^{64} \ge 0$. In both cases the result has the sign opposite to the operands.

**Example P7.4.26.** Take $y = 2^{63} - 1$ and $z = 1$. The sum $2^{63}$ is not in the range, so ADD gives the octa $\#8000000000000000$, the signed value $-2^{63}$, and sets V. ADDU gives the same octa and does not set V. With $y = -2^{63}$ and $z = -1$ the sum is $-2^{63} - 1$ and the result is $2^{63} - 1$ with V set.

A product needs up to 128 bits, so MULU has to put the part that does not fit somewhere.

**Definition P7.4.27 (multiplication).** MUL forms the product of the signed values and keeps the octa $p \bmod 2^{64}$, with the flag V if $p$ is not in the signed range. MULU forms the product of the unsigned values, an integer below $2^{128}$. It puts the low octa $p \bmod 2^{64}$ in $\$X$ and the high octa $\lfloor p / 2^{64} \rfloor$ in the special register rH.

**Example P7.4.28.** The instruction MULU of $2^{63}$ and $4$ has $p = 2^{65}$, so $\$X = 0$ and rH $= 2$. The instruction MULU of $2^{64} - 1$ with itself has $p = 2^{128} - 2^{65} + 1$, so $\$X = 1$ and rH $= \#FFFFFFFFFFFFFFFE$.

Conventions for the sign of a remainder differ, so DIV must be pinned down.

**Definition P7.4.29 (division).** Let $y$ and $z$ be signed values with $z \ne 0$. DIV $\$X,\$Y,\$Z$ puts $q = \lfloor y / z \rfloor$ in $\$X$ and $r = y - qz$ in the special register rR. If $z = 0$, it puts $0$ in $\$X$ and $y$ in rR, and it sets the flag D in rA. If $y = -2^{63}$ and $z = -1$, the quotient $2^{63}$ does not fit and the result wraps to $-2^{63}$ with the flag V. The register rR is read with GET.

DIV uses floor division, and that fixes the sign of the remainder.

**Theorem P7.4.30 (the remainder).** For $z \ne 0$ the numbers $q$ and $r$ of DIV satisfy $y = qz + r$. If $z > 0$ then $0 \le r < z$. If $z < 0$ then $z < r \le 0$.

*Proof.* The remainder is the fractional part of $y/z$ times $z$. The identity is the definition of $r$. Let $t = y / z$ as a rational number, so $q \le t < q + 1$. Then $r = y - qz = z(t - q)$ and $0 \le t - q < 1$. If $z > 0$ this gives $0 \le r < z$. If $z < 0$ it gives $z < r \le 0$.

**Example P7.4.31.** The four sign combinations show that the remainder takes the sign of the divisor.

| $y$ | $z$ | $q$ | rR |
|---|---|---|---|
| $13$ | $4$ | $3$ | $1$ |
| $-13$ | $4$ | $-4$ | $3$ |
| $13$ | $-4$ | $-4$ | $-3$ |
| $-13$ | $-4$ | $3$ | $-1$ |

**Definition P7.4.32 (shifts, comparison, selection).** SL shifts $\$Y$ left by the amount $\$Z$ (or the constant Z), and it sets V if the signed value changes. SLU does the same without the flag. SRU shifts right and fills with zero bits, so it divides an unsigned value by $2^k$ and drops the remainder. SR shifts right and copies the top bit, so it computes $\lfloor y / 2^k \rfloor$ of the signed value. CMP puts $-1$, $0$ or $1$ in $\$X$ when the signed value $\$Y$ is less than, equal to or greater than $\$Z$. CSxx $\$X,\$Y,\$Z$ puts $\$Z$ in $\$X$ if $\$Y$ has the property xx (for example negative for N, zero for Z), and it does nothing otherwise. ZSxx is the same, but it puts $0$ in $\$X$ when the property fails. The forms $2$ADDU, $4$ADDU, $8$ADDU and $16$ADDU compute $k \cdot \$Y + \$Z$ for $k = 2, 4, 8, 16$.

**Example P7.4.33.** Selection can replace a branch. The two instructions CMP $\$2,\$0,\$1$ and CSN $\$0,\$2,\$1$ set $\$0$ to the larger of $\$0$ and $\$1$. If $\$0 < \$1$ the comparison gives $-1$ and CSN copies $\$1$. In the other cases $\$0$ stays. The cost is $2\upsilon$ for all data, with no branch.

**Example P7.4.34.** Scaled addition replaces a multiplication. To multiply $x$ by $13$ without MUL, use $8$ADDU $\$1,\$0,\$0$ for $9x$ and then $4$ADDU $\$1,\$0,\$1$ for $4x + 9x = 13x$. The cost is $2\upsilon$, and MULI $\$1,\$0,13$ costs $10\upsilon$.

A register is 64 bits wide but an instruction carries only 16, so a constant must be built wyde by wyde.

**Theorem P7.4.35 (constants).** Every octa $v$ can be put in a register by at most four wyde instructions. If $k$ of the four wydes of $v$ are not zero and $v \ne 0$, then $k$ instructions are enough. For $v = 0$ one instruction is enough.

*Proof.* Build $v$ from its highest nonzero wyde down. Write $v = w_3 2^{48} + w_2 2^{32} + w_1 2^{16} + w_0$ with $0 \le w_i < 2^{16}$. The instructions SETH, SETMH, SETML and SETL put $w \cdot 2^{48}$, $w \cdot 2^{32}$, $w \cdot 2^{16}$ and $w$ in the register and clear all the other bits. The instructions INCH, INCMH, INCML and INCL add the same quantities. Take the highest nonzero wyde and use its SET form. Add each lower nonzero wyde with its INC form. The wydes have disjoint bit positions, so the sums do not carry and the result is $v$. If all wydes are zero, SETL with $0$ gives $v = 0$.

**Example P7.4.36.** The octa $\#00FF000000001234$ has two nonzero wydes. SETH $\$1,\#00FF$ and INCL $\$1,\#1234$ build it in $2\upsilon$. The octa $\#DEADBEEFCAFEF00D$ has four nonzero wydes and needs four instructions, $4\upsilon$.

Lean: no model of MMIX exists in the project. The nearest declarations are of MIX: `TAOCP.MIX.Instr.time` is a function from an instruction to its time in units, the counterpart of the table above, and `TAOCP.MIX.Word.addInt` and `TAOCP.MIX.Word.mul` are the counterparts of the addition and of the product.

### Examples

**A cost count.** The statement "sum the octas at $a$, $a+8$ and $a+16$ into $\$1$", with $a$ in $\$0$, can be written as LDO $\$1,\$0,0$, LDO $\$2,\$0,8$, ADD $\$1,\$1,\$2$, LDO $\$2,\$0,16$, ADD $\$1,\$1,\$2$. It has three loads and two additions, so its cost is $3(\mu + \upsilon) + 2\upsilon = 5\upsilon + 3\mu$.

**Shifts and division.** To divide a nonnegative $x$ by $8$, SRUI $\$1,\$0,3$ costs $\upsilon$. DIVI $\$1,\$0,8$ gives the same quotient for $x \ge 0$ and costs $60\upsilon$. For a negative $x$ the instruction SRI gives $\lfloor x/8 \rfloor$, which is what DIV gives. SRUI gives a huge positive number, because the sign bit is not copied.

### Exercises

Exercises 1 to 3, 6 to 8 and 10 are short computations with the encoding, the cost table and the arithmetic rules. Exercises 4, 5 and 9 prove statements beside the theorems on the remainder, on overflow and on constants, and exercise 11 asks what NEG does at the one input where it overflows.

1. [10] Write the tetras of SUB $\$7,\$8,\$9$ and of SUBI $\$7,\$8,9$.
2. [10] Decode the tetra $\#8D010208$. Which instruction is it?
3. [15] Give the quotient and rR for DIV with $(y, z) = (-7, 2)$, $(7, -2)$ and $(-7, -2)$.
4. [M20] Prove that for $z < 0$ the remainder of DIV satisfies $z < r \le 0$, by the identity $r = z(t - q)$ of the proof above.
5. [M20] Prove that SUB of $z$ from $y$ overflows if and only if $y$ and $z$ have opposite signs and the difference has the sign of $z$. Use the theorem on ADD.
6. [15] Give $\$X$ and rH after MULU of $2^{64} - 1$ by $2$.
7. [15] Write multiplication by $7$ and by $25$ with two instructions each, and say what they cost.
8. [20] Give the shortest list of instructions that builds $\#0001000200030004$, $\#DEADBEEF00000000$ and $0$.
9. [M25] Prove that the proof of the theorem of constants uses one instruction for each nonzero wyde, and that no list of the eight instructions SETH to INCL that starts with a SET form and has fewer instructions builds $v$. Hint: show that one instruction raises the number of nonzero wydes by at most $1$.
10. [15] Give the cost of LDO, ADD, MULI, STO as one block, and the cost of the same block with DIVI in place of MULI.
11. [20] Write abs$(x)$ for $\$0$ with two instructions, using NEG and CSN. Explain what happens for $x = -2^{63}$.

### Lean

No Lean file models MMIX, so none of the claims above is proved formally. A model would follow the MIX files for the instruction structure, the operations and the timing.

### Notes and history

With four bytes and immediate forms every instruction has the same size and the same fields, which is why decoding is so simple. The two units $\upsilon$ and $\mu$ keep the cost of operations apart from the cost of memory, since a memory access typically takes longer than an operation on registers. Division by $2^k$ with a shift, products by small constants with $2$ADDU to $16$ADDU and selection without a branch are the usual tools of a programmer of this machine.
