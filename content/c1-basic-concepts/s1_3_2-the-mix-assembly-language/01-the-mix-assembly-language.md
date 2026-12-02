---
title: The MIX assembly language
follows: "1.3.2"
nodes: [1.3.2-def-mixal, 1.3.2-def-symbol, 1.3.2-def-expression, 1.3.2-def-instruction-line, 1.3.2-def-wvalue, 1.3.2-def-location, 1.3.2-def-con-alf, 1.3.2-def-literal, 1.3.2-def-local, 1.3.2-def-future, 1.3.2-thm-one-pass, 1.3.2-def-end, Program 1.3.2M, 1.3.2-anal-progM, 1.3.2-thm-progM-mean, Algorithm 1.3.2P, Program 1.3.2P, 1.3.2-anal-progP]
sources: []
reads_with: []
requires: [P1, P2, C1.1.1, C1.1.2.4]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The MIX assembly language

### Overview

A machine is hard to program in the numbers of its own words. Section 1.3.2 gives the way out for MIX: a symbolic language, MIXAL, in which a program is a list of lines, each with a location name, an operation and an address part, and an assembler that turns the lines into the numeric words of memory and a start address. The language is kept small so that the assembler can be a short program that reads the lines once. It has symbols, expressions that are computed strictly from left to right, a compact notation for the address, index and field of an instruction, and five pseudo-operations, which give orders to the assembler and are not instructions of the machine.

Two programs show the language at work. The first finds the largest of $n$ numbers, and its running time depends on the data through the quantity $A$ of Section 1.2.10, the number of times that the largest value so far changes. The second finds the first 500 primes by trial division and prints them, and it needs a table, literal constants and the output instructions. In both, the time is the sum over the lines of the time of the instruction times the number of runs of the line, so an analysis comes down to finding the number of runs of each line.

The reader needs the machine of Section 1.3.1, the notation of Section 1.1 and the integers of Section 1.2.4. The listings below solve the two problems by the methods of the section but are written for the handbook, so their times differ from those of Knuth's listings. Each count is derived from the structure of the loops, and the totals for the table of primes also agree with a direct count of the divisions that the algorithm makes for $L=500$.

### The ideas

The central problem of an assembler is to give every number in a program a name, and the rules of MIXAL follow from asking what such a name may promise. A line has a location field, an operation and an address, and the location field may hold a symbol, which receives a value: the location counter for an instruction line, the given number for a line EQU. The assembler reads the lines from the first to the last while it keeps a location counter, the address of the next word to be made. A symbol that is used before its line has no value yet, so the language allows such a future reference only where the value can be written into the finished word later. That is the whole content of the rules on future references, and it is why one reading of the lines can suffice.

Expressions are kept equally simple. An expression is a chain of numbers, symbols and the sign $*$, which stands for the current location, joined by $+$, $-$, $*$, $/$, the double slash and the colon, and the chain is computed from left to right with no precedence, so that $2+3*4$ is $20$. The colon builds a field code, since $L:R$ means $8L+R$, and a W-value, a list of expressions each with a field, builds a full word one field at a time.

Two devices save the programmer from inventing names. A literal constant, a W-value between equal signs, is stored by the assembler in a word after the program, and the instruction takes the address of that word. A local symbol, a digit followed by H, F or B, lets short labels be reused all over a program, because nB points to the nearest definition above and nF to the nearest one below.

Programs are analyzed by their profile, the list of the numbers of runs of the lines. The time of a program is the sum of the products of the profile with the times of the instructions, and the profile of a loop follows from the law of conservation: the number of times that control enters a line equals the number of times that it leaves the lines that lead to it. Both analyses of the section use this law, and each is tested on a small input.

### Definitions, results and proofs

Before any rule about symbols can be stated, the objects that the rules describe must be fixed: what a program is, what a line is, and what the assembler does with the lines in order.

**Definition C1.1.3.2.1 (a MIXAL program and its lines, TAOCP Section 1.3.2).** A MIXAL program is a finite list of lines that ends with a line of the operation END. A line is either a comment, which has the sign $*$ in its first column, or it has the fields LOC, OP and ADDRESS, followed by remarks. The field LOC is empty or has a symbol. The field OP has the name of a MIX operation or one of the pseudo-operations EQU, ORIG, CON, ALF, END. The field ADDRESS has the address part of the line. In the card form, LOC is in the columns 1 to 10, OP is in the columns 12 to 15, and ADDRESS starts in the column 17 and ends at the first blank, and the text after it is a remark. In the free form of a terminal, the fields are separated by blanks. The assembler goes through the lines in order, keeps a location counter that starts at $0$, and puts the word of each instruction line, CON line and ALF line at the location counter, which it then increases by $1$.

Node: 1.3.2-def-mixal · Lean: `TAOCP.MIX.Asm.Source`, `TAOCP.MIX.Asm.Line`, `TAOCP.MIX.Asm.assemble`

The result of assembly is a set of memory words together with a start address. The lines EQU, ORIG and END and the comments make no word, and the assembler ignores the remarks, so they are for the reader alone. Only the assembler needs the exact rules for the fields, and the next blocks give them one field at a time.

A small program shows all of this at once. It sums the five words at the addresses $1001, \ldots, 1005$, stores the sum, subtracts a constant, and halts; the address $1000$ is named T and the number of words is named N. The program uses a local symbol, a literal constant and a word of text, which later blocks explain.

```
N        EQU  5
T        EQU  1000
         ORIG 3000
BEG      ENT1 N
         ENTA 0
1H       ADD  T,1
         DEC1 1
         J1P  1B
         STA  RES
         SUB  =10=
         JMP  DONE
RES      CON  0
MSG      ALF  HELLO
DONE     HLT
         END  BEG
```

For the byte size $64$ the assembler produces the words of the table. A word is shown as its sign and its five bytes; for an instruction the bytes are the two bytes of $\pm AA$, then $I$, $F$ and $C$.

| Location | Line | Word |
|---|---|---|
| 3000 | ENT1 N | $+\,0\;5\;0\;2\;49$ |
| 3001 | ENTA 0 | $+\,0\;0\;0\;2\;48$ |
| 3002 | ADD T,1 | $+\,15\;40\;1\;5\;1$ |
| 3003 | DEC1 1 | $+\,0\;1\;0\;1\;49$ |
| 3004 | J1P 1B | $+\,46\;58\;0\;2\;41$ |
| 3005 | STA RES | $+\,47\;0\;0\;5\;24$ |
| 3006 | SUB =10= | $+\,47\;3\;0\;5\;2$ |
| 3007 | JMP DONE | $+\,47\;2\;0\;0\;39$ |
| 3008 | RES CON 0 | $+\,0\;0\;0\;0\;0$ |
| 3009 | MSG ALF HELLO | $+\,8\;5\;13\;13\;16$ |
| 3010 | DONE HLT | $+\,0\;0\;0\;2\;5$ |
| 3011 | the literal $10$ | $+\,0\;0\;0\;0\;10$ |

Start the program at $3000$ with the words at $1001, \ldots, 1005$ equal to $4, 9, 1, 7, 3$. The run takes $28$ u and ends with $\mathrm{rA} = 14$ and the sum $24$ in RES. The instructions at $3002$, $3003$ and $3004$ run $5$ times each and the other instructions run once, so the time is $1 + 1 + 5(2 + 1 + 1) + 2 + 2 + 1 + 1 = 28$.

To check the table, take the words in order. The line ORIG 3000 puts the counter at $3000$, and ENT1 N is the first word. Its address part is $N = 5$, which is the bytes $0\;5$, its index is $0$, and the pair $(F, C)$ is $(2, 48 + 1)$, since ENT1 is the operation code $48 + 1$ with the field $2$. The line ADD T,1 has $\pm AA = 1000 = 15 \cdot 64 + 40$, the index $1$, the field $5$ and the code $1$. The line J1P 1B jumps to the nearest line above that has the name 1H, which is $3002 = 46 \cdot 64 + 58$, with the field $2$ of J1P and the code $41$. The line STA RES has the address $3008 = 47 \cdot 64 + 0$, the place of the CON line, and the line JMP DONE has $3010 = 47 \cdot 64 + 2$. The word of the literal takes the first free location after the program, which is $3011$ because the last line ends at $3010$, so the line SUB has $3011 = 47 \cdot 64 + 3$. The line ALF HELLO has the codes $H = 8$, $E = 5$, $L = 13$, $L = 13$, $O = 16$ of the table of Section 1.3.1.

For the run, ENT1 sets $\mathrm{rI}_1 = 5$, and the loop adds the words at $1005, 1004, \ldots, 1001$, which are $3, 7, 1, 9, 4$, so rA takes the values $3, 10, 11, 20, 24$. The instruction J1P falls through when $\mathrm{rI}_1$ is $0$. Then STA puts $24$ in RES, SUB gives $24 - 10 = 14$, and JMP goes to the line HLT.

Names are what let a program say "the loop" and not "the word at 3002", so the next thing to fix is what counts as a name and what a name is worth.

**Definition C1.1.3.2.2 (symbols and numbers, TAOCP Section 1.3.2).** A number is written with one to ten decimal digits. A symbol is written with one to ten characters, each a letter or a digit, and at least one of them is a letter. A symbol has exactly one value, a full word of MIX. The value comes from the line where the symbol is in the field LOC: it is the location counter if the line is an instruction, CON or ALF line, and it is the value of the address part if the line is an EQU line. A symbol that is never in the field LOC gets a word with the content $0$ after the program, and its value is the address of that word. A symbol is a defined symbol after the line of its definition, and it is a future reference before that line.

Node: 1.3.2-def-symbol · Lean: `TAOCP.MIX.Asm.Syms`, `TAOCP.MIX.Asm.Atom`

A symbol must contain a letter so that it can never be mistaken for a number, and the assembler can tell the two apart by their characters alone. A line EQU is a note to the assembler and does not set a variable of the program: a word that must hold $1000$ at run time is made with CON or by instructions. Because a symbol has one value, it can stand in the field LOC of at most one line. The forms nH, nF and nB are local symbols, which have a block of their own.

The strings SUM, LOOP2 and 3RD are symbols, and 00072 is a number with the value $72$. The string 12345 is a number and not a symbol, since it has no letter, and the string ELEVENCHARS has eleven letters and is too long. In the program of the first example, N is $5$, T is $1000$, BEG is $3000$, RES is $3008$, MSG is $3009$ and DONE is $3010$.

For the values in the first example, the symbols N and T take the values of their EQU lines. The location counter is $3000$ after ORIG 3000, and it increases by one at each of the lines ENT1, ENTA, ADD, DEC1, J1P, STA, SUB and JMP, so after eight lines it is $3008$ and the CON line RES gets $3008$. The ALF line then has $3009$, and the line HLT has $3010$, which is the value of DONE.

Addresses are seldom a single number: a program wants $T+N*2$ or $*+7$. The language therefore needs a rule for combining numbers, and the rule it chooses is the simplest that an assembler can follow.

**Definition C1.1.3.2.3 (expressions, TAOCP Section 1.3.2).** An atomic expression is a number, a defined symbol, or the sign $*$, which stands for the value of the location counter at the line. An expression is an atomic expression, perhaps with a sign $+$ or $-$ before it, followed by any number of pairs of a binary operator and an atomic expression. The operators are $+$, $-$, $*$, $/$, the double slash and the colon. The value is computed from left to right with no precedence. The operator $/$ gives the integer part of the quotient of nonnegative operands. The double slash gives $\lfloor (a\,b^5) / c \rfloor$ for the operands $a$ and $c$ with $0 \le a < c$, where $b$ is the byte size. The colon gives $8a + c$.

Node: 1.3.2-def-expression · Lean: `TAOCP.MIX.Asm.Expr`, `TAOCP.MIX.Asm.Ctx.expr`, `TAOCP.MIX.Asm.Ctx.atom`, `TAOCP.MIX.Asm.Ctx.apply`

Because there is no precedence, $2 + 3 * 4$ is not $14$ but $20$: the sum is formed first. A programmer who wants the other order writes the product first, $3 * 4 + 2$. The double slash gives a fraction as a word. The point is at the left of the word, so $1//4$ is the word with the value one fourth of $b^5$. The colon makes a field code from two numbers, which is how an F-part is written.

Let the location counter be $3005$ at the line, with $N = 5$ and $T = 1000$. The table shows the value of each expression with its steps, so that the left to right order can be seen at work.

| Expression | Value | Steps |
|---|---|---|
| $2+3*4$ | 20 | $5$, then $5 \cdot 4$ |
| $7/2*5$ | 15 | $3$, then $3 \cdot 5$ |
| $20-3:2$ | 138 | $17$, then $8 \cdot 17 + 2$ |
| $-2*3$ | $-6$ | $-2$, then $-2 \cdot 3$ |
| $T+N*2$ | 2010 | $1005$, then $1005 \cdot 2$ |
| $*+7$ | 3012 | $3005 + 7$ |
| $3000:5$ | 24005 | $8 \cdot 3000 + 5$ |
| $1//4$ | $16\;0\;0\;0\;0$ | $\lfloor 64^5 / 4 \rfloor = 268435456 = 16 \cdot 64^4$, for $b = 64$ |

Each value follows by working through the chain from the left. For $7/2*5$: $7/2$ has the integer part $3$, and $3 \cdot 5 = 15$. For $20-3:2$: $20 - 3 = 17$, then the colon gives $8 \cdot 17 + 2 = 138$. For $T+N*2$: $1000 + 5 = 1005$, and $1005 \cdot 2 = 2010$. For $1//4$: $64^5 = 1073741824$, one fourth of it is $268435456$, and $268435456 = 16 \cdot 64^4$, so the word is $+\,16\;0\;0\;0\;0$. The value of the double slash depends on $b$, so a program that uses it must be right for each $b$ of the range of Section 1.3.1.

An instruction has more than an address: it has an index register and a field as well, and the address part has to say all three.

**Definition C1.1.3.2.4 (the instruction line, TAOCP Section 1.3.2).** The address field of an instruction line has the form $A,I(F)$. The part $A$ is empty, which means $0$, or an expression, or a future reference, or a literal constant. The part $I$ is empty, which means $0$, or it is a comma followed by an expression. The part $F$ is empty, which means the normal field of the operation, or it is an expression in parentheses. The assembler gives the word $\pm\,A_1\,A_2\,I\,F\,C$, where $\pm A_1 A_2$ is the value of $A$ written as two bytes and a sign, $I$ and $F$ are the values of the other parts, and $C$ is the operation code of the name in the field OP.

Node: 1.3.2-def-instruction-line · Lean: `TAOCP.MIX.Asm.Item`, `TAOCP.MIX.Asm.Ctx.instr`

The normal field of an operation is the field of its table in Section 1.3.1: it is $5$ for the loads, the stores and the arithmetic, $2$ for STJ, ENT and HLT, and $0$ for the jumps with no condition. The comma and the parentheses make the address part easy to read by eye: the part before the comma is the address, the part after it is the index register, and the part in the parentheses is the field. A value that is outside the range of its place, for example an index above $6$, is an error of the program.

The table gives some lines with their words for $b = 64$. Each word is the address as a sign and two bytes, then the index, the field and the code.

| Line | Word | Remark |
|---|---|---|
| LDA 2000,3(1:5) | $+\,31\;16\;3\;13\;8$ | $2000 = 31 \cdot 64 + 16$, $F = 8 \cdot 1 + 5 = 13$ |
| LDX 1002,4(2:3) | $+\,15\;42\;4\;19\;15$ | $F = 8 \cdot 2 + 3 = 19$ |
| LDA -5 | $-\,0\;5\;0\;5\;8$ | the sign is that of the address |
| JMP 3002 | $+\,46\;58\;0\;0\;39$ | normal field $0$ |
| HLT | $+\,0\;0\;0\;2\;5$ | empty address, normal field $2$ |
| NOP | $+\,0\;0\;0\;0\;0$ | code $0$, field $0$ |
| ENTA 0,1 | $+\,0\;0\;1\;2\;48$ | index $1$, normal field $2$ |

Each word follows from the definition and the codes of Section 1.3.1. In LDA 2000,3(1:5), the address $2000$ is the bytes $31\;16$, the index is $3$, the field is $8 \cdot 1 + 5 = 13$ and the code of LDA is $8$. In LDX 1002,4(2:3), $1002 = 15 \cdot 64 + 42$, and the code of LDX is $15$. In LDA -5, the value of the address part is $-5$, so the sign is $-$ and the bytes are $0\;5$, with $F = 5$. For JMP the normal field is $0$ and the code is $39$. For HLT the code is $5$ and the field is $2$. For ENTA the code is $48$ and the field is $2$.

Data words need the same control over their parts as instructions have: a program may want the sign and each byte set apart. The W-value is the notation for that.

**Definition C1.1.3.2.5 (W-values, TAOCP Section 1.3.2).** A W-value is a list $E_1(F_1), E_2(F_2), \ldots, E_k(F_k)$, in which each $E_j$ is an expression and each $F_j$ is a field in parentheses, with the default $(0:5)$ if it is absent. Its value is the word that results when the values of the parts are stored, from the first to the last, into a word that starts as $+\,0\;0\;0\;0\;0$, in the way of the instruction STA: for the field $F_j$, the sign and the low bytes of $E_j$ go into the positions of the field, and the other positions are not changed.

Node: 1.3.2-def-wvalue · Lean: `TAOCP.MIX.Asm.Ctx.wvalue`

The W-value is the way that a program writes a word with the sign and the bytes set separately, for example a word that holds an address in the two left bytes and a small number in the right byte. The order matters, because a later part may change what an earlier part stored, and a part with the default field replaces the whole word.

The table shows five W-values for $b = 64$ and $N = 5$, $T = 1000$. The first two lines use the same parts in opposite orders and give different words.

| W-value | Word |
|---|---|
| $-1(0:0),300(4:5)$ | $-\,0\;0\;0\;4\;44$ |
| $300(4:5),-1$ | $-\,0\;0\;0\;0\;1$ |
| $2000(0:2),9(3:3)$ | $+\,31\;16\;9\;0\;0$ |
| $N(4:4),T(2:3)$ | $+\,0\;15\;40\;5\;0$ |
| $-5$ | $-\,0\;0\;0\;0\;5$ |

The first line shows how a field that holds no sign leaves the sign alone. In $-1(0:0),300(4:5)$ the first part stores only the sign of $-1$, so the word becomes $-\,0\;0\;0\;0\;0$. The second part stores $300 = 4 \cdot 64 + 44$ in the bytes $4$ and $5$, and the field $(4:5)$ does not hold the sign, so the sign stays $-$ and the word is $-\,0\;0\;0\;4\;44$. In the second line the order is reversed: the part $300(4:5)$ gives $+\,0\;0\;0\;4\;44$, and then the part $-1$ with the default field replaces the whole word, sign included, so the result is $-\,0\;0\;0\;0\;1$. The third line stores $2000 = 31 \cdot 64 + 16$ in $(0:2)$ and the byte $9$ at the position $3$. In the fourth line the byte $5$ goes to the position $4$ and the number $1000$ takes the positions $2$ and $3$.

So far the location counter has only been read. A program also needs to move it, to reserve an area or to place a table, and it needs to name a number that is not a location.

**Definition C1.1.3.2.6 (the location counter, ORIG and EQU, TAOCP Section 1.3.2).** The location counter is a nonnegative number that the assembler keeps while it reads the lines, and it must fit in two bytes. The sign $*$ in an expression has the value of the counter at the line. A line ORIG with the W-value $w$ in its address sets the counter to $w$ and makes no word. A line EQU with the W-value $w$ in its address gives the symbol of its field LOC the value $w$, and it changes neither the counter nor memory. The address of an ORIG line and of an EQU line may use only defined symbols.

Node: 1.3.2-def-location · Lean: `TAOCP.MIX.Asm.pass1`, `TAOCP.MIX.Asm.pass1Step`

The line ORIG with an expression of the form $*+k$ keeps $k$ words free at that place, which is the usual way to reserve an area. The line ORIG with a new number moves the program to another place, for example to put a table at a fixed address. A symbol of an EQU line is a name for a number, and it may be a constant, an address or a size. The program may use the name at any later line, so one change of the EQU line changes the program in all places.

In the lines below, which start at the address $100$, the line ORIG with $*+3$ comes after the line at $103$, where the counter is $104$, so it sets the counter to $107$ and leaves three words unassembled. The table gives the words for $b = 64$.

```
         ORIG 100
2H       J1Z  2F
         DEC1 1
         JMP  2B
2H       ENT1 0
         ORIG *+3
V        CON  -7
W        CON  V+1
         END  100
```

| Location | Line | Word |
|---|---|---|
| 100 | 2H J1Z 2F | $+\,1\;39\;0\;1\;41$ |
| 101 | DEC1 1 | $+\,0\;1\;0\;1\;49$ |
| 102 | JMP 2B | $+\,1\;36\;0\;0\;39$ |
| 103 | 2H ENT1 0 | $+\,0\;0\;0\;2\;49$ |
| 104 to 106 | not assembled | the words keep their old content |
| 107 | V CON $-7$ | $-\,0\;0\;0\;0\;7$ |
| 108 | W CON V+1 | $+\,0\;0\;0\;1\;44$ |

So V has the value $107$ and W has the value $108$, and the word at $108$ holds $V + 1 = 108 = 1 \cdot 64 + 44$, which is its own address.

The counter is $100$ after the first ORIG. The four instruction lines take the locations $100$ to $103$ and leave the counter at $104$. The expression $*+3$ has the value $104 + 3 = 107$, so the line V gets the location $107$ and W gets $108$. The symbol V is defined at the line of W, so $V + 1$ is allowed, and its value is $108$, with the bytes $1\;44$. The word of V has the sign $-$ and the value $7$. No word is made for the lines ORIG and END.

Not every word of a program is an instruction. Programs need data as well, numbers and text, and CON and ALF supply them.

**Definition C1.1.3.2.7 (CON and ALF, TAOCP Section 1.3.2).** A line CON with the W-value $w$ in its address makes the word $w$ at the location counter. A line ALF makes a word of five characters. Its address field holds the five characters, which start after one blank that follows OP, or after two blanks if the first character is a blank. The word has the character codes of Section 1.3.1 in the five bytes and the sign $+$. In both lines, the symbol of the field LOC has the value of the counter before the line, and the counter increases by $1$.

Node: 1.3.2-def-con-alf · Lean: `TAOCP.MIX.Asm.alfWord`, `TAOCP.MIX.Asm.Opnd`

A line CON puts a number in the program as a word of data: a counter that starts at a given value, a constant for a comparison, an address. A line ALF puts a word of text, for example a title that the program prints. Both lines make a word of data and not an instruction, so control must not run into them.

The first example has one of each. The line RES CON 0 makes the word $+\,0\;0\;0\;0\;0$ at $3008$, and the line MSG ALF HELLO makes $+\,8\;5\;13\;13\;16$ at $3009$. A CON line with the W-value $3(1:1),5(4:5)$ makes $+\,3\;0\;0\;0\;5$.

The codes are those of Section 1.3.1: the letters A to I are $1$ to $9$, so $H = 8$ and $E = 5$, and the letters J to R are $11$ to $19$, so $L = 13$ and $O = 16$. The W-value $3(1:1),5(4:5)$ puts $3$ in the first byte and $5$ in the last two bytes, which hold $0\;5$ as a field, and that leaves $+\,3\;0\;0\;0\;5$.

A program often uses a number once, as in SUB =10=, and a CON line with a name for it is a nuisance. The literal constant leaves that work to the assembler.

**Definition C1.1.3.2.8 (literal constants, TAOCP Section 1.3.2).** A literal constant is a W-value of fewer than ten characters, between two equal signs, that is used as the $A$-part of an instruction. For each literal constant, the assembler makes a new symbol and adds a line CON with the W-value after the lines of the program and before END. The address part of the instruction is the value of the new symbol, which is the location of that word. Each occurrence of a literal constant makes its own word. The language does not fix the order of these words, and a program must not depend on it.

Node: 1.3.2-def-literal · Lean: `TAOCP.MIX.Asm.Opnd`

A literal constant saves the programmer from inventing a name and a CON line for a number that the program uses once. The instruction SUB =10= subtracts the number $10$, since the instruction takes the word at the address of the new symbol, and that word holds $10$. The value of a literal is a constant of the program, so the program must not store into it. The literal is a future reference, and so it follows the rules of the block on future references.

In the first example, the line SUB =10= has the address $3011$ and the word at $3011$ is $+\,0\;0\;0\;0\;10$. In the program of primes below, the lines CMP1 =PL=, CMP5 =20= and CMP1 =PL= again make three words after the program. The assembler of this chapter puts them in the order of the lines, at $3032$, $3033$ and $3034$, with the values $500$, $20$ and $500$. The same literal used twice gives two words, because each occurrence makes its own.

In the first example the last line of the program is at $3010$, so the new word has the next location, $3011$. In the second program the last instruction, HLT, is at $3031$, and the three words are placed in the order of the lines that contain them, so they take $3032$, $3033$, $3034$. The value of PL is $500 = 7 \cdot 64 + 52$, and the word of the literal is $+\,0\;0\;0\;7\;52$.

Labels raise the same difficulty. A loop or a short jump needs a name only for a few lines, and a name for each of them is a burden. Local symbols remove it.

**Definition C1.1.3.2.9 (local symbols, TAOCP Section 1.3.2).** A local symbol is a digit $d$ from $0$ to $9$ followed by H, F or B. A line with $d$H in the field LOC defines a new symbol that has the value of the location counter at that line. Many lines may have the same $d$H. In the address part, $d$B is the symbol defined by the nearest line $d$H above the line that uses it, and $d$F is the symbol defined by the nearest line $d$H below it. The form $d$F is a future reference. The forms $d$B and $d$F are not allowed in the field LOC, and $d$H is not allowed in an address part. The form $d$B must have a line $d$H above it, and the form $d$F must have one below it. The form $d$F is allowed only where a future reference is allowed.

Node: 1.3.2-def-local · Lean: `TAOCP.MIX.Asm.localKind`, `TAOCP.MIX.Asm.Syms.lookup`, `TAOCP.MIX.Asm.Syms.define`

Most labels of a program are used in one place a few lines away, for a short jump or a loop. A local symbol lets the programmer reuse the same short name in many places. The letters B and F stand for backward and forward, and they say which of the lines $d$H is meant. A line that defines $d$H and also uses $d$F, as the first line of the fragment below does, refers to the next line $d$H and not to itself.

In the fragment of the ORIG example, the line at $100$ is 2H and has the address 2F. The nearest 2H below it is the line at $103$, so the word at $100$ has the address $103 = 1 \cdot 64 + 39$. The line JMP 2B at $102$ has the nearest 2H above it at $100$, so its address is $100 = 1 \cdot 64 + 36$. In the first example the line J1P 1B at $3004$ has the nearest 1H at $3002$, which is the address $46\;58$.

Each case is settled by finding the nearest line of the right name in the right direction. For 2F at $100$, the only line below $100$ with the field 2H is the one at $103$, so the value is $103$. For 2B at $102$, the lines above $102$ with 2H are at $100$ only, since the line at $103$ is below, so the value is $100$. For 1B at $3004$, the only line 1H is at $3002$.

One restriction remains, and the assembler needs it: it concerns names that are used before their definition.

**Definition C1.1.3.2.10 (future references, TAOCP Section 1.3.2).** A symbol or a literal constant that is used before the line of its definition is a future reference. A future reference may be only the whole $A$-part of an instruction. It must not be an operand of an operator in an expression, it must not be in the $I$-part or the $F$-part, and it must not be in the address of an EQU, ORIG or CON line. The address of an ALF line is text and has no symbols.

Node: 1.3.2-def-future · Lean: `TAOCP.MIX.Asm.pass1`, `TAOCP.MIX.Asm.slotWord`

When the assembler reads the lines from the first to the last, a future reference has no value yet. If such a symbol were an operand, the value of the expression would have to wait, and if it were in an ORIG line, the counter would not be known and the values of all the next symbols would have to wait as well. The rule rules out both, and the next theorem says what it buys.

The line JMP DONE, which comes before the line DONE, is correct. The lines ENT1 DONE-2 and CON DONE are not correct if DONE is not yet defined, because the symbol is an operand in the first one and the address of a CON line in the second one. The line ORIG DONE before the definition of DONE is not correct, and the line ORIG DONE after the definition is correct.

Each case follows from the rule. A lone future symbol in the $A$-part of JMP is allowed. In an expression, a CON address or an ORIG address it is not.

The rules on symbols, expressions and future references were chosen for one purpose, and that purpose can be stated as a theorem.

**Theorem C1.1.3.2.11 (one pass is enough, TAOCP Section 1.3.2).** Let a program follow the rules for symbols, expressions and future references. Then the assembler can make the words of the program with one reading of the lines, if it keeps a table of the symbols with their values and a list of the words that wait for the value of a symbol.

Node: 1.3.2-thm-one-pass · Lean: not yet stated

The theorem gives the reason for the restrictions. The assembler may be a small program with a simple loop, and it does not need to read the lines twice. A word that waits has all its fields except the sign and the two bytes of its address, which it takes later.

The table follows the first example through one reading of its lines. A row shows the state after that line. The symbols N and T are in the table from the two lines EQU at the start.

| Line read | Counter after | Symbol table gets | Words that wait |
|---|---|---|---|
| ORIG 3000 | 3000 | | |
| BEG ENT1 N | 3001 | BEG = 3000 | |
| ENTA 0 | 3002 | | |
| 1H ADD T,1 | 3003 | 1H = 3002 | |
| DEC1 1 | 3004 | | |
| J1P 1B | 3005 | | none: 1B is known |
| STA RES | 3006 | | 3005 waits for RES |
| SUB =10= | 3007 | | 3006 waits for the literal |
| JMP DONE | 3008 | | 3007 waits for DONE |
| RES CON 0 | 3009 | RES = 3008 | 3005 is done |
| MSG ALF HELLO | 3010 | MSG = 3009 | |
| DONE HLT | 3011 | DONE = 3010 | 3007 is done |
| END BEG | | the literal gets the location 3011 | 3006 is done |

The idea is to ask what each line needs at the moment it is read. The rules guarantee that everything about a line is known then, except possibly the value of one symbol that is the whole $A$-part, and for that one value the assembler leaves a gap and fills it in later.

*Proof.* Let the lines be read in order. At each line, the counter is known: it starts at $0$, an ORIG line sets it to an expression that has only defined symbols, and every other line that makes a word adds $1$. For the same reason the value of each EQU line and of each CON line is known when the line is read, so each symbol that is in a field LOC gets its value at once. For an instruction line, the fields $I$ and $F$ are expressions of defined symbols and $C$ is fixed by the operation, so they are known. The $A$-part is either a value that is known, or it is a future reference by itself, so its value is the value of one symbol and no computation waits. In the second case the assembler writes the word without the $A$-part and puts it on the list of the symbol. When the line of the symbol is read, the assembler writes the value in the words of the list and empties the list. At the line END, the assembler makes the words for the literals and for the symbols that were never defined, and so resolves the rest of the lists. Each line is read once. $\square$

One line remains to close the assembly. The line END collects what the assembler still owes and tells the loader where to begin.

**Definition C1.1.3.2.12 (the line END, TAOCP Section 1.3.2).** The line END has a W-value in the address. The assembler first adds, before the end of the program, a word for each literal constant and a word with the content $0$ for each symbol that is used and never defined, in an order that the language does not fix. The symbol of the field LOC of the END line, if there is one, has the value of the first location after these words. The program starts at the location in the $(4:5)$ field of the W-value of the END line.

Node: 1.3.2-def-end · Lean: `TAOCP.MIX.Asm.assemble`, `TAOCP.MIX.Asm.Source.program`

The line END does two things. It says where the loader must start the program, and it tells the assembler that no more lines follow, so the assembler may make the words that it owes. The start is often the first instruction, but it need not be: the first example has its words of data after the code, and the start is the label BEG.

In the first example, END BEG has the W-value $3000$, whose $(4:5)$ field is $3000$, so the program starts at $3000$. The assembler adds one word for the literal $10$ at $3011$. In the program of primes, END BEGIN starts at $3000$ and the three literals take $3032$ to $3034$.

In the first example the lines make the words $3000$ to $3010$ and the literal makes $3011$, so the first location after the inserted word is $3012$.

### Algorithms and programs

The language is now complete enough for the two programs. The first, the largest of $n$ words, is chosen because its time depends on the data in a way that the next theorems can describe exactly, and each frequency in the listings follows from the law of conservation.

**Program C1.1.3.2.13 (the largest of n words, TAOCP Section 1.3.2, Program 1.3.2M).** The program is a subroutine. The caller sets $\mathrm{rI}_1 = n$ with $n \ge 1$, puts the numbers $X[1], \ldots, X[n]$ at the addresses $1001, \ldots, 1000 + n$, and calls the subroutine with the instruction JMP MAX. The subroutine returns to the instruction after the call. It leaves the largest value in rA, and it leaves in $\mathrm{rI}_2$ the largest index $j$ with $X[j]$ equal to that value. It destroys $\mathrm{rI}_1$, which is $0$ at the end.

Node: Program 1.3.2M · Lean: `TAOCP.S1_3_2.programM`

The subroutine scans the numbers from the last to the first. It keeps in rA the largest value seen so far and in $\mathrm{rI}_2$ the place where it is, and $\mathrm{rI}_1$ is the index of the number that is compared next, counting down to $0$. The return is made by the first instruction, which writes the address of the caller into the last instruction of the subroutine, so that the last instruction becomes a jump to the caller.

The listing starts with the lines X EQU 1000 and ORIG 3000. The table gives each line with its time, its frequency (the number of runs of the line) and its word for $b = 64$. The number $A$ is the number of times that the line at $3007$ runs.

| Location | Line | Time | Frequency | Word |
|---|---|---|---|---|
| 3000 | MAX STJ EX | 2 | 1 | $+\,47\;2\;0\;2\;32$ |
| 3001 | ENT2 0,1 | 1 | 1 | $+\,0\;0\;1\;2\;50$ |
| 3002 | LDA X,1 | 2 | 1 | $+\,15\;40\;1\;5\;8$ |
| 3003 | LOOP DEC1 1 | 1 | $n$ | $+\,0\;1\;0\;1\;49$ |
| 3004 | J1Z EX | 1 | $n$ | $+\,47\;2\;0\;1\;41$ |
| 3005 | CMPA X,1 | 2 | $n - 1$ | $+\,15\;40\;1\;5\;56$ |
| 3006 | JGE LOOP | 1 | $n - 1$ | $+\,46\;59\;0\;7\;39$ |
| 3007 | ENT2 0,1 | 1 | $A$ | $+\,0\;0\;1\;2\;50$ |
| 3008 | LDA X,1 | 2 | $A$ | $+\,15\;40\;1\;5\;8$ |
| 3009 | JMP LOOP | 1 | $A$ | $+\,46\;59\;0\;0\;39$ |
| 3010 | EX JMP * | 1 | 1 | $+\,47\;2\;0\;0\;39$ before the call |

The first instruction STJ stores rJ in the address of the line EX, and the symbol EX is in the field LOC of the last line. In the listing that line is a jump to itself, and the first instruction replaces its address by the return address.

A run on four numbers shows the profile. Let $n = 4$ and $X[1], \ldots, X[4] = 8, 3, 9, 5$, called from the address $101$, so that rJ is $102$ at the entry. The table shows the state after each step. The column rI1 holds the index of the next number, and the column rA holds the largest value seen. The column ci shows the comparison indicator, which is $-1$ for less, $0$ for equal and $1$ for greater.

| Step | Location | Instruction | Time added | Total | rA | rI1 | rI2 | ci |
|---|---|---|---|---|---|---|---|---|
| 1 | 3000 | STJ EX | 2 | 2 | 0 | 4 | 0 | 0 |
| 2 | 3001 | ENT2 0,1 | 1 | 3 | 0 | 4 | 4 | 0 |
| 3 | 3002 | LDA X,1 | 2 | 5 | 5 | 4 | 4 | 0 |
| 4 | 3003 | DEC1 1 | 1 | 6 | 5 | 3 | 4 | 0 |
| 5 | 3004 | J1Z EX | 1 | 7 | 5 | 3 | 4 | 0 |
| 6 | 3005 | CMPA X,1 | 2 | 9 | 5 | 3 | 4 | $-1$ |
| 7 | 3006 | JGE LOOP | 1 | 10 | 5 | 3 | 4 | $-1$ |
| 8 | 3007 | ENT2 0,1 | 1 | 11 | 5 | 3 | 3 | $-1$ |
| 9 | 3008 | LDA X,1 | 2 | 13 | 9 | 3 | 3 | $-1$ |
| 10 | 3009 | JMP LOOP | 1 | 14 | 9 | 3 | 3 | $-1$ |
| 11 | 3003 | DEC1 1 | 1 | 15 | 9 | 2 | 3 | $-1$ |
| 12 | 3004 | J1Z EX | 1 | 16 | 9 | 2 | 3 | $-1$ |
| 13 | 3005 | CMPA X,1 | 2 | 18 | 9 | 2 | 3 | $1$ |
| 14 | 3006 | JGE LOOP | 1 | 19 | 9 | 2 | 3 | $1$ |
| 15 | 3003 | DEC1 1 | 1 | 20 | 9 | 1 | 3 | $1$ |
| 16 | 3004 | J1Z EX | 1 | 21 | 9 | 1 | 3 | $1$ |
| 17 | 3005 | CMPA X,1 | 2 | 23 | 9 | 1 | 3 | $1$ |
| 18 | 3006 | JGE LOOP | 1 | 24 | 9 | 1 | 3 | $1$ |
| 19 | 3003 | DEC1 1 | 1 | 25 | 9 | 0 | 3 | $1$ |
| 20 | 3004 | J1Z EX | 1 | 26 | 9 | 0 | 3 | $1$ |
| 21 | 3010 | JMP 102 | 1 | 27 | 9 | 0 | 3 | $1$ |

The answer is rA $= 9$ and $\mathrm{rI}_2 = 3$, which is the place of the number $9$ in $8, 3, 9, 5$. The time is $27$ u. The count $A$ is $1$, since only the line at $3007$ ran, once, at step 8, and the formula of the analysis gives $5 \cdot 4 + 4 \cdot 1 + 3 = 27$. The last step is the jump to the caller.

That the subroutine is correct rests on an invariant about the moment when control reaches LOOP. Let $k$ be the value of $\mathrm{rI}_1$ when control arrives at LOOP, before DEC1. The invariant is that for $1 \le k \le n$ at that moment, rA is the largest of $X[k], \ldots, X[n]$, and $\mathrm{rI}_2$ is the largest index $j$ with $k \le j \le n$ and $X[j]$ equal to rA. Induction on the arrivals at LOOP proves it.

At the first arrival $k = n$, the lines at $3001$ and $3002$ have set $\mathrm{rI}_2 = n$ and $\mathrm{rA} = X[n]$, and the invariant holds. Suppose that it holds for $k$. The line DEC1 makes $\mathrm{rI}_1 = k - 1$. If $k - 1 = 0$, the line J1Z jumps to EX, and the invariant for $k = 1$ says that rA is the largest of all $n$ numbers and $\mathrm{rI}_2$ is the largest index of it, which is the answer. Otherwise the line CMPA compares rA with $X[k - 1]$. If $\mathrm{rA} \ge X[k - 1]$, JGE goes back, rA and $\mathrm{rI}_2$ do not change, and the invariant holds for $k - 1$: the largest value is still rA, and the largest index of it is still $\mathrm{rI}_2$, since a tie with $X[k - 1]$ has a smaller index. If $\mathrm{rA} < X[k - 1]$, the lines at $3007$ and $3008$ set $\mathrm{rI}_2 = k - 1$ and $\mathrm{rA} = X[k - 1]$, and the invariant holds for $k - 1$ since $X[k - 1]$ is now the strict largest and has the only index. The jump JMP LOOP goes back.

The register $\mathrm{rI}_1$ decreases at each pass, so the loop stops after $n$ arrivals at LOOP. The first instruction STJ stores the return address in the line EX, so the last jump goes back to the caller. $\square$

Correctness says what the subroutine computes. The cost is $5n+3$ plus a term that counts how often the largest value is replaced, and the next theorem makes that precise.

**Theorem C1.1.3.2.14 (the running time of Program 1.3.2M, TAOCP Section 1.3.2).** For $n \ge 1$, the subroutine, from the first instruction to the return jump, takes $5n + 4A + 3$ u, where $A$ is the number of values of $k$ with $1 \le k < n$ for which $X[k]$ is larger than each of $X[k+1], \ldots, X[n]$. The time does not include the call JMP MAX, which takes $1$ u. The time is at least $5n + 3$ and at most $9n - 1$.

Node: 1.3.2-anal-progM · Lean: `TAOCP.S1_3_2.programM_time`

The count $A$ is the number of times that the largest value changes in the scan, and it is the quantity $A$ of Section 1.2.10 for the numbers read from $X[n]$ down to $X[1]$. The terms $5n$ and $3$ do not depend on the data. The term $4A$ is the cost of the changes, $4$ u for the three lines of the update and the jump that goes back. Knuth's listing of Program 1.3.2M orders its lines in another way and takes $5n + 3A + 5$ u. The count $A$ is the same for both listings, and only the constants differ.

Three inputs of five numbers show the range of $A$. The data $1,2,3,4,5$ has $A = 0$ and takes $28$ u, the data $5,4,3,2,1$ has $A = 4$ and takes $44$ u, and the data $31,27,64,11,45$ has $A = 1$ and takes $5 \cdot 5 + 4 + 3 = 32$ u. For $n = 1$ the scan has no comparison, $A = 0$, and the time is $5 + 3 = 8$ u.

The idea is to find the frequency of each line from the structure of the loop and the law of conservation at LOOP, and then to add the products of times and frequencies.

*Proof.* The line DEC1 runs once for each value of $k$ from $n$ down to $1$, so it runs $n$ times, and the line J1Z runs $n$ times as well. The line J1Z jumps only the last time, so the lines CMPA and JGE run $n - 1$ times. The lines of the update at $3007$, $3008$ and $3009$ run each time that JGE does not jump, and by definition this is $A$ times: JGE does not jump for the value $k - 1$ exactly when $X[k - 1]$ is larger than the largest of the values to its right, which is the condition of $A$. The line JGE jumps $n - 1 - A$ times, and the line JMP LOOP runs $A$ times, so control arrives at LOOP $1 + (n - 1 - A) + A = n$ times, in agreement with the $n$ runs of DEC1. The times of the lines are $2, 1, 2$ for the first three, $1, 1$ for DEC1 and J1Z, $2, 1$ for CMPA and JGE, $1, 2, 1$ for the update, and $1$ for the last line. The sum is $(2 + 1 + 2) + n(1 + 1) + (n - 1)(2 + 1) + A(1 + 2 + 1) + 1 = 5 + 2n + 3n - 3 + 4A + 1 = 5n + 4A + 3$. The value $A$ ranges from $0$ to $n - 1$. It is $0$ if $X[n]$ is at least all the others and $n - 1$ if $X[n] < X[n-1] < \cdots < X[1]$, so the time ranges from $5n + 3$ to $9n - 1$. For the example of four numbers, $A = 1$ and the time is $27$. $\square$

The time depends on the data through $A$, so the next question is its value on average. For random input the answer comes from Section 1.2.10, and here it is derived directly.

**Theorem C1.1.3.2.15 (the mean and variance of the time of Program 1.3.2M, TAOCP Sections 1.2.10 and 1.3.2).** Let the numbers $X[1], \ldots, X[n]$ be distinct and let each of the $n!$ orders be equally likely. Then $A$ has the mean $H_n - 1$ and the variance $H_n - H_n^{(2)}$, and so the time of the subroutine has the mean $5n + 4H_n - 1$ and the variance $16(H_n - H_n^{(2)})$, where $H_n = \sum_{j=1}^{n} 1/j$ and $H_n^{(2)} = \sum_{j=1}^{n} 1/j^2$.

Node: 1.3.2-thm-progM-mean · Lean: `TAOCP.S1_3_2.programM_mean_time`

The theorem applies the result of Section 1.2.10 for the number of changes of the largest value, together with the rule that multiplying a variable by a constant multiplies its variance by the square of the constant. The mean grows like $\ln n$, so for large $n$ the time is $5n$ plus a small term. The proof below goes by the ranks of the numbers, which is a different route from the generating function of Section 1.2.10.

For $n = 5$, the $120$ orders have $A = 0, 1, 2, 3, 4$ with the counts $24, 50, 35, 10, 1$, and the mean is $(50 + 70 + 30 + 4)/120 = 77/60$, which equals $H_5 - 1$ since $H_5 = 137/60$. The mean time is $5 \cdot 5 + 4 \cdot 77/60 + 3 = 497/15$, which is the value of the formula $5n + 4H_n - 1$, and the same value comes out of the times of all $120$ orders. The variance of $A$ is $H_5 - H_5^{(2)} = 137/60 - 5269/3600 = 2951/3600$, so the variance of the time is $16 \cdot 2951/3600 = 2951/225$, and again the times of the $120$ orders give this value.

The idea is that $A$ is a sum of indicator variables that are independent, and the independence comes from the ranks: an order is the same thing as a list of ranks that can be chosen freely and separately.

*Proof.* For $1 \le k < n$, let $a_k = 1$ if $X[k]$ is larger than each of $X[k+1], \ldots, X[n]$ and $a_k = 0$ otherwise, so $A = \sum a_k$. Among the $n - k + 1$ numbers $X[k], \ldots, X[n]$, each is equally likely to be the largest, so $a_k = 1$ with the probability $1/(n - k + 1)$. To see that the variables $a_k$ are independent, let $r_k$ be the rank of $X[k]$ among $X[k], \ldots, X[n]$, a number from $1$ to $n - k + 1$. An order determines the list $(r_1, \ldots, r_n)$, and from the list the order is rebuilt by placing the numbers from the right to the left. So the map is a bijection from the $n!$ orders to the lists with $1 \le r_k \le n - k + 1$, and the number of such lists is $n!$. Hence every list is equally likely, the $r_k$ are independent, and each is uniform. Since $a_k$ depends on $r_k$ only, the $a_k$ are independent. With $j = n - k + 1$, which runs from $2$ to $n$, the mean is $\sum_{j=2}^{n} 1/j = H_n - 1$. The variance of a sum of independent variables is the sum of the variances, and $a_k$ has the variance $(1/j)(1 - 1/j)$, so the variance of $A$ is $\sum_{j=2}^{n} (1/j - 1/j^2) = (H_n - 1) - (H_n^{(2)} - 1) = H_n - H_n^{(2)}$. The time is $5n + 3 + 4A$, so its mean is $5n + 3 + 4(H_n - 1) = 5n + 4H_n - 1$, and its variance is $16$ times that of $A$. $\square$

The second program is a trial division, and the division must be shown correct as an algorithm before it is cast in MIX.

**Algorithm C1.1.3.2.16 (the first 500 primes by trial division, TAOCP Section 1.3.2, Algorithm 1.3.2P).** The input is the number $L \ge 2$ of primes wanted, and the section uses $L = 500$. The output is the table $P[1], \ldots, P[L]$ of the first $L$ primes in increasing order. The table is built in place, and each odd candidate $n$ is tested only by the odd primes that are already in it.

Node: Algorithm 1.3.2P · Lean: not yet stated

Each odd candidate is divided by the odd primes already in the table, in order, and a prime that divides it settles the question at once. The loop also stops without a factor when the quotient is no larger than the divisor.

```text
FirstPrimes(L):                          -- L >= 2
  P[1] := 2;  P[2] := 3;  j := 2;  n := 3
  while j < L:
    n := n + 2                           -- the next odd candidate
    if IsPrime(n, P):
      j := j + 1;  P[j] := n
  return P[1..L]

IsPrime(n, P):                           -- n >= 5 odd, P holds the primes < n
  k := 2
  loop:
    q := n div P[k];  r := n mod P[k]
    if r = 0: return false               -- P[k] divides n
    if q <= P[k]: return true            -- then n < (P[k] + 1)^2
    k := k + 1
```

The test of the quotient is what ends the loop for a prime. If $q \le p$ for a divisor $p$ with a nonzero remainder, then $n < (p + 1)^2$, and a composite $n$ would have a prime factor not larger than $p$, which the earlier divisions have excluded. So the algorithm never divides by an even number, and it never needs a square root.

The table starts as $2, 3$. For $n = 5$, the divisor $P[2] = 3$ gives $q = 1$ and $r = 2$, so $q \le 3$ and $5$ is prime. For $n = 9$, $q = 3$ and $r = 0$, so $9$ is not prime. For $n = 13$, the divisor $3$ gives $q = 4 > 3$ and $r = 1$, so $k$ becomes $3$, and the divisor $5$ gives $q = 2 \le 5$, so $13$ is prime. The case $13$ shows that the loop may need more than one divisor before the quotient test succeeds. For $L = 500$ the last entry is $P[500] = 3571$.

The idea is that the table holds every prime below the candidate, so a composite candidate is caught by its least prime factor, and a prime is recognized as soon as the quotient is at most the divisor, because $n < (p + 1)^2$ leaves no room for a factor above $p$. The proof has four parts, an invariant of the outer loop and three facts about IsPrime. Let $\pi(x)$ be the number of primes $\le x$.

*Proof.* First, the invariant. At each test of the condition $j < L$, the number $n$ is odd with $n \ge 3$, the table $P[1], \ldots, P[j]$ holds the primes $\le n$ in increasing order, and $j = \pi(n)$. This holds at the first test, with $n = 3$ and the table $2, 3$. Let it hold for $n$, with $j < L$. The number $n + 1$ is even and larger than $2$, so it is not prime. Hence the primes $\le n + 2$ are those $\le n$, with $n + 2$ added if $n + 2$ is prime. By the second and third parts below, IsPrime$(n + 2, P)$ returns true if and only if $n + 2$ is prime, and then the loop body appends it. So the invariant holds at the next test.

(1) The invariant. At each test of the condition $j < L$, the number $n$ is odd with $n \ge 3$, the table $P[1], \ldots, P[j]$ holds the primes $\le n$ in increasing order, and $j = \pi(n)$. This holds at the first test, with $n = 3$ and the table $2, 3$. Let it hold for $n$, with $j < L$. The number $n + 1$ is even and larger than $2$, so it is not prime. Hence the primes $\le n + 2$ are those $\le n$, with $n + 2$ added if $n + 2$ is prime. By parts (2) and (3) below, IsPrime$(n + 2, P)$ returns true if and only if $n + 2$ is prime, and then the loop body appends it. So the invariant holds at the next test.

Second, a zero remainder. Let $n \ge 5$ be odd, with all primes below $n$ in the table. If $r = 0$ for the divisor $p = P[k]$, then $p$ divides $n$ and $1 < p < n$, since $p$ is in the table and $n$ is not. So $n$ is composite, and the answer false is right.

Third, the test $q \le P[k]$. Suppose that IsPrime returns true at the divisor $p$. No earlier divisor divided $n$, the divisor $p$ does not divide $n$, and $2$ does not divide the odd number $n$. So no prime $\le p$ divides $n$. Since $r \ne 0$ and $q = \lfloor n/p \rfloor \le p$, the number satisfies $n = qp + r < (q + 1)p \le p(p + 1) < (p + 1)^2$. Suppose that $n$ is composite. Its smallest prime factor $\ell$ satisfies $\ell^2 \le n$, and $\ell > p$ since no prime $\le p$ divides $n$, so $\ell \ge p + 1$ and $n \ge (p + 1)^2$. This contradicts $n < (p + 1)^2$, so $n$ is prime. Now let $n$ be composite, with the smallest prime factor $\ell$, which is odd and less than $n$, so $\ell$ is in the table. The loop cannot return true at a divisor $p < \ell$, because that would prove $n$ prime. It cannot return false at such a divisor either, since $p < \ell$ does not divide $n$. So it reaches $\ell$, finds $r = 0$ and returns false. Hence IsPrime returns true if and only if $n$ is prime.

Fourth, the loop stops and $k$ never goes past the table. For a composite $n$, the loop ends at $\ell$ by the third part. For a prime $n \ge 5$, Bertrand's postulate with $m = (n - 1)/2 \ge 2$ gives a prime $p$ with $m < p < 2m = n - 1$. This $p$ is in the table, it is odd, and $2p > n - 1$, so $2p \ge n$ and $q = \lfloor n/p \rfloor \le 2 < p$. So the loop stops at $p$ at the latest. Since there are infinitely many primes, $j$ reaches $L$, and by the invariant the table then holds the first $L$ primes. $\square$

Putting the algorithm into MIX raises two questions: how to divide with the registers, and how to print the table in lines. The program below answers both.

**Program C1.1.3.2.17 (the table of primes in MIX, TAOCP Section 1.3.2, Program 1.3.2P).** The program builds the table in the words $1001, \ldots, 1500$, so $P[j]$ is at $1000 + j$, and it prints the table on the line printer, unit $18$, in $25$ lines of $20$ numbers each. Each number has four digits, and a blank follows it. A printed line is the $24$ words $2000, \ldots, 2023$. The program writes only the bytes $1$ to $4$ of the words $2000, \ldots, 2019$, so it requires that byte $5$ of these words and all of the words $2020, \ldots, 2023$ be $0$ when it starts, which is true after the memory is cleared.

Node: Program 1.3.2P · Lean: not yet stated

The register $\mathrm{rI}_1$ is $j$, $\mathrm{rI}_2$ is $n$ and $\mathrm{rI}_3$ is $k$. The division is done on the pair rA, rX, with $\mathrm{rA} = 0$ and $\mathrm{rX} = n$, which gives the quotient in rA and the remainder in rX, and the test $q \le P[k]$ is a comparison of the quotient with the divisor. The loop of IsPrime is rotated, so that its first line increases $k$: ENT3 sets $k = 1$, and the first division uses $P[2] = 3$. A prime candidate falls through the last test of the loop into the lines that store it, and a composite one jumps back to the next candidate. For the output, the program turns each number into ten characters with CHAR, stores the last four digits in the first four bytes of one word of the buffer, and prints a line of $24$ words.

The symbols are $\mathrm{TAB} = 1000$, $\mathrm{BUF} = 2000$, $\mathrm{PL} = 500$ and $\mathrm{PRN} = 18$. The table gives the listing with the time of each line, its frequency in a run that builds the table of $PL$ primes, and its word for $b = 64$. The numbers $E$, $D$ and $c$ are defined in the theorem that follows.

| Location | Line | Time | Frequency | Word |
|---|---|---|---|---|
| 3000 | BEGIN ENTA 2 | 1 | 1 | $+\,0\;2\;0\;2\;48$ |
| 3001 | STA TAB+1 | 2 | 1 | $+\,15\;41\;0\;5\;24$ |
| 3002 | ENT1 1 | 1 | 1 | $+\,0\;1\;0\;2\;49$ |
| 3003 | ENT2 3 | 1 | 1 | $+\,0\;3\;0\;2\;50$ |
| 3004 | JMP FOUND | 1 | 1 | $+\,47\;6\;0\;0\;39$ |
| 3005 | NEXT INC2 2 | 1 | $E$ | $+\,0\;2\;0\;0\;50$ |
| 3006 | ENT3 1 | 1 | $E$ | $+\,0\;1\;0\;2\;51$ |
| 3007 | TRY INC3 1 | 1 | $D$ | $+\,0\;1\;0\;0\;51$ |
| 3008 | ENTA 0 | 1 | $D$ | $+\,0\;0\;0\;2\;48$ |
| 3009 | ENTX 0,2 | 1 | $D$ | $+\,0\;0\;2\;2\;55$ |
| 3010 | DIV TAB,3 | 12 | $D$ | $+\,15\;40\;3\;5\;4$ |
| 3011 | JXZ NEXT | 1 | $D$ | $+\,46\;61\;0\;1\;47$ |
| 3012 | CMPA TAB,3 | 2 | $D - c$ | $+\,15\;40\;3\;5\;56$ |
| 3013 | JG TRY | 1 | $D - c$ | $+\,46\;63\;0\;6\;39$ |
| 3014 | FOUND INC1 1 | 1 | $PL - 1$ | $+\,0\;1\;0\;0\;49$ |
| 3015 | ST2 TAB,1 | 2 | $PL - 1$ | $+\,15\;40\;1\;5\;26$ |
| 3016 | CMP1 =PL= | 2 | $PL - 1$ | $+\,47\;24\;0\;5\;57$ |
| 3017 | JL NEXT | 1 | $PL - 1$ | $+\,46\;61\;0\;4\;39$ |
| 3018 | PRINT ENT1 1 | 1 | 1 | $+\,0\;1\;0\;2\;49$ |
| 3019 | LINE JBUS *(PRN) | 1 | 25 | $+\,47\;11\;0\;18\;34$ |
| 3020 | ENT5 0 | 1 | 25 | $+\,0\;0\;0\;2\;53$ |
| 3021 | COL LDA TAB,1 | 2 | 500 | $+\,15\;40\;1\;5\;8$ |
| 3022 | CHAR | 10 | 500 | $+\,0\;0\;0\;1\;5$ |
| 3023 | STX BUF,5(1:4) | 2 | 500 | $+\,31\;16\;5\;12\;31$ |
| 3024 | INC1 1 | 1 | 500 | $+\,0\;1\;0\;0\;49$ |
| 3025 | INC5 1 | 1 | 500 | $+\,0\;1\;0\;0\;53$ |
| 3026 | CMP5 =20= | 2 | 500 | $+\,47\;25\;0\;5\;61$ |
| 3027 | JL COL | 1 | 500 | $+\,47\;13\;0\;4\;39$ |
| 3028 | OUT BUF(PRN) | 1 | 25 | $+\,31\;16\;0\;18\;37$ |
| 3029 | CMP1 =PL= | 2 | 25 | $+\,47\;26\;0\;5\;57$ |
| 3030 | JLE LINE | 1 | 25 | $+\,47\;11\;0\;9\;39$ |
| 3031 | HLT | 1 | 1 | $+\,0\;0\;0\;2\;5$ |
| 3032 | the literal $PL$ | | | $+\,0\;0\;0\;7\;52$ |
| 3033 | the literal $20$ | | | $+\,0\;0\;0\;0\;20$ |
| 3034 | the literal $PL$ | | | $+\,0\;0\;0\;7\;52$ |

The frequencies of the printing part are those for $PL = 500$. The four lines at FOUND record a prime, and they run once for each prime except $2$. The line JL NEXT jumps after each of these runs except the last, so $PL - 2$ times, and after the last one control falls into PRINT.

A run with a small table shows the mechanism of the loops. Let $PL = 8$, so the program stops after the primes $2, 3, 5, 7, 11, 13, 17, 19$. The table lists each execution of DIV. The register $\mathrm{rI}_1$ is the number of primes in the table, the results are the quotient in rA and the remainder in rX, and the last column gives the next step.

| $n$ | $\mathrm{rI}_1$ | $\mathrm{rI}_3$ | Divisor | rA | rX | Next step |
|---|---|---|---|---|---|---|
| 5 | 2 | 2 | 3 | 1 | 2 | prime (JG does not jump) |
| 7 | 3 | 2 | 3 | 2 | 1 | prime |
| 9 | 4 | 2 | 3 | 3 | 0 | composite (JXZ jumps) |
| 11 | 4 | 2 | 3 | 3 | 2 | prime |
| 13 | 5 | 2 | 3 | 4 | 1 | divisor 5 (JG jumps) |
| 13 | 5 | 3 | 5 | 2 | 3 | prime |
| 15 | 6 | 2 | 3 | 5 | 0 | composite |
| 17 | 6 | 2 | 3 | 5 | 2 | divisor 5 |
| 17 | 6 | 3 | 5 | 3 | 2 | prime |
| 19 | 7 | 2 | 3 | 6 | 1 | divisor 5 |
| 19 | 7 | 3 | 5 | 3 | 4 | prime |

The values are $E = 8$ (the odd numbers $5, 7, \ldots, 19$), $D = 11$ (the lines of the table) and $c = 2$ (the numbers $9$ and $15$). The frequencies of the lines are $1$ for the five lines to $3004$, $8$ for NEXT and ENT3, $11$ for the five lines at TRY, $9$ for CMPA and JG, and $7$ for the four lines of FOUND. The time up to the fall into PRINT is $6 + 8 \cdot 2 + 11 \cdot 16 + 9 \cdot 3 + 7 \cdot 6 = 267$ u, and the table at the end is $2, 3, 5, 7, 11, 13, 17, 19$.

The program follows Algorithm 1.3.2P. The first four lines put $2$ in $\mathrm{TAB}[1]$, $j = 1$ in $\mathrm{rI}_1$ and $n = 3$ in $\mathrm{rI}_2$, and JMP FOUND then stores $3$ as $\mathrm{TAB}[2]$ with $j = 2$, which completes the first line of FirstPrimes. The four lines at FOUND add one to $\mathrm{rI}_1$, store $\mathrm{rI}_2$ at $\mathrm{TAB} + \mathrm{rI}_1$ and test $j < L$: JL NEXT goes on to the next candidate, and otherwise control falls into PRINT. The line NEXT adds $2$ to $n$, and ENT3 sets $k = 1$.

The lines at TRY are the loop of IsPrime. INC3 increases $k$, so the first divisor is $\mathrm{TAB}[2] = 3$. With $\mathrm{rA} = 0$ and $\mathrm{rX} = n$, the division by $\mathrm{TAB}[k]$ cannot overflow since $0 < \mathrm{TAB}[k]$, and it gives $q$ in rA and $r$ in rX. The line JXZ goes to NEXT if $r = 0$, which is the answer false. The lines CMPA and JG compare $q$ with the divisor. If $q$ is larger, JG goes back to TRY for the next divisor, and otherwise control falls into FOUND, which is the answer true.

For the print, the register $\mathrm{rI}_1$ goes from $1$ to $501$, and in each line the register $\mathrm{rI}_5$ counts $20$ columns. For each column, the line LDA brings $\mathrm{TAB}[\mathrm{rI}_1]$ into rA, CHAR puts its ten decimal digits in rA and rX with the digit $d$ as the code $30 + d$, and STX with the field $(1:4)$ puts the last four bytes of rX, which are the last four digits, in the bytes $1$ to $4$ of the word $\mathrm{BUF} + \mathrm{rI}_5$. The byte $5$ is a blank by the requirement of the program. All the primes are below $10000$, so four digits are enough, and the largest is $3571$. After $20$ columns, OUT sends the $24$ words, and the four words that the program does not fill give blanks. The line JBUS at LINE waits until the printer has finished the last line, so the buffer is not changed while it is printed. After a line, CMP1 compares $\mathrm{rI}_1$ with $500$, and JLE goes back if $\mathrm{rI}_1 \le 500$, so the program prints $25$ lines. The first line is `0002 0003 0005 0007 0011 0013 0017 0019 0023 0029 0031 0037 0041 0043 0047 0053 0059 0061 0067 0071` and the last is `3433 3449 3457 3461 3463 3467 3469 3491 3499 3511 3517 3527 3529 3533 3539 3541 3547 3557 3559 3571`. $\square$

With the program in hand, its time is a sum of products, and only three counts depend on the primes themselves. The theorem expresses the time through them.

**Theorem C1.1.3.2.18 (the running time of Program 1.3.2P, TAOCP Section 1.3.2).** Let $E$ be the number of odd candidates $n \ge 5$ that are tested, let $D$ be the number of divisions, and let $c$ be the number of candidates that are composite. The time of the program from the start to the fall into PRINT is $6\,PL + 2E + 19D - 3c$ u. For $PL = 500$, $E = 1784$, $c = 1286$ and $D = 9538$, and the time is $183932$ u. The printing part takes $9652$ u without the time that JBUS spends while it waits for the printer, so the whole run takes $193584$ u plus the waiting.

Node: 1.3.2-anal-progP · Lean: not yet stated

The division is the main cost: $12 \cdot 9538 = 114456$ u of the $183932$ u, which is about $62$ percent. The quantities $E$ and $c$ follow from the primes, and the count $D$ is found by running the algorithm. The count $D$ has no simple formula: the number of divisions for a prime $n$ is the number of odd primes up to the first one with $q \le p$, and for a composite it is the place of its smallest prime factor among the odd primes.

For $PL = 8$, the formula gives $6 \cdot 8 + 2 \cdot 8 + 19 \cdot 11 - 3 \cdot 2 = 48 + 16 + 209 - 6 = 267$, which agrees with the run above. For $PL = 500$, the formula gives $3000 + 3568 + 181222 - 3858 = 183932$.

The idea is conservation again: the entries to NEXT and to TRY can be counted in two ways, and the two counts give the frequencies of all the lines in terms of $E$, $D$ and $c$.

*Proof.* The counts of the lines come from the structure. The five lines from BEGIN to JMP FOUND run once. The lines at FOUND run once for each prime that is entered in the table, except $2$, which BEGIN stores: that is $PL - 1$ times. The line JL NEXT jumps each of these times except the last, so it enters NEXT $PL - 2$ times. The line JXZ also enters NEXT, when the remainder is $0$, which happens once for each composite candidate: that is $c$ times. So NEXT and ENT3 run once for each candidate, and $E = PL - 2 + c$. The lines at TRY run once for each division, which is $D$ times. The other $D - c$ divisions go on to CMPA and JG, so these lines run $D - c$ times. The line JG does not jump exactly when the candidate is prime, and these are the $PL - 2$ entries into FOUND after the first one. The balance of the entries to TRY gives the check $D = E + (D - c) - (PL - 2)$, which is again $E = c + PL - 2$.

The time of the part to PRINT is the sum of the times of the lines times their frequencies: $(1 + 2 + 1 + 1 + 1) + E(1 + 1) + D(1 + 1 + 1 + 12 + 1) + (D - c)(2 + 1) + (PL - 1)(1 + 2 + 2 + 1)$. This is $6 + 2E + 16D + 3D - 3c + 6PL - 6 = 6PL + 2E + 19D - 3c$.

The values for $PL = 500$ are found as follows. The candidates are the odd numbers from $5$ to $3571$, so $E = (3571 - 5)/2 + 1 = 1784$. The number $3571$ is the 500th prime, so the primes among the candidates are $498$ (without $2$ and $3$), and $c = 1784 - 498 = 1286$. The count $D$ is the sum, over the candidates, of the number of the divisions of the candidate: the $498$ primes give $5812$ and the $1286$ composites give $3726$, which sum to $9538$. The largest divisor used is $61$. It is reached in the test of $3571$: the divisor $59$ gives $q = 60 > 59$, since $3571 = 60 \cdot 59 + 31$, and the divisor $61$ gives $q = 58 \le 61$, since $3571 = 58 \cdot 61 + 33$. No candidate goes further, since each candidate $n \le 3571$ has $\lfloor n/61 \rfloor \le 58$.

The printing part has the time $1$ for the first ENT1, $25$ times $(1 + 1 + 20 \cdot 19 + 1 + 2 + 1) = 25 \cdot 386 = 9650$ for the lines, where $19 = 2 + 10 + 2 + 1 + 1 + 2 + 1$ is the time of one column, and $1$ for HLT, which is $9652$ in all. The sum $183932 + 9652 = 193584$ is the time of the whole program when the waiting of JBUS is not counted. $\square$

### The exercises

Exercises 1 and 2 test the two ideas on which the rest depends: how an assembler gives a value to a name, and how a subroutine returns to its caller. Exercises 3 and 8 ask for the effect of a given program and are done by tracing it with the rules for expressions and fields. Exercises 4, 5 and 7 turn those rules into assembly by hand, including output instructions and local symbols, and the tables of this chapter are models for them. Exercise 6 is the proof of the stopping test $q \le P[k]$ of the prime program, so it tests whether the third part of the proof of Algorithm 1.3.2P has been understood. Exercise 9 asks for a program that checks the fields of an instruction word, and it tests how well the reader knows the ranges that each field may take.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 1.3.2-1 | 00 |  | K3 | not yet stated | not yet written |
| 1.3.2-2 | 10 | ▶ | K3 | not yet stated | not yet written |
| 1.3.2-3 | 23 | ▶ | informal | not yet stated | not yet written |
| 1.3.2-4 | 25 | ▶ | informal | not yet stated | not yet written |
| 1.3.2-5 | 11 |  | K3 | not yet stated | not yet written |
| 1.3.2-6 | 20 | HM | K1 | not yet stated | not yet written |
| 1.3.2-7 | 10 |  | K3 | not yet stated | not yet written |
| 1.3.2-8 | 24 | ▶ | informal | not yet stated | not yet written |
| 1.3.2-9 | 25 | ▶ | informal | not yet stated | not yet written |

### Lean

The Lean development contains a model of the MIXAL assembler. A program is a list of lines, the assembler turns it into a program of the machine of Section 1.3.1 with its memory and start address, and it evaluates expressions strictly from left to right, as the language requires. The model reads the lines twice, once to find the values of the symbols and once to make the words, and an error carries the number of its line.

The model differs from this chapter in several places. Because it reads twice, it does not state the theorem that one pass is enough. A symbol that is used and never defined is an error in the model, where the END line of this chapter adds a word with the content $0$. The model checks that every value fits in $b^5$, but it has no theorem about future references.

For Program 1.3.2M the Lean files hold Knuth's listing at the addresses $3000$ to $3009$, not the listing of this chapter, and they show that the assembler turns the same program written as MIXAL lines into those words for $b = 64$ and for $b = 100$. They prove, for $1 \le n < 2000$, that the subroutine returns to its caller with the largest value in rA and its largest index in $\mathrm{rI}_2$, and that it takes $5 + 5n + 3A$ u, or $6 + 5n + 3A$ u with the call, where $A$ counts the changes of the largest value. Over the $n!$ orders of $n$ distinct numbers the mean time is then $5n + 2 + 3H_n$, by the count of changes of Section 1.2.10. The bound on $n$ keeps the data below the program, and the proofs use the program logic of the Lean development.

The listing of this chapter, with its time $5n + 4A + 3$, is not in the Lean files, and neither are the variance of the time, the theorem that one pass is enough, Program 1.3.2P and its running time.

### Notes and history

MIXAL is a notation made for the book and is not the language of a real machine. Its rules are few because the aim is an assembler that reads the lines once and that a reader can follow by hand, and the restriction on future references is the price of that aim.

The two problems of the section are solved here in the manner of Knuth: a scan that counts down to zero, and a trial division with a table. The listings are the handbook's own, so their times differ from those of Knuth's listings, while the counts that depend on the algorithm alone do not. In particular the number of divisions for the table of $500$ primes, $9538$, depends on the algorithm, and a listing that follows Algorithm 1.3.2P makes the same number.

The method of analysis used in the section recurs in every program of the chapters that follow: find the frequency of each line from the structure of the loops and from the law of conservation, test the frequencies on a small input, and then add the products of the times and the frequencies. Section 1.3.3 uses it for the programs on permutations.
