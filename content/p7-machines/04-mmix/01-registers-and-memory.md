---
title: Registers and memory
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
## Registers and memory

### Statement

The state of MMIX is its registers, its memory and its program counter. Three rules about them carry all later work: which general registers are real and which read as zero, how a number lies in memory, and how a short load becomes a 64 bit number.

Instructions need somewhere to keep their operands, and the first question is how many registers exist and what a program may do with them.

**Definition P7.4.1 (general registers).** MMIX has $256$ *general registers* $\$0, \$1, \dots, \$255$. Each holds an *octabyte*, a word of $64$ bits, that is a number $v$ with $0 \le v < 2^{64}$. Two special registers, rL and rG, split the general registers into three kinds. The registers $\$k$ with $k < \text{rL}$ are *local*. The registers with $\text{rL} \le k < \text{rG}$ are *marginal*. The registers with $k \ge \text{rG}$ are *global*. The machine keeps $\text{rL} \le \text{rG}$ and $32 \le \text{rG} \le 255$.

A program reads a local or global register as stored, and a marginal register as $0$. If an instruction writes a marginal register $\$k$, the machine first sets the registers $\$\text{rL}, \dots, \$(k-1)$ to $0$, then it sets rL to $k + 1$, and then it stores the value in $\$k$. Writing a global register changes only that register.

**Example P7.4.2.** The rule for a marginal write is the least obvious, so follow it on numbers. Let rL $= 3$ and rG $= 250$. The registers $\$0, \$1, \$2$ are local, the registers $\$3, \dots, \$249$ are marginal and the registers $\$250, \dots, \$255$ are global. A read of $\$7$ gives $0$. After the instruction that sets $\$5$ to $9$, rL is $6$, the registers $\$3$ and $\$4$ hold $0$ and $\$5$ holds $9$. A read of $\$7$ still gives $0$.

**Example P7.4.3.** Writes to the other two kinds leave rL alone. With rL $= 6$ and rG $= 250$, an instruction that writes $\$2$ does not change rL. An instruction that writes $\$255$ does not change rL either. The register $\$255$ is global for every rG up to $255$.

**Theorem P7.4.4 (the three kinds).** For every state the numbers $0, \dots, 255$ fall in exactly one of the three kinds. The number of local registers is rL, the number of global registers is $256 - \text{rG}$ and the number of marginal registers is $\text{rG} - \text{rL}$.

*Proof.* The three conditions $k < \text{rL}$, $\text{rL} \le k < \text{rG}$ and $\text{rG} \le k$ are exclusive and they cover all $k$, because $\text{rL} \le \text{rG}$. The counts of the numbers in $[0, \text{rL})$, $[\text{rL}, \text{rG})$ and $[\text{rG}, 255]$ are rL, $\text{rG} - \text{rL}$ and $256 - \text{rG}$. They add to $256$.

Lean: no model. A model would give the registers as a function from `Fin 256` to a 64 bit word, with rL and rG as fields of the state and a read function that returns zero in the marginal range.

**Definition P7.4.5 (special registers).** There are $32$ *special registers*. They are rA, rB, rC, rD, rE, rF, rG, rH, rI, rJ, rK, rL, rM, rN, rO, rP, rQ, rR, rS, rT, rU, rV, rW, rX, rY, rZ, rBB, rTT, rWW, rXX, rYY and rZZ. The instructions GET and PUT copy a special register to a general register and back. This chapter needs six: rA (the arithmetic status), rG and rL (the limits above), rH (the high half of a product), rJ (the return address of a call) and rR (the remainder of a division).

Of the rest, rO and rS describe the stack of registers in memory, and rW to rZZ serve the trap and interrupt mechanism; the programs of this volume use none of them.

Data outside the registers lives in memory, and the one question is how a multibyte number is laid out in it.

**Definition P7.4.6 (memory).** The memory of MMIX is a map from the *addresses* $0, 1, \dots, 2^{64} - 1$ to *bytes*, the numbers from $0$ to $255$. Write $M[a]$ for the byte at the address $a$. A *wyde* is $2$ bytes, a *tetra* is $4$ bytes and an *octa* is $8$ bytes. For $s \in \{1, 2, 4, 8\}$ and an address $a$, let $a' = a - (a \bmod s)$. The *unit of size $s$ at $a$* is the bytes $M[a'], M[a'+1], \dots, M[a'+s-1]$, and its value is
$$M_s[a] = \sum_{i=0}^{s-1} M[a'+i]\, 256^{\,s-1-i}.$$
The first byte has the highest weight; this order is *big endian*. The address $a'$ is the *aligned address* of the unit. A load or a store of size $s$ at $a$ uses the unit at $a'$; it does not fault when $a$ is not a multiple of $s$, because the machine ignores the low bits of the address.

**Example P7.4.7.** The byte order and the rounding of an address are both visible here. Store the octa $\#0102030405060708$ at the address $\#2000$. Then $M[\#2000] = 1$, $M[\#2001] = 2$, up to $M[\#2007] = 8$. The wyde at $\#2006$ is $\#0708 = 1800$. A load of a wyde at $\#2005$ uses the aligned address $\#2004$ and gives $\#0506 = 1286$. A load of a tetra at $\#2002$ uses $\#2000$ and gives $\#01020304 = 16909060$.

**Example P7.4.8.** Take $s = 4$ and $a = \#2007$. Then $a \bmod 4 = 3$, $a' = \#2004$ and $M_4[a] = 5 \cdot 256^3 + 6 \cdot 256^2 + 7 \cdot 256 + 8 = 84281096 = \#05060708$.

**Theorem P7.4.9 (alignment).** Let $s \in \{1, 2, 4, 8\}$. The units of size $s$ at the aligned addresses $0, s, 2s, \dots$ cover every byte exactly once. There are $2^{64}/s$ of them, so there are $2^{61}$ octas. If $s$ divides $t$, an aligned unit of size $t$ is the union of $t/s$ aligned units of size $s$. Two aligned units, of any sizes, are equal, nested or disjoint.

*Proof.* The idea is that the multiple of $s$ just below an address is unique. For a byte at $a$, the unit of size $s$ that holds it has the aligned address $a' = s\lfloor a/s \rfloor$, since $a' \le a < a' + s$. The only multiple of $s$ with this property is $a'$, so the byte is in one unit only. The count follows because $2^{64}$ is a multiple of $s$. If $s \mid t$ and $a'$ is a multiple of $t$, the units at $a', a'+s, \dots, a'+t-s$ are aligned of size $s$ and their bytes are $a', \dots, a'+t-1$. For the last claim, take the units $[p, p+s)$ and $[q, q+t)$ with $s \le t$ powers of two, $s \mid p$ and $t \mid q$. The first unit lies in the unit of size $t$ at $t\lfloor p/t \rfloor$, by the previous claim. That unit is either the second unit or it is disjoint from it, since two different aligned units of size $t$ are disjoint by the first claim.

Lean: no model. In a model of the memory as a function `UInt64 → UInt8` the theorem is a statement on `a - a % s`.

A register holds a bit pattern, and whether it is a negative number depends on how an instruction reads it.

**Definition P7.4.10 (signed values).** The octa $v$ with $0 \le v < 2^{64}$ has the *signed value* $v$ if $v < 2^{63}$ and $v - 2^{64}$ otherwise. This is the twos complement form of P7.1. The signed values are the integers from $-2^{63}$ to $2^{63} - 1$. The same rule for $n$ bytes gives the signed value $\text{sx}_n(v) = v - 2^{8n}[v \ge 2^{8n-1}]$ of a byte ($n = 1$), a wyde, a tetra and an octa.

The load instructions LDB, LDW, LDT and LDO load a byte, a wyde, a tetra and an octa, and they *sign extend*: the register gets the octa $\text{sx}_n(v) \bmod 2^{64}$. The instructions LDBU, LDWU, LDTU and LDOU do not extend: the register gets $v$. The store instructions STB, STW, STT and STO store the $n$ low bytes of the register. For $n < 8$ these four also set a flag in rA if the signed value of the register does not fit in $n$ bytes. The unsigned forms STBU, STWU and STTU do not set it.

**Example P7.4.11.** The byte $\#9C = 156$ has the signed value $156 - 256 = -100$. LDB puts $\#FFFFFFFFFFFFFF9C$ in the register, which is $2^{64} - 100$. LDBU puts $\#000000000000009C = 156$.

**Example P7.4.12.** The wyde $\#7FFF$ has the signed value $32767$ and the wyde $\#8000$ has the signed value $-32768$. The tetra $\#FFFFFFFF$ has the signed value $-1$.

The loads copy the sign bit upward; the theorem says that this is the one signed reading that is consistent modulo $2^{8n}$.

**Theorem P7.4.13 (sign extension).** For $v$ with $0 \le v < 2^{8n}$, the value $\text{sx}_n(v)$ is the only integer $x$ with $-2^{8n-1} \le x < 2^{8n-1}$ and $x \equiv v \pmod{2^{8n}}$. Also, $\text{sx}_n(v) \bmod 2^{64}$ is the octa whose bits $8n$ to $63$ all equal the bit $8n-1$ of $v$.

*Proof.* If $v < 2^{8n-1}$ then $x = v$ lies in the range and is congruent to $v$. Otherwise $x = v - 2^{8n}$ is in $[-2^{8n-1}, 0)$ and is congruent to $v$. Two integers of the range that differ by a multiple of $2^{8n}$ are equal, since the range has length $2^{8n}$. For the bits: if $v < 2^{8n-1}$, the top bit of $v$ is $0$ and the octa is $v$, whose bits above $8n - 1$ are $0$. Otherwise the octa is $2^{64} + v - 2^{8n}$, which is $v$ plus the number $2^{64} - 2^{8n}$ with the bits $8n$ to $63$ set, and $v$ has $0$ there. Its bit $8n - 1$ is $1$, and so are all the high bits.

A store followed by a load at the same place does not always return the register, and the theorem says when it does.

**Theorem P7.4.14 (store and load).** After STO of a register $r$ at an aligned address $a$, the instruction LDOU at $a$ gives $r$. After STB of $r$ at $a$, the instruction LDB at $a$ gives the octa $\text{sx}_1(r \bmod 256) \bmod 2^{64}$, and this octa equals $r$ if and only if the signed value of $r$ is in $[-128, 127]$.

*Proof.* STO writes the $8$ bytes of $r$ with the weights of P7.4.6, so the sum of the definition gives $r$ back. STB writes the byte $r \bmod 256$, and LDB reads it and extends it. By the previous theorem the loaded octa has the bits $8$ to $63$ equal to the bit $7$ of $r$. It equals $r$ exactly when the bits $7$ to $63$ of $r$ are all equal, that is, when $r \in [0, 127]$ or $r \in [2^{64} - 128, 2^{64} - 1]$, the octas with signed value in $[-128, 127]$.

Lean: no model of MMIX memory exists in the project. The MIX statement of the same kind is `TAOCP.MIX.Word.encode_decode`.

**Theorem P7.4.15 (a byte store).** Let $o$ be the octa at the aligned address $a'$ and let $a = a' + j$ with $0 \le j \le 7$. After STB of a register with low byte $\beta$ at $a$, the octa at $a'$ is $o - M[a]\,256^{7-j} + \beta\,256^{7-j}$, and the other octas are unchanged.

*Proof.* The store changes the one byte $M[a]$, and no other byte, to $\beta$. The octa at $a'$ is the sum of P7.4.6, in which the byte $M[a'+j]$ has the weight $256^{7-j}$. The sum changes by $(\beta - M[a])\,256^{7-j}$. By the theorem of alignment no other octa contains the byte $a$, so none changes.

### Examples

**A register map.** Only a marginal write changes rL. Let rL $= 4$ and rG $= 254$, and run three instructions. The first sets $\$6$ to $1$. The register $\$6$ is marginal, so $\$4$ and $\$5$ become $0$, rL becomes $7$ and $\$6 = 1$. The second sets $\$2$ to $5$. The register $\$2$ is local, so rL stays $7$. The third sets $\$254$ to $7$. The register $\$254$ is global, so rL stays $7$. The final state has rL $= 7$. The local registers $\$0$, $\$1$ and $\$3$ hold their old values, $\$2 = 5$, $\$4 = \$5 = 0$ and $\$6 = 1$.

**A memory map.** The byte order, a signed load and P7.4.15 meet in one run. Store the octa $\#0123456789ABCDEF$ at $\#3000$. Then the tetra at $\#3004$ is $\#89ABCDEF = 2309737967$, the byte at $\#3005$ is $\#AB = 171$ and LDB there gives the signed value $171 - 256 = -85$. A store of the byte $\#00$ at $\#3002$ has $j = 2$ and $M[a] = \#45 = 69$, so the octa changes by $-69 \cdot 256^5$ and becomes $\#0123006789ABCDEF$. Check by the formula: $\#0123456789ABCDEF - 69 \cdot 256^5 = 81985529216486895 - 75866302316544 = 81909662914170351$, and $\#0123006789ABCDEF$ is the same number.

### Exercises

Exercises 1 to 3, 6 and 8 are hand computations; the others ask for proofs in the style of the theorems, and 5 and 10 use the alignment theorem.

1. [10] Which addresses does a load of an octa at $\#2005$ use? Give the aligned address and say whether the machine faults.
2. [10] Store the octa $\#00FF00FF00FF00FF$ at $\#4000$. Give the byte at $\#4003$, the wyde at $\#4002$ and the tetra at $\#4004$.
3. [15] With rL $= 5$ and rG $= 250$, classify $\$4$, $\$5$, $\$249$, $\$250$ and $\$255$. What does an instruction read for $\$9$, and what is rL after a write to $\$9$?
4. [M20] Prove that a global register never changes rL when it is written, and that a write to a local register never changes rL.
5. [M20] Prove that the number of aligned wydes is $2^{63}$ and that every aligned octa is the union of $4$ aligned wydes and of $2$ aligned tetras.
6. [15] Give the register after LDB and after LDBU of a byte $\#80$. Give the same for the wyde $\#8000$.
7. [M20] Prove that $\text{sx}_n(v)$ is a bijection from the integers $[0, 2^{8n})$ onto $[-2^{8n-1}, 2^{8n-1})$, and show that $\text{sx}_1(v) + \text{sx}_1(255 - v) = -1$.
8. [20] The tetra at $\#5000$ holds $\#FFFE0001$. Give the register after LDT and after LDTU at $\#5000$, and give the wyde at $\#5002$ and the register after LDW there.
9. [M25] Show that after STW of a register at $\#6003$, the aligned wyde at $\#6002$ has the low $16$ bits of the register, and the byte at $\#6003$ is its low byte. Which two bytes are changed?
10. [M25] Let $a$ be any address and $s = 4$. Show that $M_4[a] = 2^{16} M_2[a'] + M_2[a'+2]$, where $a'$ is the aligned address of the tetra.

### Lean

No Lean file models MMIX, so none of the theorems above is proved formally. A model would copy the MIX state: a function from the 256 register numbers to octas, one for the special registers and one from addresses to bytes.

### Notes and history

MMIX has many more registers than MIX, and it splits them into three kinds so that the machine can keep a stack of them (section 3). Big endian order and aligned access are also found on other machines. The programs of this volume touch only a few of the $2^{64}$ bytes.
