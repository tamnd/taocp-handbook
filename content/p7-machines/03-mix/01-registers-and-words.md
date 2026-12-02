---
title: Registers and words
follows: "1.3.1"
sources: [Knu97]
reads_with: []
requires: [P1, P7.1, P7.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Registers and words

### Statement

A program can use only what the machine holds, so the first task is to list the places that hold numbers and to bound what each can hold. Arithmetic can leave a bound, and the machine needs a rule for that case; the section ends with it. The list is the state $q$ of chapter 2 for MIX.

**Definition P7.3.1 (the state of MIX).** A MIX machine with byte size $b$ has these parts.

| part | name | holds | range of the magnitude |
|---|---|---|---|
| accumulator | A | a word: a sign and five bytes | $0$ to $b^5 - 1$ |
| extension | X | a word | $0$ to $b^5 - 1$ |
| index registers | I1 to I6 | a half word: a sign and two bytes | $0$ to $b^2 - 1$ |
| jump register | J | a half word with the sign always plus | $0$ to $b^2 - 1$ |
| memory | cells $0$ to $3999$ | a word each | $0$ to $b^5 - 1$ |
| overflow toggle | OV | on or off | |
| comparison indicator | CI | less, equal or greater | |
| counter | $p$ | the address of the next instruction | $0$ to $3999$ |
| clock | $t$ | the time used, in units $u$ | |
| status | | running, halted or fault | |

The registers A, X, I1 to I6 and J are the *registers*, and I1 to I6 are the *index registers*. The *value* of a word or of a half word is its sign times its magnitude, as in P7.1.

Lean: `TAOCP.MIX.State` has the fields `a`, `x`, `i` (a function from `Fin 6` to half words), `j`, `ov`, `cmp` (of type `Ordering`), `mem`, `pc`, `time` and `status`. The memory is `TAOCP.MIX.Mem`, a function from `Fin memSize` to `Word b`, with `TAOCP.MIX.memSize = 4000`. The status is `TAOCP.MIX.Status`, with the cases `running`, `halted` and `fault`, and the reason of a fault is a `TAOCP.MIX.Fault`. A word is `TAOCP.MIX.Word b` and a half word is `TAOCP.MIX.Half b`.

**Example P7.3.2.** The bytes of a word are digits in radix $b$. With $b = 64$ let A hold $-\,|\,5\,|\,0\,|\,12\,|\,63\,|\,7$. The magnitude is $5 \cdot 64^4 + 0 \cdot 64^3 + 12 \cdot 64^2 + 63 \cdot 64 + 7 = 83939271$, so the value of A is $-83939271$.

**Example P7.3.3.** The register I3 holds $+\,|\,1\,|\,40$. Its value is $1 \cdot 64 + 40 = 104$. The register J holds $+\,|\,47\,|\,3$ after a jump that comes from the cell $3010$, since $47 \cdot 64 + 3 = 3011$.

**Definition P7.3.4 (the byte size).** The byte size $b$ of MIX is a fixed number with $64 \le b \le 100$. A byte is a number from $0$ to $b - 1$.

**Theorem P7.3.5 (why $b \ge 64$).** A half word can hold every address of the memory if and only if $b^2 \ge 4000$. This holds for $b \ge 64$, and it fails for $b = 63$.

*Proof.* Compare the largest address with the largest magnitude of a half word. The addresses are $0, \dots, 3999$, so they fit in the magnitude of a half word exactly when $3999 \le b^2 - 1$, that is $b^2 \ge 4000$. For $b = 64$, $b^2 = 4096 \ge 4000$, and $b^2$ grows with $b$. For $b = 63$, $63^2 = 3969 < 4000$. $\square$

Lean: `TAOCP.MIX.ByteSize` is the class of the byte sizes $b$ with $64 \le b \le 100$.

**Example P7.3.6.** An address is stored as two bytes, the quotient and the remainder of division by $b$. For $b = 64$ the last address $3999$ has the bytes $62, 31$, since $62 \cdot 64 + 31 = 3999$. For $b = 100$ the same address is the bytes $39, 99$.

**Theorem P7.3.7 (range of the registers).** The magnitude of A and of X is less than $b^5$, so the value is between $-(b^5 - 1)$ and $b^5 - 1$. The magnitude of an index register and of J is less than $b^2$. For $b = 64$ these bounds are $1073741823$ and $4095$.

*Proof.* A word has five bytes, each less than $b$, so by the bound of a row in P7.1 the magnitude is at most $b^5 - 1$. The same holds for two bytes and $b^2 - 1$. For $b = 64$: $64^5 = 2^{30} = 1073741824$ and $64^2 = 4096$. $\square$

Lean: `TAOCP.MIX.Word.mag_lt`, `TAOCP.MIX.Half.mag_lt`, `TAOCP.MIX.Word.abs_value_lt` and `TAOCP.MIX.Half.natAbs_value_lt`.

**Example P7.3.8.** The bounds are attained, so a sum can leave them: add $1$ to the largest word, of value $1073741823$, and the true sum $1073741824$ is not a value of a word. The machine keeps the low part and raises a flag, as the next definition and theorem say.

**Definition P7.3.9 (the sum with a flag).** Let $w$ be a word with value $x$ and let $v$ be an integer. Put $r = x + v$. The *sum with a flag* of $w$ and $v$ is the word with the magnitude $|r| \bmod b^5$ and the flag that is *true* when $|r| \ge b^5$. The sign of the result is $+$ for $r > 0$, $-$ for $r < 0$, and the sign of $w$ for $r = 0$.

Lean: `TAOCP.MIX.Word.addInt` returns the pair of the word and the flag. The sign rule is `TAOCP.MIX.Sign.ofInt`.

**Theorem P7.3.10 (the overflow rule).** The instructions ADD and SUB, and INCA and DECA, replace A by the sum with a flag of A and the integer $v$, and they switch OV on when the flag is true. They never switch OV off. If the flag is false, the new value of A is $x + v$.

*Proof.* The first claim is the definition of the instructions in the model. The last claim holds because reduction modulo $b^5$ does nothing to a sum that fits: when $|r| < b^5$ the magnitude $|r| \bmod b^5$ is $|r|$ and the sign is the sign of $r$, so the value is $r$, except for $r = 0$, where both signs give the value $0$. $\square$

Lean: `TAOCP.MIX.Word.value_ofInt` is the last claim: the word of an integer $r$ with $|r| < b^5$ has the value $r$. The model sets `ov := s.ov || o` in `TAOCP.MIX.State.execAdd` and `TAOCP.MIX.State.addReg`, so a flag never turns OV off.

**Example P7.3.11.** Let A hold $+\,|\,63\,|\,63\,|\,63\,|\,63\,|\,63$ and add the word $+\,|\,0\,|\,0\,|\,0\,|\,0\,|\,2$. The sum is $1073741825$, the magnitude modulo $b^5$ is $1$, and the flag is true. A becomes $+\,|\,0\,|\,0\,|\,0\,|\,0\,|\,1$ and OV is on. The machine lost the high part, so the new value is the true sum minus $b^5$.

**Example P7.3.12.** Let A hold $-\,|\,63\,|\,63\,|\,63\,|\,63\,|\,60$, with the value $-(b^5 - 4) = -1073741820$, and subtract the word with the value $+10$. The true result is $-1073741830$, the magnitude modulo $b^5$ is $6$ and the flag is true. A becomes $-\,|\,0\,|\,0\,|\,0\,|\,0\,|\,6$ with OV on.

**Theorem P7.3.13 (no overflow for opposite signs).** If $x$ and $v$ are not both positive and not both negative, that is $xv \le 0$, then the sum of $x$ and $v$ does not overflow.

*Proof.* A sum of opposite signs lies between its terms, so it is no larger in magnitude than the larger term. If $x \ge 0 \ge v$ then $v \le x + v \le x$, so $|x + v| \le \max(|x|, |v|) < b^5$ because both are values of the words (an integer $v$ that comes from a word of the memory has $|v| < b^5$). The case $x \le 0 \le v$ is the same. $\square$

**Example P7.3.14.** A zero result shows how its sign is chosen. A holds $+1073741823$ and the cell holds $-1073741823$. The sum is $0$, no overflow. Since $r = 0$, the sign of the result is the sign of A: the result is $+0$. If A holds $-5$ and the cell holds $+5$, the result is $-0$. Both have the value $0$.

**Definition P7.3.15 (the comparison indicator).** The instructions CMPA, CMPX and CMP1 to CMP6 compare a register with a cell and set CI to *less*, *equal* or *greater* by the order of the values. No other instruction of the groups of this section changes CI.

Lean: `TAOCP.MIX.State.execCmp` sets `cmp` to `compare` of the two field values, an `Ordering`.

**Example P7.3.16.** If A holds $5$ and the cell holds $9$, then CMPA gives *less*. If A holds $-0$ and the cell holds $+0$, CMPA gives *equal*, since the comparison uses the values.

**Definition P7.3.17 (the start state of the model).** MIX does not say what the registers hold before a program runs, but a model needs a first state. The model starts with all registers $+0$, OV off, CI equal, the clock $0$, and the counter at the first instruction. A correct program must not use this choice.

Lean: `TAOCP.MIX.Program.init`, with `TAOCP.MIX.Program.init_time` and `TAOCP.MIX.Program.init_pc`. A `TAOCP.MIX.Program` is a memory image and a start address.

### Examples

**Two additions in a row.** Overflow can recur, and the toggle then shows nothing new. Let $b = 64$ and consider the machine with A $= +\,|\,0\,|\,0\,|\,0\,|\,0\,|\,9$, X $= -\,|\,1\,|\,2\,|\,3\,|\,4\,|\,5$, I1 $= +\,|\,0\,|\,10$, the other index registers $+0$, J $= +\,|\,0\,|\,0$, OV off, CI equal, $p = 3000$ and $t = 0$. Its values are $9$ for A, $-(64^4 + 2 \cdot 64^3 + 3 \cdot 64^2 + 4 \cdot 64 + 5) = -17314053$ for X and $10$ for I1. Now add the word with the value $1073741820$ twice. The first sum is $9 + 1073741820 = 1073741829 \ge b^5$, so A holds the magnitude $5$ and OV is on. The second sum is $5 + 1073741820 = 1073741825$, so A holds $1$ and OV stays on. After the two additions the value of A is $1$ and OV is on, while the true sum $2147483649$ is $2 b^5 + 1$. The machine keeps the sum modulo $b^5$, and the toggle records only that something was lost, not how much.

**The sign of zero.** A word has two zeros, and a test must not tell them apart. Start with A $= -3$. Run SUB with a cell of value $-3$. The result is $0$ and A has the sign minus: $-0$. A jump instruction that tests the sign of A, as JAN does, treats $-0$ as zero, because the test uses the value, so JAN does not jump and JAZ jumps. The next section lists the jumps.

### Exercises

Exercises 1 to 4 and 8 compute with words, through overflow and a zero result; Exercises 5 to 7 prove statements of this section.

1. [10] With $b = 64$ give the value of the register A that holds $+\,|\,2\,|\,0\,|\,0\,|\,0\,|\,1$.
2. [10] With $b = 64$ what are the largest value of A and the largest value of an index register?
3. [15] With $b = 64$ let A hold $+1073741823$ and run ADD with a cell of value $+2$. Give the value of A and the state of OV.
4. [15] A holds $-5$ and OV is on. Run ADD with a cell of value $+5$. Give A, with its sign, and OV.
5. [M22] Show that if two integers $x$ and $v$ are values of words and $x + v$ overflows, then $x$ and $v$ have the same sign, and the machine result has the value $x + v - b^5$ when both are positive.
6. [M25] How many different words are there for the byte size $b$? How many different values do they have? Give both numbers for $b = 64$.
7. [M20] Show that a machine with the byte size $b = 63$ could not address all the cells, and find the least $b$ with $b^2 \ge 4000$.
8. [15] The instruction JMP in the cell $3010$ is run. What does J hold, as a half word, with $b = 64$?

### Lean

The Lean model defines the word and the half word by sign and magnitude, the state with the parts of the table above, and the memory as a function on 4000 cells. It proves the bounds on the magnitudes and the exact value of an integer that fits in a word, and its sum with a flag can switch the toggle on but never off. The statements on the sign of a zero sum and on opposite signs are not proved in Lean.

### Notes and history

MIX copies the shape of the computers of the early 1960s: a word of sign and magnitude, an accumulator with an extension register, and index registers. The byte size is left open so that a program works on a binary and on a decimal machine, and the model takes it as a parameter within the bounds of this section. The start state is a convention of the model, which MIX leaves open.
