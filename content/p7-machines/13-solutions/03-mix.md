---
title: Solutions to Chapter 3
sources: [Knu97]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 3: MIX as a case study

### Section 3.1: Registers and words

**Exercise 3.1-1.** The magnitude is $2 \cdot 64^4 + 1 = 33554432 + 1 = 33554433$ and the sign is plus, so the value is $33554433$.

**Exercise 3.1-2.** The largest word has five bytes of $63$, so its value is $64^5 - 1 = 1073741823$. An index register has two bytes, so its largest value is $64^2 - 1 = 4095$.

**Exercise 3.1-3.** The true sum is $1073741823 + 2 = 1073741825 = 64^5 + 1$. The magnitude modulo $64^5$ is $1$ and the sign is plus, so A $= +1$. The sum is at least $64^5$, so OV is on.

**Exercise 3.1-4.** The true sum is $-5 + 5 = 0$, so there is no overflow and OV stays on, since no instruction of this group switches it off. A gets the value zero with the sign of the old A, which is minus, so A $= -0$.

**Exercise 3.1-5.** Only operands of one sign can overflow, and then the true sum has magnitude below $2b^5$. Let $x + v$ overflow. If $x$ and $v$ are not both positive and not both negative, the theorem on opposite signs says that there is no overflow, so they are both positive or both negative. In the first case $b^5 \le x + v \le 2(b^5 - 1) < 2 b^5$, so the magnitude modulo $b^5$ is $x + v - b^5$, and the sign is plus. In the second case the same holds for the magnitudes, and the result is $-(|x| + |v| - b^5) = x + v + b^5$.

**Exercise 3.1-6.** Count the words and merge the two zeros. A word has $2$ signs and $b^5$ rows of bytes, so there are $2 b^5$ words. The two words $+0$ and $-0$ have the value $0$, and each other word has its own value, so the number of values is $2 b^5 - 1$. For $b = 64$: $2 \cdot 2^{30} = 2147483648$ words and $2147483647$ values.

**Exercise 3.1-7.** The address $3999$ must fit in a magnitude below $b^2$. For $b = 63$, $63^2 = 3969 < 4000$, so the addresses $3969$ to $3999$ do not fit. Since $64^2 = 4096 \ge 4000$, the least $b$ is $64$.

**Exercise 3.1-8.** J holds the address of the next instruction, $3011$. Since $3011 = 47 \cdot 64 + 3$, J holds $+\,|\,47\,|\,3$.

### Section 3.2: Instruction format and timing

**Exercise 3.2-1.** $AA = 500 = 7 \cdot 64 + 52$, $I = 1$, $F = 8 \cdot 1 + 2 = 10$ and $C = 8 + 3 = 11$. The word is $+\,|\,7\,|\,52\,|\,1\,|\,10\,|\,11$.

**Exercise 3.2-2.** The address is $1 \cdot 64 + 2 = 66$ with the sign plus, $I = 0$, $F = 5$, the field $(0:5)$, and $C = 26 = 24 + 2$, a store of I2. The instruction is ST2 $66$. It takes $2u$.

**Exercise 3.2-3.** For LDA $20,2$ the address is $M = 20 - 30 = -10$. The cell $-10$ does not exist, so the model stops with the address fault. For ENTA $20,2$ the address is also $-10$, but the instruction does not read the memory, and A becomes $-10$. For LDA $-20,2$ the address is $-50$, and the model stops with the address fault.

**Exercise 3.2-4.** LDA takes $2$, MUL takes $10$, STA takes $2$ and STX takes $2$. The sum is $16$ units.

**Exercise 3.2-5.** Let $F = 8L + R$ with $0 \le R \le 5 < 8$. Then $L = \lfloor F / 8 \rfloor$ and $R = F \bmod 8$ by the uniqueness of the division with remainder. The pairs with $0 \le L \le R \le 5$ number $6 + 5 + 4 + 3 + 2 + 1 = 21$, one for each $L$ with $6 - L$ values of $R$. The largest code is $8 \cdot 5 + 5 = 45$.

**Exercise 3.2-6.** DIV is the division with remainder of the double word by $|v|$. Write $N = |a|\,b^5 + |x|$. Then $q = \lfloor N / |v| \rfloor$ and $r = N \bmod |v|$ satisfy $N = q|v| + r$ and $0 \le r < |v|$ by the division with remainder of P1. A DIV that does not overflow has $|a| < |v|$, so $|a| \le |v| - 1$, and since $|x| \le b^5 - 1$, $N \le (|v| - 1)\,b^5 + b^5 - 1 < |v|\,b^5$, so $q < b^5$. Both $q$ and $r$ fit in a word.

**Exercise 3.2-7.** The product is $5 \cdot 64^4 \cdot 64 = 5 \cdot 64^5$. The high part is $5$ and the low part is $0$. A $= +5$ and X $= +0$.

**Exercise 3.2-8.** The dividend is $0 \cdot 64^5 + 1000 = 1000$ and the divisor is $64 > 0$, so the division is allowed. $1000 = 15 \cdot 64 + 40$. A $= +15$ and X $= +40$.

**Exercise 3.2-9.** LDA $m$ with the default field $(0:5)$ puts the whole word $w$ of the cell in A. STA $m$ with $(0:5)$ puts the whole word of A in the cell, so the cell holds $w$, the old contents.

**Exercise 3.2-10.** ENT1 $5000$ is a fault: $5000 \ge 4096 = 64^2$, so it does not fit in the two bytes of an index register, and the model stops with the register fault. ENT1 $4095$ is allowed. INC1 $1$ with I1 $= 4095$ gives $4096$, which does not fit, so it is a fault of the same kind.

### Section 3.3: Jumps, shifts, MOVE and conversion

**Exercise 3.3-1.** With $p = 3500$, J holds the address of the next cell, $3021 = 47 \cdot 64 + 13$, so J $= +\,|\,47\,|\,13$.

**Exercise 3.3-2.** The value of A is $0$. JAN needs $< 0$, so no. JAZ needs $= 0$, so yes. JAP needs $> 0$, so no. JANN needs $\ge 0$, so yes. JANZ needs $\ne 0$, so no. JANP needs $\le 0$, so yes.

**Exercise 3.3-3.** In the first run OV is on. JNOV switches it off and does not jump, so control goes to the next cell. In the second run OV is off, so JNOV jumps to $T$ and sets J. OV stays off.

**Exercise 3.3-4.** The magnitude of A is $5 \cdot 64^4 + 6 \cdot 64^3 + 7 \cdot 64^2 + 8 \cdot 64 + 9$. SLA $2$ drops the bytes $5, 6$ and appends two zeros: $+\,|\,7\,|\,8\,|\,9\,|\,0\,|\,0$. SRA $3$ drops the bytes $8, 9$ and the byte $7$ and puts zeros on the left: $+\,|\,0\,|\,0\,|\,0\,|\,5\,|\,6$.

**Exercise 3.3-5.** The ten bytes are $1, 2, 3, 4, 5, 6, 7, 8, 9, 10$. A turn right by $3$ moves the last three, $8, 9, 10$, to the front: $8, 9, 10, 1, 2, 3, 4, 5, 6, 7$. So A $= +\,|\,8\,|\,9\,|\,10\,|\,1\,|\,2$ and X $= +\,|\,3\,|\,4\,|\,5\,|\,6\,|\,7$. The signs stay.

**Exercise 3.3-6.** Shifting left by $k$ keeps the low $5-k$ bytes. Write $m = q\,b^{5-k} + r$ with $0 \le r < b^{5-k}$. Then $m\,b^k = q\,b^5 + r\,b^k$ and $r\,b^k < b^5$, so $m\,b^k \bmod b^5 = r\,b^k$. The floor of $r\,b^k / b^k$ is $r$. So the magnitude after the two shifts is $r = m \bmod b^{5-k}$. For $k = 0$ it is $m \bmod b^5 = m$, and for $k = 5$ it is $0$.

**Exercise 3.3-7.** A turn of ten bytes right by $r$ places is a turn left by $10 - r$. By the definition, SRC by $k$ is the turn left by $10 - (k \bmod 10)$ places, which for $k$ not a multiple of $10$ is SLC by $10 - (k \bmod 10)$. If $k$ is a multiple of $10$, SRC by $k$ turns right by $k \bmod 10 = 0$ places, and SLC by $10 - 0 = 10$ is the identity by the theorem on rotations, so both are the identity.

**Exercise 3.3-8.** MOVE copies one word at a time upward, so a short overlap repeats the pattern. Here $s = 1002 - 1000 = 2$ and $F = 4$, so $0 < s < F$. The new cell $1002 + k$ holds the old cell $1000 + (k \bmod 2)$, so the cells $1002$ to $1005$ hold $a, b, a, b$. The cells $1000$ and $1001$ are not changed. The six cells are $a, b, a, b, a, b$. I1 $= 1006$. The time is $1 + 2 \cdot 4 = 9$.

**Exercise 3.3-9.** The fragment is ENT1 $2001$ followed by MOVE $2000(60)$. Here $s = 1$, so each of the $60$ cells gets the word of the cell $2000$. The time is $1 + (1 + 120) = 122$.

**Exercise 3.3-10.** The digits of $1000$ are $0000001000$. A $= +\,|\,30\,|\,30\,|\,30\,|\,30\,|\,30$ and X $= +\,|\,30\,|\,31\,|\,30\,|\,30\,|\,30$. The time is $10u$.

**Exercise 3.3-11.** NUM reads each byte only modulo $10$, so it undoes CHAR, but CHAR cannot restore the bytes that NUM reduced. The magnitude $m$ of A is below $b^5 \le 10^{10}$, so CHAR writes the digits $d_0, \dots, d_9$ of $m$ in ten places, and each byte is $30 + d_i$, which is $d_i$ modulo $10$. NUM takes each byte modulo $10$ and forms $\sum d_i 10^{9-i} = m$, so A gets $m$ back. For the second part take A $= +0$ and X $= +\,|\,0\,|\,0\,|\,0\,|\,0\,|\,5$. NUM gives A $= +5$. CHAR then gives A $= +\,|\,30\,|\,30\,|\,30\,|\,30\,|\,30$ and X $= +\,|\,30\,|\,30\,|\,30\,|\,30\,|\,35$, which is not the old A X.

**Exercise 3.3-12.** One pass takes $T + 1 + 1 = T + 2$. I1 takes the values $n, n - 1, \dots, 1$ at the start of the passes, and the last J1P does not jump, so there are $n$ passes. The time is $n(T + 2)$.

### Section 3.4: Three programs

**Exercise 3.4-1.** The time is $4n + 7$. For $n = 5$ it is $27$ and for $n = 50$ it is $207$.

**Exercise 3.4-2.** Run S by hand on the table $x_1 = 6$, $x_2 = -1$. It reads $x_2$ first.

| step | cell | instruction | A | I1 | clock |
|---|---|---|---|---|---|
| 1 | $3000$ | ENTA $0$ | $0$ | $0$ | $1$ |
| 2 | $3001$ | LD1 $1000$ | $0$ | $2$ | $3$ |
| 3 | $3002$ | J1Z $3006$ | $0$ | $2$ | $4$ |
| 4 | $3003$ | ADD $1000,1$ | $-1$ | $2$ | $6$ |
| 5 | $3004$ | DEC1 $1$ | $-1$ | $1$ | $7$ |
| 6 | $3005$ | J1P $3003$ | $-1$ | $1$ | $8$ |
| 7 | $3003$ | ADD $1000,1$ | $5$ | $1$ | $10$ |
| 8 | $3004$ | DEC1 $1$ | $5$ | $0$ | $11$ |
| 9 | $3005$ | J1P $3003$ | $5$ | $0$ | $12$ |
| 10 | $3006$ | STA $1999$ | $5$ | $0$ | $14$ |
| 11 | $3007$ | HLT | $5$ | $0$ | $15$ |

The sum is $5$ and the time is $15 = 4 \cdot 2 + 7$.

**Exercise 3.4-3.** Add in the order of S, from the last word to the first. S reads $x_2 = 1$ first and A becomes $1$. It then adds $x_1 = 1073741823$ and the true sum is $1073741824 = 64^5$. The magnitude modulo $64^5$ is $0$, the sign is plus, so A $= +0$ and OV is on. For the table $-1073741823, -2$ the first word read is $-2$, so A $= -2$. Then the true sum is $-1073741825 = -(64^5 + 1)$. The magnitude modulo $64^5$ is $1$ and the sign is minus. So A $= -1$ and OV is on.

**Exercise 3.4-4.** The word $1073741823$ has $10$ digits, so $d = 10$. The loop runs $10$ passes, with X $= 1073741823, 107374182, \dots, 1$ at the heads of the passes, and X $= 0$ after the last pass. The time is $16 \cdot 10 + 7 = 167$.

**Exercise 3.4-5.** The divisor $2$ makes each pass halve X, so D now counts binary digits. The loop ends at the first $j \ge 1$ with $\lfloor |n| / 2^j \rfloor = 0$, that is $2^j > |n|$. So I2 is the number of bits of $|n|$, with $1$ for $n = 0$. The invariant and the time $16 d + 7$ hold with $d$ the number of bits, since the pass has the same cost. For $n = 1000$, $2^9 = 512 \le 1000 < 1024 = 2^{10}$, so $d = 10$ and the time is $167$.

**Exercise 3.4-6.** Check each instruction that can fault. DIV overflows when $|v| \le |a|$. At each DIV the register A holds $+0$ (it is set by ENTA at the start and by SRAX at the end of each pass), and $|v| = 10 > 0$, so there is no overflow and OV stays as it was. The count I2 is at most $10$ for a word below $64^5$, since $|n| < 10^{10}$, and so it fits in two bytes. The effective address of each instruction is the address of its word, since the index is $0$ and the cells are in $0$ to $3999$. The shift count $5$ is not negative. So no fault occurs.

**Exercise 3.4-7.** C takes $2 \cdot 20 + 3 = 43$ and L takes $6 \cdot 20 + 2 = 122$. A MOVE of $20$ words is allowed since $20 \le 63$.

**Exercise 3.4-8.** A copy is right when no cell is overwritten before it is read, so compare the order of the steps. The loop L runs the steps for $k = n - 1, n - 2, \dots, 0$, and step $k$ copies the cell $M + k$ to the cell $M + s + k$. A cell $M + j$ with $0 \le j < n$ is written only by the step $k = j - s$, and it is read by the step $j$. If $s \ge 0$ then $j - s \le j$, so the writing step comes at or after the reading step, and the copy is right. If $s \le -n$ no cell is both read and written, and the copy is right. If $-n < s < 0$, take $j = n - 1 + s$, so $0 \le j < n - 1$. The step $j - s = n - 1$ is the first step and writes the cell $M + j$ before the step $j$ reads it, so the copy reads a new value and is wrong. So L is correct exactly when $s \ge 0$ or $s \le -n$. MOVE is correct exactly when $s \le 0$ or $s \ge n$, by the theorem of the section. Both are correct for $s = 0$. A copy to a higher address that overlaps must run from the top down, as L does, and a copy to a lower address must run from the bottom up, as MOVE does.

**Exercise 3.4-9.** Let I1 run up from $-n$ to $-1$, against a base address just past the table. The program: ENTA $0$, ENT1 $-n$, a loop of ADD $1001 + n, 1$, INC1 $1$, J1N to the ADD, then STA $1999$ and HLT. With I1 $= -n, \dots, -1$ the ADD reads the cells $1001, \dots, 1000 + n$. The time is $1 + 1 + n(2 + 1 + 1) + 2 + 1 = 4n + 5$. For $n = 0$ the program runs the ADD once with I1 $= 0$, which adds the word of the cell $1001$, that is not part of the table, and then INC1 gives $1$ and the jump is not taken. The result is wrong: for $n = 0$ the loop needs a test before the first pass.

**Exercise 3.4-10.** The new instructions are STA $1003$ ($2u$), LDX $1003$ ($2u$) and ENTA $0$ ($1u$), which is $5u$ in place of $2u$. A pass takes $12 + 1 + 5 + 1 = 19$ units, and the total is $1 + 2 + 1 + 19 d + 2 + 1 = 19 d + 7$. The stored word has the sign plus and the value of the quotient, so X gets the quotient, and ENTA clears A for the next DIV. For $n = 805$ the time is $19 \cdot 3 + 7 = 64$.
