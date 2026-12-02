---
title: Solutions to Chapter 4
sources: [Knu97, Knu05]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 4: MMIX as a case study

### Section 4.1: Registers and memory

**Exercise 4.1-1.** The aligned address is $\#2005 - (\#2005 \bmod 8) = \#2005 - 5 = \#2000$. The machine does not fault. It loads the octa at $\#2000$.

**Exercise 4.1-2.** The bytes from $\#4000$ are $00, FF, 00, FF, 00, FF, 00, FF$. The byte at $\#4003$ is $\#FF = 255$. The wyde at $\#4002$ has the bytes $00, FF$, so it is $\#00FF = 255$. The tetra at $\#4004$ has the bytes $00, FF, 00, FF$, so it is $\#00FF00FF = 16711935$.

**Exercise 4.1-3.** The registers $\$0$ to $\$4$ are local, so $\$4$ is local. The registers $\$5$ to $\$249$ are marginal, so $\$5$ and $\$249$ are marginal. The registers $\$250$ to $\$255$ are global, so $\$250$ and $\$255$ are global. A read of $\$9$ gives $0$. A write to $\$9$ sets $\$5, \dots, \$8$ to $0$, sets rL to $10$ and stores the value in $\$9$.

**Exercise 4.1-4.** The rule for a global register changes only that register, so rL is not changed. A local register $\$k$ has $k < \text{rL}$, and the rule that raises rL applies to a marginal register only, so a write to $\$k$ leaves rL as it is.

**Exercise 4.1-5.** The aligned wydes start at the even addresses $0, 2, \dots, 2^{64} - 2$, and there are $2^{64}/2 = 2^{63}$ of them. An aligned octa starts at a multiple $a'$ of $8$. The wydes at $a', a'+2, a'+4, a'+6$ are aligned, since $a'$ is even, and they cover the bytes $a'$ to $a'+7$. The tetras at $a'$ and $a'+4$ are aligned, since $4 \mid a'$, and they cover the same bytes.

**Exercise 4.1-6.** LDB of the byte $\#80 = 128$ gives $128 - 256 = -128$, which is the octa $\#FFFFFFFFFFFFFF80$. LDBU gives $\#0000000000000080$. LDW of the wyde $\#8000 = 32768$ gives $32768 - 65536 = -32768$, which is $\#FFFFFFFFFFFF8000$. LDWU gives $\#0000000000008000$.

**Exercise 4.1-7.** Sign extension is injective, and the two sets have the same size. If $\text{sx}_n(v) = \text{sx}_n(v')$ then $v \equiv v' \pmod{2^{8n}}$ by the theorem on sign extension. Both numbers are in $[0, 2^{8n})$, so $v = v'$. Both the domain and the range have $2^{8n}$ elements, so the injective map is a bijection. For $n = 1$ take $0 \le v \le 127$. Then $255 - v \ge 128$ and the sum is $v + (255 - v - 256) = -1$. For $128 \le v \le 255$ the number $255 - v$ is in $[0, 127]$ and the sum is $(v - 256) + (255 - v) = -1$.

**Exercise 4.1-8.** The tetra $\#FFFE0001$ is $4294836225$. Its top bit is set, so its signed value is $4294836225 - 2^{32} = -131071$. LDT gives the octa $\#FFFFFFFFFFFE0001$. LDTU gives $\#00000000FFFE0001 = 4294836225$. The bytes at $\#5002$ and $\#5003$ are $00, 01$, so the wyde is $\#0001 = 1$, and LDW gives $1$.

**Exercise 4.1-9.** The address $\#6003$ has the aligned wyde at $\#6002$. STW writes the low $16$ bits of the register as two bytes: the high one at $\#6002$ and the low one at $\#6003$. So the byte at $\#6003$ is the low byte of the register. The two bytes at $\#6002$ and $\#6003$ may change, and no other byte changes.

**Exercise 4.1-10.** Let the aligned tetra have the bytes $b_0, b_1, b_2, b_3$. Its value is $256^3 b_0 + 256^2 b_1 + 256 b_2 + b_3$. The aligned wyde at $a'$ has the value $256 b_0 + b_1$ and the aligned wyde at $a' + 2$ has the value $256 b_2 + b_3$. Since $256^2 (256 b_0 + b_1) + (256 b_2 + b_3)$ is the first sum, the claim holds. Both wydes are aligned because $a'$ is a multiple of $4$.

### Section 4.2: Instructions and their cost

**Exercise 4.2-1.** SUB has the code $\#24$ and SUBI has $\#25$. The tetras are $\#24070809$ and $\#25070809$.

**Exercise 4.2-2.** The bytes are $\#8D, 01, 02, 08$. The code $\#8D$ is the immediate form of LDO ($\#8C$). The instruction is LDO $\$1,\$2,8$.

**Exercise 4.2-3.** For $(-7, 2)$: $q = \lfloor -3.5 \rfloor = -4$ and rR $= -7 + 8 = 1$. For $(7, -2)$: $q = \lfloor -3.5 \rfloor = -4$ and rR $= 7 - 8 = -1$. For $(-7, -2)$: $q = \lfloor 3.5 \rfloor = 3$ and rR $= -7 + 6 = -1$. The signs of the remainders are those of the divisors, and each satisfies the theorem on the remainder.

**Exercise 4.2-4.** The fraction $t - q$ lies in $[0, 1)$, and multiplying by $z < 0$ turns this interval round. Let $z < 0$ and $t = y / z$, $q = \lfloor t \rfloor$, so $0 \le t - q < 1$. Then $r = z(t - q)$, and so $z < z(t - q) \le 0$, which is $z < r \le 0$.

**Exercise 4.2-5.** Split by the sign class, negative or nonnegative, and compare the true difference with the range. Let $s = y - z$ be the true difference. Case 1: $y$ and $z$ are both negative, or both nonnegative. Then $-2^{63} < s < 2^{63}$ and there is no overflow. Case 2: $y \ge 0 > z$. Then $s > 0$, and there is an overflow if and only if $s \ge 2^{63}$. Then the octa has the signed value $s - 2^{64} < 0$, which is the class of $z$. If there is no overflow the result is $s > 0$, the other class from $z$. Case 3: $y < 0 \le z$. Then $s < 0$, and there is an overflow if and only if $s < -2^{63}$. Then the octa has the signed value $s + 2^{64} > 0$, which is the class of $z$. If there is no overflow the result is $s < 0$, the other class from $z$. So the overflow occurs if and only if $y$ and $z$ are of opposite classes and the computed difference is in the class of $z$.

**Exercise 4.2-6.** The product is $2^{65} - 2 = 2^{64} + (2^{64} - 2)$. So $\$X = 2^{64} - 2 = \#FFFFFFFFFFFFFFFE$ and rH $= 1$.

**Exercise 4.2-7.** For $7x$: SL $\$1,\$0,3$ gives $8x$, then SUB $\$1,\$1,\$0$ gives $7x$. For $25x$: $4$ADDU $\$1,\$0,\$0$ gives $5x$, then $4$ADDU $\$1,\$1,\$1$ gives $4 \cdot 5x + 5x = 25x$. Each pair costs $2\upsilon$.

**Exercise 4.2-8.** The octa $\#0001000200030004$ has four nonzero wydes: SETH $\$0,\#0001$, INCMH $\$0,\#0002$, INCML $\$0,\#0003$, INCL $\$0,\#0004$. That is $4$ instructions. The octa $\#DEADBEEF00000000$ has two nonzero wydes: SETH $\$0,\#DEAD$ and INCMH $\$0,\#BEEF$. The value $0$ takes SETL $\$0,0$, one instruction.

**Exercise 4.2-9.** The upper bound is the construction, and the lower bound follows from a count of nonzero wydes. The proof of the theorem uses one SET form for the highest nonzero wyde and one INC form for each lower nonzero wyde, so it uses one instruction for each nonzero wyde. For the lower bound let $N$ be the number of nonzero wydes of the register. One instruction raises $N$ by at most $1$. A SET form leaves at most one nonzero wyde, so $N \le 1$ afterwards. An INC form adds $c \cdot 2^{16j}$ with $0 \le c < 2^{16}$. If there is no carry out of the wyde $j$, only that wyde changes, and $N$ rises by at most $1$. If there is a carry, the wyde $j$ held a nonzero number before, so it adds nothing to $N$, and the carry goes up through the wydes that are $\#FFFF$, which become $0$ and lower $N$. It ends in a wyde that is not $\#FFFF$, which may rise from $0$ to $1$, or it is lost at the top. So in total $N$ rises by at most $1$. A list of $m$ instructions that starts with a SET form ends with $N \le m$. To reach the $k$ nonzero wydes of $v$ the list needs $m \ge k$.

**Exercise 4.2-10.** The block LDO, ADD, MULI, STO costs $(\mu + \upsilon) + \upsilon + 10\upsilon + (\mu + \upsilon) = 13\upsilon + 2\mu$. With DIVI in place of MULI it costs $(\mu + \upsilon) + \upsilon + 60\upsilon + (\mu + \upsilon) = 63\upsilon + 2\mu$.

**Exercise 4.2-11.** NEG $\$1,0,\$0$ puts $0 - x$ in $\$1$, and CSN $\$0,\$0,\$1$ puts $\$1$ in $\$0$ if $\$0$ is negative. For $x \ge 0$ the value of $\$0$ stays. For $x < 0$ it becomes $-x$. For $x = -2^{63}$ the value $-x = 2^{63}$ is not in the signed range, so NEG gives the octa $\#8000000000000000$ again and sets the flag V. CSN copies it, so $\$0$ is still $-2^{63}$. The absolute value of this number does not exist in the range.

### Section 4.3: Branches and subroutines

**Exercise 4.3-1.** BZ is $\#42$. The forward offset is $5$, so $YZ = \#0005$, and the tetra is $\#42030005$. BN is $\#40$ and its backward form is $\#41$. The offset $-1$ gives $YZ = 2^{16} - 1 = \#FFFF$, so the tetra is $\#4102FFFF$.

**Exercise 4.3-2.** The plain branch costs $3n - 2$: $1, 4, 7, 28$ for $n = 1, 2, 3, 10$. The probable branch costs $n + 2$: $3, 4, 5, 12$. All numbers are in $\upsilon$.

**Exercise 4.3-3.** The plain branch costs $3\upsilon$ in the $t$ passes where it is taken and $\upsilon$ in the $n - t$ passes where it is not, so $3t + (n - t) = n + 2t$. The probable branch costs $\upsilon$ when it is taken and $3\upsilon$ otherwise, so $t + 3(n - t) = 3n - 2t$. The probable branch is cheaper when $3n - 2t < n + 2t$, that is $n < 2t$. The two are equal when $n = 2t$.

**Exercise 4.3-4.** The callee has rL $= 7 - 3 - 1 = 3$. Its $\$0$ is the old $\$4$. After POP $1$,$0$ the caller has rL $= 3 + 1 = 4$, and after POP $0$,$0$ it has rL $= 3$.

**Exercise 4.3-5.** With $X = 0$ the instruction saves no register. The callee has rL $= 3 - 0 - 1 = 2$, and its $\$0$ and $\$1$ are the old $\$1$ and $\$2$. The old $\$0$ is not passed. After POP $1$,$0$ the caller has rL $= 1$ and only $\$0$ is local, with the result. So the caller keeps none of its registers, and the old $\$1$ and $\$2$ are given to the callee and are gone.

**Exercise 4.3-6.** The stack is last in, first out, so the POP of C removes only the top entry. Let A run PUSHJ $\$X$,B. This pushes the entry $E_1 = (a_0, \dots, a_{X-1}; X)$. B then runs PUSHJ $\$Y$,C, which pushes $E_2$ above $E_1$. The POP of C removes the top entry, which is $E_2$, and restores the registers of B. B goes on and runs its POP, which removes the top entry. The top entry is now $E_1$, since $E_2$ is gone. So the POP of B restores $a_0, \dots, a_{X-1}$ as the registers $\$0, \dots, \$(X-1)$ of A. No instruction of B or of C reads or writes an entry of the stack, so $E_1$ is as it was. The registers of A are the same before the call of B and after it.

**Exercise 4.3-7.** After the first PUSHJ and its return, rJ holds the address after the first PUSHJ. The second PUSHJ sets rJ to the address after the second PUSHJ, whatever rJ was. B returns to that address, so the second call returns correctly without a PUT. At the end of A, rJ holds the address after the second PUSHJ, which is in A, and the POP of A would jump there (the theorem on the return address). So A must run PUT rJ with the saved value after the second call and before its POP. One PUT, placed after the last call, is enough.

**Exercise 4.3-8.** The caller has PUSHJ $\$2$,F and, as the next instruction, JMP Err. The code after the JMP is the success path. The function F ends with POP $1$,$0$ on error, which goes to $\text{rJ} + 0$, that is the JMP Err. It ends with POP $1$,$1$ on success, which goes to $\text{rJ} + 4$, the instruction after the JMP. The result is in $\$2$ in both cases.

**Exercise 4.3-9.** The forward form has $YZ \le 2^{16} - 1$, so it reaches $4(2^{16} - 1) = 262140$ bytes ahead. The backward form has $d = YZ - 2^{16} \ge -2^{16}$, so it reaches $4 \cdot 2^{16} = 262144$ bytes back.

### Section 4.4: Three programs

**Exercise 4.4-1.** The formula is $(4n + 5)\upsilon + n\mu$. For $n = 0$: $5\upsilon$. For $n = 1$: $9\upsilon + \mu$. For $n = 100$: $405\upsilon + 100\mu$.

**Exercise 4.4-2.** The formula is $(4k + 4)\upsilon$. For $x = \#FF$, $k = 8$ and the cost is $36\upsilon$. For $x = 2^{63}$, $k = 1$ and the cost is $8\upsilon$. For $x = 2^{63} + 1$, $k = 2$ and the cost is $12\upsilon$.

**Exercise 4.4-3.** Subtracting $1$ clears the lowest one bit and sets the bits below it. If $x = 0$ then $x - 1$ is the octa $2^{64} - 1$, and $0$ AND anything is $0$. If $x \ne 0$ let $j$ be the position of its lowest one bit, so $x = y\,2^{j+1} + 2^j$ with $y \ge 0$. Then $x - 1 = y\,2^{j+1} + (2^j - 1)$. So $x$ AND $(x - 1) = y\,2^{j+1}$, which is $x$ with the lowest one bit cleared. It is $0$ if and only if $y = 0$, that is if $x = 2^j$ for some $j$.

**Exercise 4.4-4.** Without the guard the cost for $n \ge 1$ is $2\upsilon$ for the first two lines and then the same loop, so $(4n + 4)\upsilon + n\mu$. For $n = 0$ the offset $\$3 = 0$. The SUB gives $2^{64} - 8$, which is $-8$. The LDO reads the octa at $a - 8$ and the PBNZ is taken, since $\$3 \ne 0$. The offset goes down by $8$ in each pass, and it reaches $0$ again only after $2^{61}$ passes. So the program adds the contents of memory below the table, and it takes $2^{61}$ passes instead of none. The result is wrong.

**Exercise 4.4-5.** Add the line NEG $\$1,64,\$1$ at Done. It computes $64 - \$1$. The cost is $(4k + 5)\upsilon$, and the result is the number of zero bits, $64 - k$. For $x = 0$ the BZ jumps to Done, and the NEG gives $64$. The cost is $5\upsilon$, which agrees with the formula for $k = 0$.

**Exercise 4.4-6.** Show that the pairs have the same common divisors. Let $D(u, v)$ be the set of common divisors of $u$ and $v$. If $d \in D(a, b)$ then $d \mid a - qb$, so $d \in D(b, a - qb)$. If $d \in D(b, a - qb)$ then $d$ divides $(a - qb) + qb = a$, so $d \in D(a, b)$. The two sets are equal, and their greatest elements are equal, so $\gcd(a, b) = \gcd(b, a - qb)$.

**Exercise 4.4-7.** For $(1071, 462)$: $1071 \bmod 462 = 147$, $462 \bmod 147 = 21$ and $147 \bmod 21 = 0$. So $d = 3$ and the cost is $70 \cdot 3 + 9 = 219\upsilon$. The result is $21$. For $(462, 1071)$: $462 \bmod 1071 = 462$, so the first division gives the pair $(1071, 462)$ and then $d = 3$ more divisions. So $d = 4$ and the cost is $70 \cdot 4 + 9 = 289\upsilon$.

**Exercise 4.4-8.** Divide, replace the pair by the divisor and the remainder, and stop at the remainder $0$. The function is: BZ $\$1$,Done; Loop DIV $\$2,\$0,\$1$; SET $\$0,\$1$; GET $\$1$,rR; PBNZ $\$1$,Loop; Done POP $1$,$0$. The invariant at Loop is: $\$1 > 0$ and $\gcd(\$0, \$1) = \gcd(a, b)$. It holds at the first arrival. A pass takes $r = \$0 \bmod \$1$ with $0 \le r < \$1$, puts $\$1$ in $\$0$ and $r$ in $\$1$. The SET comes after the DIV, so the DIV reads the old values. By the identity of exercise 6 the gcd is unchanged. If $r > 0$ the branch is taken and the invariant holds. If $r = 0$ the loop ends with $\$1 = 0$ and $\gcd(\$0, 0) = \$0 = \gcd(a, b)$. The variant $\$1$ falls in each pass. Cost: if $b = 0$ the BZ is taken ($3\upsilon$) and the POP costs $3\upsilon$, so $6\upsilon = (63 \cdot 0 + 6)\upsilon$. If $b > 0$ the BZ costs $\upsilon$, each of the $d$ passes costs $60 + 1 + 1 + 1 = 63$ with the branch taken, the last branch is not taken and adds $2\upsilon$, and the POP costs $3\upsilon$. The sum is $1 + 63d + 2 + 3 = 63d + 6$.

**Exercise 4.4-9.** One division takes a Fibonacci pair to the next lower one, so $d$ counts down the index. Let $F_1 = F_2 = 1$. For $k = 2$ the pair is $(2, 1)$, and $2 \bmod 1 = 0$, so $d = 1 = k - 1$. For $k \ge 3$, $F_{k+1} = F_k + F_{k-1}$ with $0 < F_{k-1} < F_k$, so $F_{k+1} \bmod F_k = F_{k-1}$. One division leads from $(F_{k+1}, F_k)$ to $(F_k, F_{k-1})$. So $d_k = 1 + d_{k-1}$ with $d_2 = 1$, and by induction $d_k = k - 1$. For $k = 10$ the pair is $(89, 55)$, $d = 9$ and the cost is $70 \cdot 9 + 9 = 639\upsilon$.

**Exercise 4.4-10.** The call of the caller is PUSHJ $\$0$, which saves no register. Each of the $d$ levels that divide runs PUSHJ $\$3$, which saves $3$ registers. At the deepest point there are $d$ of these entries on the stack, so the stack holds $3d$ saved registers (and the $d + 1$ numbers $X$). For $d = 3$ that is $9$ registers.
