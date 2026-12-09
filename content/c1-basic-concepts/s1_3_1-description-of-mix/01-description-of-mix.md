---
title: The MIX machine
follows: "1.3.1"
nodes: [1.3.1-(1), 1.3.1-thm-capacity, 1.3.1-def-machine, 1.3.1-def-field, 1.3.1-thm-field-code, 1.3.1-(3), 1.3.1-(4), 1.3.1-thm-indexing, 1.3.1-def-load, 1.3.1-def-store, 1.3.1-def-add, 1.3.1-thm-mul, 1.3.1-thm-div, 1.3.1-def-enter, 1.3.1-def-compare, 1.3.1-def-jump, 1.3.1-def-shift, 1.3.1-thm-shift, 1.3.1-def-move, 1.3.1-thm-move, 1.3.1-def-conversion, 1.3.1-thm-conversion, 1.3.1-def-char, 1.3.1-def-io, 1.3.1-def-timing, 1.3.1-thm-time]
sources: []
reads_with: []
requires: [P1, P2, C1.1.1, C1.1.2.4]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The MIX machine

### Overview

To say that an algorithm takes so many steps one must say what a step is, and the machines on which people run programs differ and soon disappear. Section 1.3.1 of TAOCP defines MIX, a computer that does not exist and has the features of the machines of its time, so that a program written for it has an exact running time, counted in units called u. The cost of an algorithm becomes a number that any reader can recompute by adding up the times of the instructions that run. MIX is described by its word and the bytes in it, by its registers and two indicators, by the format of an instruction, and by the instructions themselves in groups: loading, storing, arithmetic, address transfer, comparison, jumps, shifts, moving a block, conversion between numbers and characters, and input and output. The section closes with a chart of all the operation codes and their times; this chapter gives the times in a table of its own and leaves the codes to the book.

The definition uses only the notation of Section 1.1 and the integers of Section 1.2.4, and every program of the book from Section 1.3.2 on depends on it. The assembly language and the first programs belong to the chapter on Section 1.3.2. Unless a line says otherwise, an example uses the byte size $b = 64$.

### The ideas

Start with the word, because everything else is measured in it. MIX does not fix the size of a byte; it says only that a byte holds at least 64 and at most 100 values. A word is a sign and five bytes, so it holds a sign and a magnitude of at most $b^5 - 1$. A program that is correct must give the right answer for every byte size, and so it can never rely on a byte holding exactly 64 values. The lower limit is what makes an address of at most 3999 fit in two bytes, and the upper limit is what keeps the conversion between a word and ten decimal digits exact.

The registers are small memories with fixed roles. The accumulator A and the extension X hold a full word. The six index registers I1 to I6 hold two bytes and a sign, and the jump register J holds two bytes and no sign. Two indicators remember facts about earlier instructions: the overflow toggle is on or off, and the comparison indicator says less, equal or greater.

An instruction is itself a word with five parts, $\pm AA$, I, F and C, that name an address, an index register, a modification and an operation. The address of the operand is the sum of $\pm AA$ and the content of the index register that I names, so a loop can walk through a table by changing one register. Usually F names a field $(L:R)$ of the word, and then the instruction touches only those bytes; for a few instructions F is a count, a condition or the number of a device.

The time of an instruction is fixed by its operation, except that a move takes longer the more words it moves and an input or output instruction may wait for its device. The time of a program is the sum, over the instructions that run, of the time of each, so the analysis of a program comes down to counting how often each instruction runs.

Finally, some situations have no defined result: a value of three bytes loaded into an index register, a memory reference outside 0 to 3999, a division that overflows. A correct program never produces them, and the text says of such a case only that the result is undefined.

### Definitions, results and proofs

A word is the unit in which MIX stores and moves data, so its definition comes first, with the one point that surprises a reader used to ordinary integers: sign and magnitude are separate, and zero has two forms.

**Definition C1.1.3.1.1 (the word and the byte, TAOCP Section 1.3.1).** A byte is an integer from $0$ to $b - 1$, where the byte size $b$ is a fixed number with $64 \le b \le 100$. A word is a sign, $+$ or $-$, and five bytes $b_1 b_2 b_3 b_4 b_5$. The value of the word is $\pm (b_1 b^4 + b_2 b^3 + b_3 b^2 + b_4 b + b_5)$. The words with value zero have two forms, $+0$ and $-0$. A program is correct when it gives the right result for each $b$ in that range.

Node: 1.3.1-(1) · Lean: `TAOCP.MIX.Word`, `TAOCP.MIX.Word.value`, `TAOCP.MIX.Word.mag`, `TAOCP.MIX.Byte`, `TAOCP.MIX.ByteSize`

Sign and magnitude are kept apart, as on a machine with signed magnitude. The two zeros are different patterns of one value, and every test that compares values treats them as equal. The pattern matters in only two places: the sign that a zero result receives, which the rules below fix instruction by instruction, and the store of a field with $L = 0$, which copies the sign.

The word $+\,14\;9\;27\;0\;0$ shows what the byte size changes. The characters M, I, X have the codes $14, 9, 27$ (see the table of the character code below), so this word spells MIX followed by two spaces. For $b = 64$ its value is $14 \cdot 64^4 + 9 \cdot 64^3 + 27 \cdot 64^2 = 234881024 + 2359296 + 110592 = 237350912$, and for $b = 100$ the same bytes have the value $14 \cdot 10^8 + 9 \cdot 10^6 + 27 \cdot 10^4 = 1409270000$. The text is the same and the number is not, which is why a program that uses one word both as text and as a number is not correct for all byte sizes.

There is nothing to prove in the definition, but the count of words follows from it. The value formula is positional notation in base $b$ with five digits, and each value from $0$ to $b^5 - 1$ has exactly one set of five bytes, by the uniqueness of the expansion in base $b$ (division with remainder, Section 1.2.4, applied four times). Hence a word has $2 b^5$ patterns and $2 b^5 - 1$ values.

The next question is how large a number a word can hold, since that decides what a program may compute and what it may use as an address.

**Theorem C1.1.3.1.2 (the capacity of bytes).** For each allowed $b$, two bytes hold every integer from $0$ to $4095$, so every memory address from $0$ to $3999$ fits in two bytes. Five bytes hold every integer from $0$ to $2^{30} - 1 = 1073741823$, so a word holds every signed integer of at most nine decimal digits. Each magnitude of a word is less than $b^5 \le 10^{10}$.

Node: 1.3.1-thm-capacity · Lean: `TAOCP.MIX.Half.mag_lt`, `TAOCP.MIX.Word.abs_value_lt`

The lower limit $64$ on $b$ is there for these two facts: a program may compute with decimal numbers of nine digits and may keep an address in two bytes. The upper limit $100$ keeps the conversion of Section 1.3.1 between a word and ten decimal digits exact, as the theorem on NUM and CHAR below shows. For $b = 64$ the largest word magnitude is $64^5 - 1 = 1073741823$, for $b = 100$ it is $10^{10} - 1$, and the number $999999999$ is below both.

*Proof.* Each inequality follows from the smallest or the largest allowed $b$. By definition the values of $k$ bytes are $\{0, \ldots, b^k - 1\}$. Since $b \ge 64$, $b^2 \ge 4096 > 3999$ and $b^5 \ge 64^5 = 2^{30}$. A signed integer of at most nine digits has magnitude at most $10^9 - 1 < 2^{30}$, because $2^{30} = 1073741824 > 10^9$. Since $b \le 100$, $b^5 \le 10^{10}$. $\square$

With the word fixed, the machine around it can be described: the memory, the registers, and the two indicators that instructions set and jumps read.

**Definition C1.1.3.1.3 (the registers and the indicators, TAOCP Section 1.3.1).** MIX has a memory of 4000 words with addresses $0, \ldots, 3999$, and the registers rA and rX of one word each, rI1 to rI6 of two bytes and a sign each, and rJ of two bytes with the sign $+$. Besides these there are the overflow toggle, which is on or off, and the comparison indicator, which has the values less, equal and greater. A register that holds a word is read and written as a word. A value that does not fit in two bytes may not be put in an index register or in the jump register.

Node: 1.3.1-def-machine · Lean: `TAOCP.MIX.State`, `TAOCP.MIX.memSize`, `TAOCP.MIX.Mem`, `TAOCP.MIX.Program.init`

| Register | Content | Size |
|---|---|---|
| rA, the accumulator | a signed integer | one word |
| rX, the extension | a signed integer | one word |
| rI1, ..., rI6, the index registers | a signed integer | two bytes and a sign |
| rJ, the jump register | an unsigned integer | two bytes, always $+$ |

Only rA and rX can hold a full word, and many instructions treat them as one register of ten bytes with rA as the high half. An index register adds to an address, so a program that changes it changes the place that an instruction touches. The jump register is set by the jump instructions and exists for the return from a subroutine; its sign is always $+$.

For instance, after rA is set to $-\,1\;2\;3\;4\;5$ and rI4 to $+\,10\;3$, the registers hold, for $b = 64$, the values $-(1 \cdot 64^4 + 2 \cdot 64^3 + 3 \cdot 64^2 + 4 \cdot 64 + 5) = -17314053$ and $+(10 \cdot 64 + 3) = 643$. The first is the sum $16777216 + 524288 + 12288 + 256 + 5 = 17314053$.

An instruction does not always use the whole word, and it needs a name for the part that it does use. That is the field.

**Definition C1.1.3.1.4 (the field of a word, TAOCP Section 1.3.1).** Number the positions of a word $0, 1, \ldots, 5$, with the sign at position $0$ and the bytes at the positions $1, \ldots, 5$. A field is a pair $(L:R)$ of integers with $0 \le L \le R \le 5$. The field $(L:R)$ of a word is the part at the positions $L$ to $R$. When the field is used as a number, its value is the integer given by the bytes of the field, read as base-$b$ digits, with the sign of the word if $L = 0$ and with the sign $+$ if $L \ge 1$. The field $(0:0)$ is the sign alone and has the value $\pm 0$. The full word is the field $(0:5)$.

Node: 1.3.1-def-field · Lean: `TAOCP.MIX.Field`, `TAOCP.MIX.Field.of`, `TAOCP.MIX.Word.fieldValue`

A field lets an instruction use a part of a word as a small number, such as one letter in a word of text. The fields that matter most are $(0:5)$, the whole word, $(1:5)$, the magnitude, and, in a word that is an instruction, $(0:2)$, the sign with the address part, $(3:3)$, the index part, $(4:4)$, the F part and $(5:5)$, the C part.

The table takes the word $w = -\,7\;22\;5\;40\;9$ for $b = 64$ and shows what each field of it is worth. A field that includes position 0 carries the sign, and one that does not is always positive. Each value in the table is the value formula applied to the bytes of the field.

| Field | Bytes taken | Value as a number |
|---|---|---|
| $(0:5)$ | $7\;22\;5\;40\;9$ | $-(7 \cdot 64^4 + 22 \cdot 64^3 + 5 \cdot 64^2 + 40 \cdot 64 + 9)$ |
| $(1:5)$ | $7\;22\;5\;40\;9$ | $+(7 \cdot 64^4 + \cdots + 9)$, the magnitude |
| $(3:5)$ | $5\;40\;9$ | $5 \cdot 4096 + 40 \cdot 64 + 9 = 23049$ |
| $(0:3)$ | sign, $7\;22\;5$ | $-(7 \cdot 4096 + 22 \cdot 64 + 5) = -30085$ |
| $(4:4)$ | $40$ | $+40$ |
| $(0:0)$ | sign only | $-0$ |

An instruction has room for one byte to say which field it means, so the pair $(L:R)$ has to be packed into a number below $b$. The packing is simple, and its inverse is a division with remainder.

**Theorem C1.1.3.1.5 (the code of a field).** The field $(L:R)$ is written in an instruction as the single number $F = 8L + R$. The map $(L, R) \mapsto 8L + R$ is injective on the pairs with $0 \le L \le R \le 5$, its values are at most $45$, and $L = \lfloor F / 8 \rfloor$ and $R = F \bmod 8$. So $F$ is a byte for every $b \ge 64$.

Node: 1.3.1-thm-field-code · Lean: `TAOCP.MIX.Field.code`, `TAOCP.MIX.Field.decode_code`, `TAOCP.MIX.Field.code_lt`

For example, $F = 5 = 8 \cdot 0 + 5$ is the whole word $(0:5)$, and it is the value that the assembler of Section 1.3.2 supplies for most instructions when no field is written. The field $(3:4)$ has $F = 8 \cdot 3 + 4 = 28$, the field $(0:2)$ has $F = 2$, and the code $F = 29$ decodes to $L = 3$, $R = 5$. In an instruction where F is not a field, such as a shift or a jump, it has the other meaning of that instruction.

*Proof.* The idea is that $R$ is too small to disturb the multiple of 8, so $L$ and $R$ are the quotient and the remainder of $F$. Since $0 \le R \le 5 < 8$, the number $8L + R$ has $R$ as its remainder on division by $8$ and $L$ as its quotient, by the uniqueness of the division with remainder (Section 1.2.4). Two different pairs therefore give different codes. The largest code is $8 \cdot 5 + 5 = 45 < 64 \le b$. $\square$

Now the whole instruction can be defined, and with it the effective address, the number that tells an instruction which memory word to use.

**Definition C1.1.3.1.6 (an instruction and its effective address, TAOCP Section 1.3.1).** An instruction is a word with the sign $s$ and the bytes $A_1 A_2 I F C$, which are written $\pm AA$, I, F, C: the pair $A_1 A_2$ is the address part $AA = A_1 b + A_2$, the byte I is the index (from $0$ to $6$), the byte F is the modification, and the byte C is the operation code. The effective address is $M = \pm AA + \mathrm{rI}_I$ where $\mathrm{rI}_0 = 0$ and the sign of $AA$ is $s$. The contents of the memory at $M$, written $\mathrm{CONTENTS}(M)$, is the word at address $M$, and $V$ is the field of it that F selects, when F is a field. If the sum $\pm AA + \mathrm{rI}_I$ does not fit in two bytes and a sign, $M$ is undefined. An instruction that uses an address needs $0 \le M \le 3999$.

Node: 1.3.1-(3) · Lean: `TAOCP.MIX.Instr`, `TAOCP.MIX.Instr.addr`, `TAOCP.MIX.Word.decode`, `TAOCP.MIX.Instr.encode`, `TAOCP.MIX.Instr.decode_encode`, `TAOCP.MIX.Word.encode_decode`, `TAOCP.MIX.State.effAddr`

Because an instruction is a number like any other word, a program is stored in the memory it works on and can change its own instructions. The effective address makes arrays reachable: the address part points to the start of the array and the index register selects the element. The sign belongs to the address part, so a negative address part is allowed, which is useful when the index register is large.

Take the instruction $+\,31\;56\;4\;5\;8$. It has $AA = 31 \cdot 64 + 56 = 2040$, index $4$, $F = 5$ and $C = 8$, which is the load of a word into rA (see the table of operation codes in the book). If rI4 holds $-10$ then $M = 2040 - 10 = 2030$. The instruction $-\,31\;56\;4\;5\;8$ has the address part $-2040$, and with rI4 $= 3000$ it gives $M = 960$, which shows a negative address part made valid by the register.

The symbolic form is how a person writes the same word.

**Definition C1.1.3.1.7 (the symbolic form of an instruction, TAOCP Section 1.3.1).** An instruction is written in text as OP ADDRESS,I(F). Here OP is the symbolic name of the operation, ADDRESS is the signed value $\pm AA$, I is the index and F is the field or the other modification. The part ",I" is left out when $I = 0$, and the part "(F)" is left out when F has the normal value of the operation. The name OP fixes the code C, and for some operations it fixes F as well.

Node: 1.3.1-(4) · Lean: `TAOCP.MIX.Instr.mk'`

The text form and the word are two views of one instruction, and the assembler of Section 1.3.2 translates from the first to the second. Operations that share a code, such as the jumps on a condition, differ in F, so for them the name stands for both C and F.

Three words show the translation. In $+\,31\;56\;4\;5\;8$ the numbers are $AA = 2040$, $I = 4$, $C = 8$ and $F = 5$, and since $F = 5$ is the normal field of LDA the word is written LDA 2040,4. In $-\,0\;12\;1\;11\;8$ the sign is $-$, $AA = 12$, $I = 1$, $C = 8$ is again LDA, and $F = 11 = 8 \cdot 1 + 3$ is the field $(1:3)$, so the word is LDA -12,1(1:3). In $+\,0\;7\;0\;2\;49$ the code $C = 49$ is that of the address transfers of rI1 and $F = 2$ selects ENT1, so the word is ENT1 7.

The effective address can leave the range of memory addresses on the way, and the next theorem measures how far.

**Theorem C1.1.3.1.8 (the range of the address).** For every allowed $b$ and every instruction with $I \ne 0$ and any content of the index registers, $|M| \le 2(b^2 - 1)$, and $M$ may be negative or larger than $3999$. A program is correct only if every memory reference has $0 \le M \le 3999$. Each address from $0$ to $3999$ can be reached by a suitable $AA$ with $I = 0$.

Node: 1.3.1-thm-indexing · Lean: not yet stated

The theorem explains how an instruction with a negative address part, such as $-1500$ with the register rI2, can be legal: neither the sign and address part alone nor the register alone has to be a valid memory address, and only the sum must be one. It also shows that an instruction never needs more than two bytes of address, because the index register supplies the rest.

The instruction with address part $-1500$ and index $2$ refers to the address $\mathrm{rI}_2 - 1500$, so it is valid when $1500 \le \mathrm{rI}_2 \le 5499$. When rI2 is $2250$ the effective address is $750$.

*Proof.* The bound is the sum of two bounds. The address part satisfies $0 \le AA \le b^2 - 1$ and an index register has a magnitude of at most $b^2 - 1$, so the sum has a magnitude of at most $2(b^2 - 1)$. When $I = 0$ the effective address is $\pm AA$, and each number from $0$ to $3999$ is an $AA$ with the sign $+$, since $3999 < 4096 \le b^2$. $\square$

Loading is the first of the instructions that move data, and it is the one where the field rules show most clearly.

**Definition C1.1.3.1.9 (the load operations LDA, LDX, LD1 to LD6, and the negated forms, TAOCP Section 1.3.1).** The instruction LDr with the field $(L:R)$ puts the value of the field of $\mathrm{CONTENTS}(M)$ in the register r, as a number with the sign of the word if $L = 0$ and with the sign $+$ otherwise, shifted to the right end of the register, with zeros at the left. The instruction LDrN does the same with the opposite sign. The default field is $(0:5)$. If r is an index register, the value must fit in two bytes, or the result is undefined. A load takes $2$ u.

Node: 1.3.1-def-load · Lean: `TAOCP.MIX.Word.load`, `TAOCP.MIX.Word.value_load`, `TAOCP.MIX.State.execLoad`

A load copies; the memory word is not changed. The sign of the register is the sign of the word only when the field includes position 0, and a field without the sign always gives a positive register. The N form is a load followed by a change of sign, in one instruction.

Let location 1500 hold $-\,7\;22\;5\;40\;9$. The table runs the loads over one word to show each case: the whole word, a field without the sign, a field that is shifted right, the sign alone, the negated form, and a load into an index register.

| Instruction | Register after | Reason |
|---|---|---|
| LDA 1500 | $-\,7\;22\;5\;40\;9$ | whole word |
| LDA 1500(1:5) | $+\,7\;22\;5\;40\;9$ | the sign is not in the field |
| LDA 1500(2:4) | $+\,0\;0\;22\;5\;40$ | three bytes, shifted right |
| LDA 1500(0:2) | $-\,0\;0\;0\;7\;22$ | sign and two bytes, shifted right |
| LDA 1500(4:4) | $+\,0\;0\;0\;0\;40$ | one byte |
| LDA 1500(0:0) | $-\,0\;0\;0\;0\;0$ | the sign only |
| LDAN 1500(2:3) | $-\,0\;0\;0\;22\;5$ | the sign $+$ of the field, negated |
| LDX 1500(5:5) | rX $= +\,0\;0\;0\;0\;9$ | the last byte |
| LD2 1500(4:5) | rI2 $= +\,40\;9$ | two bytes fit in an index register |
| LD3N 1500(5:5) | rI3 $= -\,0\;9$ | the last byte, negated |

Each line is the definition applied once. For LDA 1500(2:4) the field is the bytes $22\;5\;40$ with the sign $+$, since $L = 2 \ge 1$, and right-justified in five bytes this is $+\,0\;0\;22\;5\;40$. For LDAN 1500(2:3) the field is $22\;5$ with the sign $+$, which is negated to $-$. For LD2 1500(4:5) the value $+\,40\;9$ has two bytes and fits. A load of $(3:5)$ into rI2 would have three bytes and is undefined unless the first of them is zero.

Storing runs the other way, and its rule is easiest to remember as the inverse of the load.

**Definition C1.1.3.1.10 (the store operations STA, STX, ST1 to ST6, STJ, STZ, TAOCP Section 1.3.1).** The instruction STr with the field $(L:R)$ takes the rightmost $R - L + 1$ bytes of the register r (or the rightmost $R - L$ bytes and the sign when $L = 0$) and puts them in the field $(L:R)$ of $\mathrm{CONTENTS}(M)$. The other parts of the memory word do not change. The sign of the memory word changes only when $L = 0$, and then it becomes the sign of the register. STJ is the store of rJ, with the default field $(0:2)$, and STZ stores zeros, with the sign $+$. The default field is $(0:5)$ for the others. A store takes $2$ u.

Node: 1.3.1-def-store · Lean: `TAOCP.MIX.Word.store`, `TAOCP.MIX.Word.load_store`, `TAOCP.MIX.State.execStore`

The load takes a field to the right end of a register, and the store puts the right end of a register into a field. A register shorter than the field is read as if its missing left bytes were zero, which is how an index register behaves. The default field of STJ is the sign and the address part of an instruction, and that is how a subroutine records where to return.

Let rA $= +\,1\;2\;3\;4\;5$ and let location 1500 hold $-\,9\;8\;7\;6\;5$. The table shows what each store leaves in location 1500.

| Instruction | Location 1500 after |
|---|---|
| STA 1500 | $+\,1\;2\;3\;4\;5$ |
| STA 1500(3:3) | $-\,9\;8\;5\;6\;5$ |
| STA 1500(3:4) | $-\,9\;8\;4\;5\;5$ |
| STA 1500(0:1) | $+\,5\;8\;7\;6\;5$ |
| STA 1500(0:0) | $+\,9\;8\;7\;6\;5$ |
| STZ 1500(2:3) | $-\,9\;0\;0\;6\;5$ |

In STA 1500(3:4), two bytes of the register go into the positions 3 and 4: the rightmost two bytes of $1\;2\;3\;4\;5$ are $4\;5$, so position 3 gets $4$ and position 4 gets $5$, and the sign is not in the field. In STA 1500(0:1) the sign and one byte go in, the sign $+$ of the register and its rightmost byte $5$, which turns the word $-\,9\;8\;7\;6\;5$ into $+\,5\;8\;7\;6\;5$. If rJ is $3456 = 54 \cdot 64 + 0$, then STJ 1500 gives $+\,54\;0\;7\;6\;5$, with the sign $+$ and the two bytes $54\;0$ of rJ in the address part.

Arithmetic is where the sign of zero and the overflow toggle begin to matter, so addition and subtraction come first.

**Definition C1.1.3.1.11 (ADD and SUB, TAOCP Section 1.3.1).** ADD with field F adds the value $V$ of the field of $\mathrm{CONTENTS}(M)$ to rA, and SUB subtracts it. The sum $s = \mathrm{rA} + V$ is formed as an exact integer. If $|s| < b^5$, rA becomes $s$, and if $|s| \ge b^5$ then the overflow toggle is set on and rA holds the low five bytes of $|s|$ with the sign of $s$. If $s = 0$ the sign of rA does not change. The toggle is never set off by these instructions. Each takes $2$ u.

Node: 1.3.1-def-add · Lean: `TAOCP.MIX.Word.addInt`, `TAOCP.MIX.State.execAdd`

The sum is exact until it does not fit a word. Then the machine keeps the bytes that fit and records the fact in the toggle, so that a program can test it later with JOV and JNOV. Because a zero result keeps the old sign of rA, no addition can turn a $+0$ into a $-0$ or the reverse.

The table covers an ordinary sum, an overflow, a zero result that keeps its sign, a subtraction of a negative number, and a subtraction that gives zero, all with $b = 64$.

| rA before | Memory value | Operation | rA after | Toggle |
|---|---|---|---|---|
| $+\,0\;0\;0\;0\;40$ | $+\,0\;0\;0\;0\;30$ | ADD | $+\,0\;0\;0\;1\;6$ | off |
| $+\,63\;63\;63\;63\;63$ | $+\,0\;0\;0\;0\;1$ | ADD | $+\,0\;0\;0\;0\;0$ | on |
| $-\,0\;0\;0\;0\;1$ | $+\,0\;0\;0\;0\;1$ | ADD | $-\,0\;0\;0\;0\;0$ | off |
| $+\,0\;0\;0\;0\;5$ | $-\,0\;0\;0\;0\;2$ | SUB | $+\,0\;0\;0\;0\;7$ | off |
| $+\,0\;0\;0\;0\;5$ | $+\,0\;0\;0\;0\;5$ | SUB | $+\,0\;0\;0\;0\;0$ | off |

The first line is $40 + 30 = 70 = 1 \cdot 64 + 6$. In the second the sum is $64^5$, which is not below $b^5$, and the low five bytes of $64^5$ are all zero. The third is $-1 + 1 = 0$ with the sign of rA kept, $-$. The fourth is $5 - (-2) = 7$, and the fifth is $5 - 5 = 0$ with the old sign $+$.

A product of two words can have ten bytes, and MIX provides exactly the room for it.

**Theorem C1.1.3.1.12 (the product, MUL).** The instruction MUL forms the product $p = \mathrm{rA} \cdot V$ where $V$ is the field of $\mathrm{CONTENTS}(M)$, and the ten bytes of $|p|$ are put in rA (the five high bytes) and rX (the five low bytes), both with the sign $+$ if the sign of rA and the sign of $V$ agree, and with the sign $-$ otherwise. In symbols, $|\mathrm{rA}_{\text{new}}| b^5 + |\mathrm{rX}_{\text{new}}| = |\mathrm{rA}_{\text{old}}| \cdot |V|$. The product never overflows, and the instruction takes $10$ u.

Node: 1.3.1-thm-mul · Lean: `TAOCP.MIX.Word.mul`, `TAOCP.MIX.State.execMul`

Since the pair rA, rX holds ten bytes, the product always fits and the toggle is never used. Both registers receive the sign, also when the product is zero, and then it is the product of the two signs.

Let rA $= +\,0\;0\;0\;1\;0$, which is $64$, and let the memory word have the value $-\,0\;0\;0\;2\;0$, which is $-128$. The product is $-8192 = -2 \cdot 64^2$, so rA $= -\,0\;0\;0\;0\;0$ and rX $= -\,0\;0\;2\;0\;0$. A field can serve as the multiplier too. If location 2000 holds $-\,5\;0\;0\;0\;0$, the field $(1:1)$ has the value $+5$, and MUL 2000(1:1) with rA $= +\,0\;0\;0\;0\;7$ gives rA $= +\,0\;0\;0\;0\;0$ and rX $= +\,0\;0\;0\;0\;35$, because the sign of a field without position 0 is $+$.

*Proof.* The idea is that the ten bytes of $|p|$ are its base-$b$ expansion, whose high and low halves are a quotient and a remainder. Both $|\mathrm{rA}|$ and $|V|$ are less than $b^5$, so $|p|$ is less than $b^{10}$, which is the number of values of ten bytes. The five high bytes have the value $\lfloor |p| / b^5 \rfloor$ and the five low bytes have the value $|p| \bmod b^5$, by the division with remainder (Section 1.2.4), so $|p|$ equals $|\mathrm{rA}_{\text{new}}| b^5 + |\mathrm{rX}_{\text{new}}|$. The sign rule is the rule of signs for products. In the first example, $64 \cdot 128 = 8192 = 2 \cdot 64^2 + 0 \cdot 64 + 0$, so the last three bytes are $2\;0\;0$. $\square$

Division is the converse, and it is the one arithmetic instruction that can fail, so the theorem must say exactly when.

**Theorem C1.1.3.1.13 (the quotient and the remainder, DIV, and its overflow).** Let $n = |\mathrm{rA}| b^5 + |\mathrm{rX}|$ and let $v = |V|$ be the magnitude of the divisor. The instruction DIV is defined when $|\mathrm{rA}| < v$. Then it sets rA to the quotient $q = \lfloor n / v \rfloor$ and rX to the remainder $r = n - q v$, so that $n = q v + r$ and $0 \le r < v$. The sign of rA is $+$ if the old rA and $V$ have the same sign and $-$ otherwise, and the sign of rX is the old sign of rA. If $|\mathrm{rA}| \ge v$ (this includes $v = 0$), the toggle goes on, and rA and rX become undefined. The instruction takes $12$ u.

Node: 1.3.1-thm-div · Lean: `TAOCP.MIX.Word.div`, `TAOCP.MIX.State.execDiv`

The dividend has ten bytes and the divisor five, but the quotient must fit one word. The theorem says that this happens exactly when $|\mathrm{rA}| < v$, a condition that is easy to test before the division. The quotient and remainder obey the usual relation, and the remainder takes the sign of the dividend.

With $b = 64$, let rA $= +\,0\;0\;0\;0\;0$ and rX $= +\,0\;0\;0\;1\;4$, so $n = 68$, and let $V = +7$. Then $q = 9$ and $r = 5$, so rA $= +\,0\;0\;0\;0\;9$ and rX $= +\,0\;0\;0\;0\;5$. Changing the sign of rA to $-$ gives rA $= -9$ and rX $= -5$: the quotient is negative and the remainder follows the dividend. With rA $= -0$ and $V = -7$ the quotient is positive, rA $= +9$, and rX is still $-5$. Finally, rA $= +\,0\;0\;0\;0\;7$ with $V = +7$ has $|\mathrm{rA}| = v$, and the instruction overflows.

*Proof.* The idea is to compare $n$ with $v b^5$, since the quotient fits a word exactly when $q < b^5$, that is when $n < v b^5$. If $|\mathrm{rA}| \le v - 1$ then, since $|\mathrm{rX}| \le b^5 - 1$, $n \le (v - 1) b^5 + b^5 - 1 < v b^5$, so the quotient fits. If $|\mathrm{rA}| \ge v$ then $n \ge v b^5$, so $q \ge b^5$ and the quotient has no place. This proves that the quotient fits if and only if $|\mathrm{rA}| < v$. The relation $n = q v + r$ with $0 \le r < v$ is the division algorithm (Section 1.2.4). For $v = 0$ the inequality $|\mathrm{rA}| \ge 0 = v$ always holds, so a division by zero is an overflow. $\square$

The address transfer operations are the cheap ones. They compute with the effective address itself and never touch the memory.

**Definition C1.1.3.1.14 (the address transfer operations, TAOCP Section 1.3.1).** For the register r, ENTr puts the number $M$ in r, ENNr puts $-M$ in r, INCr adds $M$ to r and DECr subtracts $M$ from r. The value $M$ is the effective address, an integer with a sign, and the address part is not used as a memory address, so no memory access takes place. If the new value is zero, the sign is the sign of the address part of the instruction for ENT, the opposite sign for ENN, and the old sign of r for INC and DEC. For rA and rX an INC or DEC that gives a result of $b^5$ or more in magnitude sets the overflow toggle on and keeps the low five bytes. For an index register, a result that does not fit two bytes is undefined. Each takes $1$ u.

Node: 1.3.1-def-enter · Lean: `TAOCP.MIX.State.execEnter`, `TAOCP.MIX.State.addReg`, `TAOCP.MIX.State.enterReg`

These instructions put a constant, or an index register plus a constant, into a register, and they count. Since they make no memory reference they take one unit. The sign rule for a zero result is why ENNA 0 leaves a zero with the sign $-$ while ENTA 0 leaves a zero with the sign $+$.

The table runs through the cases for $b = 64$: an address computed with an index register, the two zeros, a sum that overflows, and ordinary counting.

| Instruction | Before | After |
|---|---|---|
| ENTA 2000,1 | rI1 $= -30$ | rA $= +\,0\;0\;0\;30\;50$ ($1970$) |
| ENNA 0 | rA $= +\,1\;2\;3\;4\;5$ | rA $= -\,0\;0\;0\;0\;0$ |
| ENTA 0 | rA $= -\,1\;2\;3\;4\;5$ | rA $= +\,0\;0\;0\;0\;0$ |
| INC1 7 (after ENT1 0,2) | rI2 $= -3$ | rI1 $= +4$ |
| INCA 1 | rA $= +\,63\;63\;63\;63\;63$ | rA $= +\,0\;0\;0\;0\;0$, toggle on |
| DECA 5 | rA $= +\,0\;0\;0\;0\;3$ | rA $= -\,0\;0\;0\;0\;2$ |
| ENN1 $-9$ | any | rI1 $= +9$ |
| DEC2 4 | rI2 $= -\,0\;4$ | rI2 $= -\,0\;8$ |

In ENTA 2000,1 with rI1 $= -30$ the effective address is $M = 2000 - 30 = 1970 = 30 \cdot 64 + 50$. ENNA 0 has $M = 0$ with the sign of the instruction negated, so the zero is $-$, whereas ENTA 0 takes the sign $+$ of the instruction whatever rA was. The sum $63 \cdots 63 + 1$ is $64^5$, which overflows and leaves five zero bytes. In DEC2 4 the result is $-4 - 4 = -8$.

Comparison is how a program asks a question about two numbers, and its answer is not a register but the indicator.

**Definition C1.1.3.1.15 (comparison, TAOCP Section 1.3.1).** The instruction CMPr with the field $(L:R)$ compares the field $(L:R)$ of the register r with the field $(L:R)$ of $\mathrm{CONTENTS}(M)$ as numbers (in the sense of the definition of a field) and sets the comparison indicator to less, equal or greater by the order of the value of the register field and the value of the memory field. The values $+0$ and $-0$ are equal. The registers and the memory are unchanged. The default field is $(0:5)$, and the instruction takes $2$ u. The indicator is changed by no other instruction.

Node: 1.3.1-def-compare · Lean: `TAOCP.MIX.State.execCmp`

The indicator keeps the answer so that later jumps can test it. An index register is compared as a word with leading zero bytes, so a field of it is a part of its two bytes. When $L \ge 1$ the signs are not used, and the comparison is of magnitudes.

Let rA $= -\,1\;2\;9\;0\;0$ and let the memory word be $+\,1\;2\;3\;0\;0$. The table shows that the same two words compare differently according to the field.

| Instruction | Compared values | Indicator |
|---|---|---|
| CMPA (full word) | $-$ with bytes $1\;2\;9\;0\;0$ against $+$ with bytes $1\;2\;3\;0\;0$ | less |
| CMPA (0:3) | $-\,1\;2\;9 \;\text{vs}\; +\,1\;2\;3$ | less |
| CMPA (1:3) | $+\,1\;2\;9 \;\text{vs}\; +\,1\;2\;3$ | greater |

The first two comparisons come out less because the register is negative, and the third ignores the signs and gives greater. Index registers and zeros follow the same rule. For rI1 $= -1285$ and a memory word $+\,0\;0\;0\;20\;5$, CMP1 with the field $(4:5)$ gives equal, because the field of the register has the value $+(20 \cdot 64 + 5) = 1285$ and the sign is not in the field. And a comparison of $+0$ with $-0$ gives equal.

Each field comparison is a comparison of two integers, so the indicator is determined by their order, and exactly one of the three outcomes holds.

Jumps read the indicators, and they are the way a program makes a decision.

**Definition C1.1.3.1.16 (the jumps and the jump register, TAOCP Section 1.3.1).** A jump instruction either goes on to the next instruction or sets the location counter to $M$. When the jump is taken, rJ is set to the address of the instruction that follows the jump, except for JSJ, which does not change rJ. The conditions are in the table below. Each jump takes $1$ u. A register is tested by its value, so $-0$ is zero.

Node: 1.3.1-def-jump · Lean: `TAOCP.MIX.State.execJump`, `TAOCP.MIX.State.execRegJump`, `TAOCP.MIX.State.jump`

| Instruction | Jumps when |
|---|---|
| JMP | always |
| JSJ | always, and rJ is not set |
| JOV | the toggle is on, and the toggle is set off |
| JNOV | the toggle is off, and the toggle is set off in either case |
| JL, JE, JG, JGE, JNE, JLE | the comparison indicator is less, equal, greater, not less, not equal, not greater |
| JrN, JrZ, JrP, JrNN, JrNZ, JrNP for r a register | the register is negative, zero, positive, not negative, not zero, not positive |

The jump register makes a subroutine possible: the caller jumps to the subroutine and rJ holds the place to return to. The subroutine stores rJ in the address part of its exit instruction, and that instruction then jumps back. The two tests of the overflow toggle also set it off, so a program tests it once, right after the operation of interest. JSJ is for a jump that must not destroy a return address.

The following run, with the locations written first, makes a call and a return.

| Location | Instruction | Effect |
|---|---|---|
| 3000 | JMP 3100 | rJ becomes 3001 |
| 3001 | ENTX 5 | |
| 3002 | HLT | |
| 3100 | STJ 3102 | the address part of 3102 becomes 3001 |
| 3101 | ENTA 9 | |
| 3102 | JMP 0 | now JMP 3001 |

The jump at 3000 is taken, and the instruction after it has the address 3001, so rJ becomes 3001. STJ with the default field $(0:2)$ stores the sign $+$ and the two bytes of rJ, $46\;57$ (since $3001 = 46 \cdot 64 + 57$), in the address part of location 3102, which is then the instruction JMP 3001 and returns to ENTX 5. Six instructions run in all, with times JMP $1$, STJ $2$, ENTA $1$, JMP $1$, ENTX $1$, HLT $1$, so the run takes $1 + 2 + 1 + 1 + 1 + 1 = 7$ u including the HLT, and ends with rA $= 9$ and rX $= 5$.

The conditions of the table give these further cases. J2P at location 3000 with rI2 $= 5$ jumps and sets rJ to $3001$. With rA $= -0$ the instructions JAN and JAP do not jump, and JAZ, JANN and JANP do. With the indicator equal, JE, JGE and JLE jump, and JL, JG and JNE do not.

Shifts move bytes inside rA and rX, and they are the machine's way to multiply and divide by powers of $b$ and to take a word apart byte by byte.

**Definition C1.1.3.1.17 (the shifts, TAOCP Section 1.3.1).** The shift instructions move the bytes of rA, or of rA and rX as ten bytes, with the count $M \ge 0$. SLA, SRA shift rA left and right and bring in zero bytes. SLAX, SRAX do the same with the ten bytes of rA and rX. SLC and SRC rotate the ten bytes to the left and to the right, so that a byte that leaves one end comes in at the other. The signs of rA and rX do not change. Each takes $2$ u.

Node: 1.3.1-def-shift · Lean: `TAOCP.MIX.State.execShift`, `TAOCP.MIX.Word.shiftLeftA`, `TAOCP.MIX.Word.shiftRightA`, `TAOCP.MIX.Word.shiftLeftAX`, `TAOCP.MIX.Word.shiftRightAX`, `TAOCP.MIX.Word.rotateLeftAX`, `TAOCP.MIX.Word.rotateRightAX`

A shift of one byte to the left multiplies by $b$, and to the right it divides by $b$ and drops the remainder. A rotation loses nothing, so a program can bring each byte in turn to a place where it can be examined.

Let rA $= +\,11\;12\;13\;14\;15$ and rX $= -\,21\;22\;23\;24\;25$, so that the ten bytes are $11\;12\;13\;14\;15\;21\;22\;23\;24\;25$. Each line of the table starts from these values, and the last three lines use counts of $10$ or more, which is where the rules need care.

| Instruction | rA | rX |
|---|---|---|
| SLA 2 | $+\,13\;14\;15\;0\;0$ | $-\,21\;22\;23\;24\;25$ |
| SRA 1 | $+\,0\;11\;12\;13\;14$ | $-\,21\;22\;23\;24\;25$ |
| SLAX 3 | $+\,14\;15\;21\;22\;23$ | $-\,24\;25\;0\;0\;0$ |
| SRAX 4 | $+\,0\;0\;0\;0\;11$ | $-\,12\;13\;14\;15\;21$ |
| SLC 4 | $+\,15\;21\;22\;23\;24$ | $-\,25\;11\;12\;13\;14$ |
| SRC 3 | $+\,23\;24\;25\;11\;12$ | $-\,13\;14\;15\;21\;22$ |
| SRC 10 | $+\,11\;12\;13\;14\;15$ | $-\,21\;22\;23\;24\;25$ |
| SLC 12 | $+\,13\;14\;15\;21\;22$ | $-\,23\;24\;25\;11\;12$ |
| SRA 7 | $+\,0\;0\;0\;0\;0$ | $-\,21\;22\;23\;24\;25$ |

Each line is the definition applied to the ten bytes. For SLC 12 the rotation by $12$ is the rotation by $12 \bmod 10 = 2$, which the next theorem explains.

What a shift does for a large count follows from a few rules about rotations modulo ten.

**Theorem C1.1.3.1.18 (the algebra of the shifts).** Let $z_0 z_1 \cdots z_9$ be the ten bytes of rA and rX. Then SLC $k$ gives $z_{k \bmod 10} \cdots z_9 z_0 \cdots z_{(k \bmod 10) - 1}$, SRC $k$ is the rotation to the right by $k \bmod 10$, SRC $k$ is the inverse of SLC $k$, and SRC $k$ equals SLC $(10 - (k \bmod 10))$. A shift SLA $k$, SRA $k$ with $k \ge 5$ sets rA to zero bytes, and SLAX $k$, SRAX $k$ with $k \ge 10$ set both registers to zero bytes. A shift by $k < 5$ of rA multiplies the magnitude by $b^k$ modulo $b^5$ to the left, and divides it by $b^k$ with the integer part to the right. No shift sets the overflow toggle.

Node: 1.3.1-thm-shift · Lean: not yet stated

So a program knows what any count does, including a count of $10$ or more, and a left shift loses its high bytes quietly, without the toggle. In the table above, SRC 10 is the identity and SLC 12 is the same as SLC 2. Also SRC 3 is the same as SLC 7, since $10 - 3 = 7$: the rotation to the left by $7$ gives $23\;24\;25\;11\;12\;13\;14\;15\;21\;22$, the same ten bytes as the SRC 3 line.

*Proof.* The idea is to treat the positions as residues modulo $10$. A rotation by one place to the left sends $z_i$ to the position $i - 1 \bmod 10$. Doing it $k$ times sends $z_i$ to $(i - k) \bmod 10$, so the new sequence has $z_{(j + k) \bmod 10}$ at position $j$, and this depends only on $k \bmod 10$. The rotation to the right by $k$ sends $z_i$ to $(i + k) \bmod 10$, which is the inverse map, and it equals the rotation to the left by $-k \equiv 10 - (k \bmod 10)$ modulo $10$. For SLA $k$ the new bytes of rA are $z_k \cdots z_4 0 \cdots 0$, and they are all zero when $k \ge 5$; the value of the new bytes is $b^k \cdot |\mathrm{rA}| \bmod b^5$. For SRA $k$ the new bytes are $0 \cdots 0 z_0 \cdots z_{4-k}$, and the value is $\lfloor |\mathrm{rA}| / b^k \rfloor$. The same holds for the ten bytes with $10$ in place of $5$. $\square$

MOVE is the one instruction whose time depends on an operand, and the one whose result depends on the order in which it does its work.

**Definition C1.1.3.1.19 (MOVE, TAOCP Section 1.3.1).** The instruction MOVE with $F = c$ copies $c$ words, one at a time and in this order, from the addresses $M, M + 1, \ldots, M + c - 1$ to the addresses $\mathrm{rI}_1, \mathrm{rI}_1 + 1, \ldots$, and at each copy rI1 is increased by $1$. After the instruction rI1 has increased by $c$. If $c = 0$ nothing happens. The instruction takes $1 + 2c$ u.

Node: 1.3.1-def-move · Lean: `TAOCP.MIX.State.execMove`, `TAOCP.MIX.State.moveWords`

A block move replaces a loop of loads and stores, and it is cheaper: it takes $2$ u per word, and a loop that loads and stores a word takes at least $4$ u for it. Because the words are copied one at a time, the result depends on the order when the source and the target overlap.

Let the locations 1200 to 1205 hold the numbers $1, 2, 3, 4, 5, 6$, and start each run from these values. With rI1 $= 2000$ and MOVE 1200(4), the blocks are apart: the locations 2000 to 2003 hold $1, 2, 3, 4$, rI1 $= 2004$, and the time is $1 + 8 = 9$ u. With rI1 $= 1202$ and MOVE 1200(4) the blocks overlap, and the locations 1200 to 1205 hold $1, 2, 1, 2, 1, 2$ with rI1 $= 1206$: the third word copied is the first word already copied. The overlap in the other direction does no harm. If the locations 1198 and 1199 hold $0$, then with rI1 $= 1198$ and MOVE 1200(3) the locations 1198 to 1202 hold $1, 2, 3, 2, 3$ afterwards, because the words $1, 2, 3$ moved down by two places and the locations 1201 and 1202 keep their old words $2$ and $3$. Each result is the definition applied word by word.

The second run shows a pattern, and the next theorem says exactly what it is.

**Theorem C1.1.3.1.20 (the overlap of MOVE).** Let rI1 $= M + d$ with $d \ge 1$ and let $c > d$. Then after MOVE $M(c)$ the word at the address $M + d + k$ is the original word at $M + (k \bmod d)$ for $0 \le k < c$. In particular for $d = 1$ the $c$ words after $M$ all equal the original word at $M$. If rI1 $< M$ or rI1 $\ge M + c$, the block that is moved is the original block.

Node: 1.3.1-thm-move · Lean: not yet stated

So MOVE can fill a block with copies of one word or with a repeating pattern of length $d$, and it is also a trap when the source and the target overlap in the wrong direction. A program that must move a block up by a small amount without damage uses a loop from the top down, not MOVE. In the notation of the theorem let $w_k$ be the original word at $M + k$. The second run above has $M = 1200$, $d = 2$ and $c = 4$, so the words at $1202, \ldots, 1205$ are $w_0, w_1, w_0, w_1 = 1, 2, 1, 2$, and the words at 1200 and 1201 do not change. With $d = 1$ and $c = 3$ the three words after $M$ would all be $w_0$.

*Proof.* The idea is to follow what has been written when a word is read, and the proof is an induction on $k$. At the step $k$ the word at $M + k$ is read and the word at $M + d + k$ is written. For $k < d$ the read address $M + k$ has not been written, since all the writes so far are at the addresses $M + d$ or above, so the word read is the original $w_k$. For $k \ge d$ the address $M + k = M + d + (k - d)$ was written at the step $k - d$, with the value $w_{(k - d) \bmod d} = w_{k \bmod d}$ by the induction hypothesis, so the step $k$ copies $w_{k \bmod d}$ to $M + d + k$. If $\mathrm{rI}_1 < M$, every write at the step $k$ is at an address below $M + k$ and so below every address that is read at a later step, and no address read has been written. If $\mathrm{rI}_1 \ge M + c$, every write is at an address of at least $M + c$ and every read is below $M + c$. In both cases each word read is an original word, so the block moved is the original block. $\square$

The last group of instructions connects numbers with text, which is how a program reads and prints decimal numbers.

**Definition C1.1.3.1.21 (NUM, CHAR and the miscellaneous operations, TAOCP Section 1.3.1).** NUM reads the ten bytes of rA and rX as ten decimal digits, the digit being the byte value modulo $10$, and puts the number so formed, $\sum d_i 10^{9 - i}$, in rA, with the sign of rA. If the number is $b^5$ or larger, the toggle is set on and rA holds the number modulo $b^5$. CHAR puts in rA and rX the ten character codes of the decimal digits of $|\mathrm{rA}|$, with leading zeros, each code being $30 + d$. The signs of rA and rX do not change. NOP does nothing and takes $1$ u. HLT stops the machine and takes $1$ u. NUM and CHAR take $10$ u.

Node: 1.3.1-def-conversion · Lean: `TAOCP.MIX.Word.num`, `TAOCP.MIX.Word.char`, `TAOCP.MIX.State.execSpecial`

The character code puts the digit $d$ at the code $30 + d$, and $30 \equiv 0 \bmod 10$, so NUM reads the digits of a text written in that code. A program that reads a number from a card has its characters in memory words and makes the number with NUM, and to print a number it makes the digits with CHAR.

Let rA $= -\,0\;0\;0\;31\;32$ and rX $= +\,33\;34\;35\;36\;37$. The bytes modulo $10$ are $0, 0, 0, 1, 2, 3, 4, 5, 6, 7$, so NUM forms $1234567$ and the sign stays $-$, giving rA $= -\,0\;4\;45\;26\;7$ for $b = 64$, because $1234567 = 4 \cdot 64^3 + 45 \cdot 64^2 + 26 \cdot 64 + 7$ (the terms are $1048576$, $184320$, $1664$ and $7$). If all ten bytes are $9$, the number is $9999999999$, which is not below $64^5$, and since $9 \cdot 64^5 = 9663676416$ rA gets $9999999999 - 9663676416 = 336323583$ with the toggle on. In the other direction, for rA $= +3000$ the ten digits are $0000003000$ and each code is $30 + d$, so CHAR gives rA $= +\,30\;30\;30\;30\;30$ and rX $= +\,30\;33\;30\;30\;30$.

The two instructions undo each other, and the proof shows where each limit on $b$ is needed.

**Theorem C1.1.3.1.22 (NUM and CHAR are inverse).** For every allowed $b$ and each integer $n$ with $0 \le |n| < b^5$, the pair CHAR, NUM applied to rA $= n$ gives rA $= n$, the toggle is not set by it, and the sign of $n$ is kept. Conversely, if the ten bytes of rA and rX are the codes $30 + d_i$ of ten digits and the number that they give is below $b^5$, then CHAR after NUM gives the same ten bytes.

Node: 1.3.1-thm-conversion · Lean: not yet stated

The conversion between a number and its text is exact for every byte size. The upper limit $b \le 100$ gives $b^5 \le 10^{10}$, so the ten digits of CHAR are enough. For rA $= -3000$, CHAR gives the digits of the example above, and NUM then gives rA $= -\,0\;0\;0\;46\;56$, which is $-3000$ again since $46 \cdot 64 + 56 = 3000$.

*Proof.* The idea is that CHAR writes a digit in each byte as $30 + d_i$ and NUM discards the $30$ again, because $30 \equiv 0 \bmod 10$. Since $|n| < b^5 \le 10^{10}$, the magnitude has at most ten decimal digits $d_0 \cdots d_9$, and CHAR writes $30 + d_i$ in the $i$-th byte. A code is at most $39 < 64$, so it is a byte. NUM takes each byte modulo $10$, which is $d_i$, since $30 \equiv 0 \bmod 10$ and $0 \le d_i \le 9$. It forms $\sum d_i 10^{9-i} = |n|$, which is below $b^5$, so there is no overflow, and both instructions keep the sign of rA. For the converse, the number that NUM forms is $m = \sum d_i 10^{9-i} < b^5$ and its ten decimal digits are the $d_i$, so CHAR writes the codes $30 + d_i$ again. $\square$

The text that the devices handle is made of characters, and the code fixes the byte that stands for each.

**Definition C1.1.3.1.23 (the character code, TAOCP Section 1.3.1).** The text on the devices is a string of characters, and each character has a code in a byte, as in the table below. Codes $56$ and above are not used.

Node: 1.3.1-def-char · Lean: `TAOCP.MIX.charOf`

| Code | 0 | 1-9 | 10 | 11-19 | 20 | 21 | 22-29 | 30-39 | 40 | 41 | 42 | 43 | 44 | 45 | 46 | 47 | 48 | 49 | 50 | 51 | 52 | 53 | 54 | 55 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Character | space | A to I | Delta | J to R | Sigma | Pi | S to Z | 0 to 9 | . | , | ( | ) | + | - | * | / | = | $ | < | > | @ | ; | : | ' |

Every output instruction of MIX assumes this code, and the text fields of a program are written in it. The codes of the letters are not consecutive, because Delta, Sigma and Pi sit among them, so the code of a letter is not its place in the alphabet. That does not matter for a program that only copies text, but it does for one that compares or computes with letters.

The codes of a word of text are read off the table. The letters J to R have the codes $11, \ldots, 19$ in order, so $P = 11 + 6 = 17$, $R = 19$ and $N = 11 + 4 = 15$; the letter I is the ninth letter and has the code $9$; the letters S to Z have the codes $22, \ldots, 29$, so $T = 23$. Hence PRINT is the word $+\,17\;19\;9\;15\;23$. Digits have the code $30 + d$, so the text 2024 with a leading space has the codes $0, 32, 30, 32, 34$.

Last come the devices, which are what makes a MIX program able to read and write at all, and which differ from the other instructions in that they work while the processor goes on.

**Definition C1.1.3.1.24 (the input and output operations, TAOCP Section 1.3.1).** Each device has a number, a block size, given in the table below, and a state of busy or ready. IN with the unit in $F$ starts the transfer of one block from the device into the words $M, M + 1, \ldots$ and OUT starts the transfer of one block from those words to the device. Both take $1$ u in the processor, and the processor goes on while the device works. If the device is busy when IN, OUT or IOC is given, the processor waits until it is ready. JBUS jumps to $M$ if the unit $F$ is busy, and JRED jumps if it is ready, both taking $1$ u. IOC is the control instruction: for a tape, $M = 0$ rewinds, $M < 0$ skips back $|M|$ blocks or to the start of the tape, and $M > 0$ skips forward. For a disk or drum, $M$ should be $0$ and the unit is positioned by rX. For the line printer, $M = 0$ goes to the top of the next page. For the paper tape, $M = 0$ rewinds. On a disk or drum, the block of an IN, OUT or IOC is named by the content of rX. In character input the signs of all words are $+$, and on output the signs are ignored.

Node: 1.3.1-def-io · Lean: not yet stated

| Unit | Device | Block size in words |
|---|---|---|
| 0 to 7 | magnetic tape | 100 |
| 8 to 15 | disk or drum | 100 |
| 16 | card reader | 16 |
| 17 | card punch | 16 |
| 18 | line printer | 24 |
| 19 | typewriter terminal | 14 |
| 20 | paper tape | 14 |

The busy state is there so that input and output can overlap with computation: a program starts an output and does other work, then tests the device or simply gives the next command, which waits if it must. A program that reuses a buffer has to wait until the transfer from it is done.

A program that has put 24 words of text at 2000 prints them with OUT 2000(18). The processor spends $1$ u, and the line printer takes its own time; a block of $24$ words has $5 \cdot 24 = 120$ characters, which is one line. If the program must not change the words at 2000 before the line is out, it places before the first store into the buffer an instruction JBUS to its own address with the unit 18, which repeats until the printer is ready.

The times of the instructions are what the whole section was building toward, and they are collected in one table.

**Definition C1.1.3.1.25 (the table of times, TAOCP Section 1.3.1).** The unit of time is the u. The time of an instruction does not depend on the operands, with the values of the table below. The time of a program run is the sum of the times of the instructions that are run.

Node: 1.3.1-def-timing · Lean: `TAOCP.MIX.Instr.time`, `TAOCP.MIX.Instr.time_load`, `TAOCP.MIX.Instr.time_store`, `TAOCP.MIX.Instr.time_cmp`, `TAOCP.MIX.Instr.time_jump`, `TAOCP.MIX.Instr.time_move`

| Instruction | Time in u |
|---|---|
| NOP, HLT, ENT, ENN, INC, DEC, all jumps, IN, OUT, IOC, JBUS, JRED | 1, plus the idle time of IN, OUT, IOC, HLT |
| LD, LDN, ST, STJ, STZ, ADD, SUB, CMP, SLA, SRA, SLAX, SRAX, SLC, SRC | 2 |
| MUL, NUM, CHAR | 10 |
| DIV | 12 |
| MOVE with count $c$ | $1 + 2c$ |

The times are small integers so that sums are easy, and they keep the real ratios in mind: a load, a store or a comparison, which refers to the memory, costs one unit more than a jump or an address transfer, which does not, and a multiplication or a division costs much more. A program with $5$ loads, $3$ stores, $2$ additions, one multiplication and one jump takes $5 \cdot 2 + 3 \cdot 2 + 2 \cdot 2 + 10 + 1 = 10 + 6 + 4 + 10 + 1 = 31$ u.

To use the table on a loop one needs to know how often each instruction runs, and the sum over instructions says how to combine the two.

**Theorem C1.1.3.1.26 (the time of a program).** Let the instruction at the address $a$ run $N_a$ times in a run, and let it take $t_a$ u. The time of the run is $\sum_a N_a t_a$. A program with an initial part of time $T_0$ that runs once and a loop body of time $T$ that runs $n$ times has the time $T_0 + nT$. The program for the sum of $n$ words, given in the next part, takes $4n + 2$ u.

Node: 1.3.1-thm-time · Lean: not yet stated

This is the formula that Section 1.3.2 and the later chapters use all the time: the frequency of each instruction, found by reasoning about the program, multiplied by its time. The frequencies may depend on the data, as in the analysis of Section 1.2.10. In the program of the next part the frequencies are $1, 1, n, n, n$ and the times are $1, 1, 2, 1, 1$, so the sum is $1 + 1 + 2n + n + n = 4n + 2$.

*Proof.* The idea is to count the same total in two ways, by the order of execution and by address. The time of a run is the sum of the times of the executed instructions. Group the executions by address: the address $a$ contributes $t_a$ once for each of its $N_a$ executions, which gives $\sum_a N_a t_a$. The initial part contributes $T_0$ once and the body contributes $T$ in each of $n$ rounds, so the total is $T_0 + nT$. For the program below, $T_0 = 1 + 1 = 2$ and $T = 2 + 1 + 1 = 4$. $\square$

### Algorithms and programs

Section 1.3.1 contains no algorithm. To show how a MIX program is written and timed, as the programs of Section 1.3.2 are, this chapter adds one small program of its own, which is not in the book.

**Program C1.1.3.1.27 (the sum of $n$ words, a small example for this chapter).** The program adds the numbers in the $n \ge 1$ words at the addresses $1000, \ldots, 1000 + n - 1$, as the values of their words, and leaves the sum in rA. The input is $n$, set by the first instruction as $n - 1$ in rI1. The output is rA, and rI1 ends at $-1$.

Node: none

The index register counts down from $n - 1$ to $0$, so the address $1000 + \mathrm{rI}_1$ walks over the words from the last to the first, and the loop ends when the register becomes negative. For $n = 3$ the first instruction is ENT1 2.

| Location | Instruction | Time | Frequency |
|---|---|---|---|
| 3000 | ENT1 $n - 1$ | 1 | 1 |
| 3001 | ENTA 0 | 1 | 1 |
| 3002 | ADD 1000,1 | 2 | $n$ |
| 3003 | DEC1 1 | 1 | $n$ |
| 3004 | J1NN 3002 | 1 | $n$ |

For $n = 3$ and $b = 64$ the assembled words are $+\,0\;2\;0\;2\;49$, $+\,0\;0\;0\;2\;48$, $+\,15\;40\;1\;5\;1$, $+\,0\;1\;0\;1\;49$ and $+\,46\;58\;0\;3\;41$. The first has $C = 49$ because ENT1 is the operation code $48 + 1$ with $F = 2$, and ENTA has $C = 48$ with the same $F = 2$. In the third, $1000 = 15 \cdot 64 + 40$. The last has $3002 = 46 \cdot 64 + 58$ and $F = 3$ for the condition NN.

Take the words at 1000, 1001, 1002 to hold $5, 7, 2$. The table follows the state of the machine after each instruction, with the time added so far.

| Step | Instruction | Time added | Total time | rA | rI1 | rJ |
|---|---|---|---|---|---|---|
| 1 | ENT1 2 | 1 | 1 | 0 | 2 | 0 |
| 2 | ENTA 0 | 1 | 2 | 0 | 2 | 0 |
| 3 | ADD 1000,1 | 2 | 4 | 2 | 2 | 0 |
| 4 | DEC1 1 | 1 | 5 | 2 | 1 | 0 |
| 5 | J1NN 3002 | 1 | 6 | 2 | 1 | 3005 |
| 6 | ADD 1000,1 | 2 | 8 | 9 | 1 | 3005 |
| 7 | DEC1 1 | 1 | 9 | 9 | 0 | 3005 |
| 8 | J1NN 3002 | 1 | 10 | 9 | 0 | 3005 |
| 9 | ADD 1000,1 | 2 | 12 | 14 | 0 | 3005 |
| 10 | DEC1 1 | 1 | 13 | 14 | $-1$ | 3005 |
| 11 | J1NN 3002 | 1 | 14 | 14 | $-1$ | 3005 |

The run suggests why the program is right, and an invariant at the label 3002 makes the reason exact: rI1 $= k$ with $0 \le k \le n - 1$, and rA is the sum of the words at the addresses $1000 + j$ for $k < j \le n - 1$. At the first arrival $k = n - 1$ and the sum is empty, so rA $= 0$ holds. The body adds the word at $1000 + k$, so rA becomes the sum for $j \ge k$, and DEC1 makes the register $k - 1$, which restores the invariant for the new value of $k$. The jump J1NN goes back when $k - 1 \ge 0$ and falls through when $k - 1 = -1$, so the loop stops after exactly $n$ runs, since the register decreases by $1$ from the start value $n - 1$. At the exit $k = -1$ and rA is the sum over all $j$ with $0 \le j \le n - 1$. In the run above this is $5 + 7 + 2 = 14$.

The time is read from the frequencies. ENT1 and ENTA run once each, for $2$ u, and ADD, DEC1 and J1NN run $n$ times each, for $n(2 + 1 + 1)$ u, so the total is $4n + 2$ u. For $n = 3$ it is $14$ u, the last entry of the column of total times, and the jump register ends with $3005$. The byte size enters only the assembled words and not the run: with $b = 100$ the address $1000$ becomes the bytes $10\;0$ and $3002$ becomes $30\;2$, but the sums are small, so the sum is again $14$ and the time again $14$ u. The program is correct for every allowed $b$ as long as every partial sum has magnitude below $64^5$, since then no ADD overflows.

### The exercises

The first exercises teach the vocabulary on which every later one depends. Exercises 1 to 3 need only the definitions of the word, the byte and the field, and exercise 4 tests the definition of the effective address. Exercises 5 and 6 read a word as an instruction and run loads on one word, as the tables above do, and exercises 7 and 8 are on DIV, where the signs of the quotient and the remainder are the trap; exercise 7 asks for the rule in exact algebraic form. Exercises 9 to 11 ask which instructions can change the overflow toggle, the comparison indicator or rI1, and each is answered by reading the definitions of this chapter with that one question in mind. Exercises 12 to 14 turn the question around and ask for instructions with a given effect, and exercise 15 counts the characters in a block of each device.

The rest are programs, and they teach how to think in MIX. Exercises 16, 17 and 20 to 24 ask for programs, most of them twice, once as short as possible and once as fast as possible, so that the trade between space and time appears from the start. Exercises 18 and 19 go the other way: they give a program and ask what it does to the machine and how long it runs, which is the practice that Theorem C1.1.3.1.26 describes. Exercise 25 is an open design problem on an extension of MIX, and exercise 26, a card loader, is the hardest. Before going on to Section 1.3.2 it pays to trace one or two of these programs in a table, as the program above is traced.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 1.3.1-1 | 00 |  | K3 | not yet stated | not yet written |
| 1.3.1-2 | 02 |  | K3 | not yet stated | not yet written |
| 1.3.1-3 | 02 |  | K3 | not yet stated | not yet written |
| 1.3.1-4 | 00 |  | K3 | not yet stated | not yet written |
| 1.3.1-5 | 10 |  | K3 | not yet stated | not yet written |
| 1.3.1-6 | 10 | ▶ | K3 | not yet stated | not yet written |
| 1.3.1-7 | 15 | M | K1 | not yet stated | not yet written |
| 1.3.1-8 | 15 |  | K3 | not yet stated | not yet written |
| 1.3.1-9 | 15 | ▶ | K3 | not yet stated | not yet written |
| 1.3.1-10 | 15 |  | K3 | not yet stated | not yet written |
| 1.3.1-11 | 15 | ▶ | K3 | not yet stated | not yet written |
| 1.3.1-12 | 10 |  | K3 | not yet stated | not yet written |
| 1.3.1-13 | 10 | ▶ | K3 | not yet stated | not yet written |
| 1.3.1-14 | 20 |  | informal | not yet stated | not yet written |
| 1.3.1-15 | 10 |  | K3 | not yet stated | not yet written |
| 1.3.1-16 | 20 |  | informal | not yet stated | not yet written |
| 1.3.1-17 | 26 |  | informal | not yet stated | not yet written |
| 1.3.1-18 | 22 | ▶ | informal | not yet stated | not yet written |
| 1.3.1-19 | 14 | ▶ | K3 | not yet stated | not yet written |
| 1.3.1-20 | 20 |  | informal | not yet stated | not yet written |
| 1.3.1-21 | 24 | ▶ | informal | not yet stated | not yet written |
| 1.3.1-22 | 28 | ▶ | informal | not yet stated | not yet written |
| 1.3.1-23 | 27 |  | informal | not yet stated | not yet written |
| 1.3.1-24 | 21 |  | informal | not yet stated | not yet written |
| 1.3.1-25 | 30 | ▶ | informal | not yet stated | not yet written |
| 1.3.1-26 | 32 | ▶ | informal | not yet stated | not yet written |

### Lean

The Lean model is a machine for a byte size $b$ with $64 \le b \le 100$: a state of 4000 memory cells, the registers and the two indicators, and a step function that decodes the word at the location counter and runs it. Each family of instructions is a function on states written from the definitions above, so the model gives each instruction its meaning but proves nothing about it; the product and the quotient of Theorems C1.1.3.1.12 and C1.1.3.1.13 are computed, not proved. The proved facts are about the pieces: a word has magnitude below $b^5$ and a two-byte register below $b^2$, a field code decodes to its field, a store into a field followed by a load of that field gives the right end of the register with the right sign, and an instruction encodes into a word and decodes back. Further lemmas reduce a step to the function of its family and say which parts of the state it may change. For time, the model proves 2 u for loads, stores and comparisons, 1 u for jumps and address transfers and $1 + 2c$ u for MOVE, and it times a program by Hoare triples with an exact time, whose rules for a sequence and a loop add the times of the parts.

The model differs from the handbook in ways that matter to a reader. Most undefined cases, such as an address outside the memory, are faults on which the machine stops, but an overflowing division sets the toggle and leaves rA and rX as they were. The input and output instructions are not run at all: the machine stops with a fault when it meets one. A word is a sign and five bytes, so $+0$ and $-0$ are different words, while a register is read as an integer, in which they are equal. The character code covers the decimal digits only, and the capacity theorem appears only as the upper bounds $b^2$ and $b^5$, without $b^2 \ge 4096$. No statement exists for the range of an address with indexing, the algebra of the shifts, the overlap of MOVE, the inverse pair NUM and CHAR, or the time of a run as a sum over addresses, so those proofs of this chapter have no counterpart in Lean.

### Notes and history

MIX is a design made for the book. It has the usual parts of a machine of its time and nothing that would distract from counting steps. The rule that a byte holds between $64$ and $100$ values keeps a program from depending on the size of a byte, so that it is correct on a binary machine and on a decimal one.

The same plan runs through the chapters that follow. The capacity of the word fixes the largest number that a program may form, the times of the instructions are the weights in each analysis of a program, and the undefined cases mark the limits of a correct program. The author of the book later designed a machine, MMIX, with words of $64$ bits. The programs of Volume 1 are in MIX, and Fascicle 1 describes MMIX in the sections numbered 1.3.1´ and following.
