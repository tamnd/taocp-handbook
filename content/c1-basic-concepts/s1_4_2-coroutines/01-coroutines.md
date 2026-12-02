---
title: Coroutines
follows: "1.4.2"
nodes: [1.4.2-def-coroutine, 1.4.2-(1), 1.4.2-prog-example, 1.4.2-(4), 1.4.2-informal-multipass]
sources: []
reads_with: []
requires: [P1, C1.1.3.1, C1.1.3.2, C1.1.4.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Coroutines

### Overview

A subroutine has a master and a servant: the caller starts it, and it ends when it returns. Many jobs have no such order. Data pass through several stages, for example a reader that turns cards into characters and a writer that packs the characters into output records, and each stage would like to ask the other for the next item and later resume exactly where it stopped. A pair of routines that do this are coroutines: they pass control back and forth, and each continues from the place where it last gave control away. Section 1.4.2 shows that MIX needs nothing new for this. The linkage of Section 1.4.1 is used twice, once in each direction. The section then works a complete program, gives a variant of the linkage that saves a register, and compares coroutines with programs of several passes.

The section uses the instructions STJ and JMP and the return address of Section 1.4.1, and the worked program also uses the input and output instructions of Section 1.3.1. This chapter gives the worked program its own listing. The running times below assume that the card reader and the punch are ready whenever the program calls them.

### The ideas

Take two routines A and B. When A jumps to B and B later jumps to A, A must not start again at the top, and it must not go to the instruction after the jump in B, since that instruction has already run. A must continue at the instruction after its own last jump to B. So each coroutine needs a cell that holds its resume point, and a jump to the coroutine is a jump through this cell.

The cells are filled by the entrances. The entrance of a coroutine has two instructions: STJ, which stores rJ in the cell of the other coroutine, and a jump through its own cell. Before the first transfer the own cell of each coroutine jumps to its first instruction, and after each transfer the cell of the coroutine that was just left holds the place where it must continue. Two cells and four lines of code are all that the linkage needs.

This design lets each coroutine be written as if the other were its subroutine. The writer of the first one puts JMP B where a service from B is wanted and goes on in the next line when control comes back, and B is written the same way. Two simple loops then cooperate, where a single loop that did both jobs would be hard to write.

The registers are part of the interface, as they are for a subroutine in Section 1.4.1. What a coroutine leaves in the registers when it gives control away, and what it expects when control returns, is a specification, and if the specifications of the two do not match, the linkage must save the registers that would otherwise be lost.

Coroutines also answer a question about passes. A program of several passes, each reading the output of the one before, can sometimes be written as a chain of coroutines in which data go from stage to stage one item at a time, and the storage for the whole stream disappears. The price is that all the stages must be in memory together. The two forms do not always convert. When two stages send answers to each other, no pass can run to its end before the next one starts, so the work cannot be cut into passes. When a stage needs all of its input before it can give its first item, a chain of coroutines gains nothing, because that stage must store the whole stream as a pass would.

### Definitions, results and proofs

The ideas need a definition that fixes what continuing where it stopped means.

**Definition C1.1.4.2.1 (coroutines, TAOCP Section 1.4.2).** Two routines A and B are coroutines when each of them can transfer control to the other, and when each transfer to a routine continues it at the place where it last gave control away, or at its first instruction if it has never given it away. A transfer is a jump that is a call of the other routine.

Node: 1.4.2-def-coroutine · Lean: not yet stated

The two routines are equals: neither ends when the other continues. In a subroutine call the callee always starts at its entrance and the caller always continues after the call. In a coroutine transfer both sides behave as the callee, because both continue at a place saved by an earlier transfer.

A pair with no purpose except to show the transfers makes this concrete. The coroutine PING adds $1$, $10$ and $100$ to rI1 in three turns, and it gives control to PONG after each addition. The coroutine PONG adds $1$, $2$ and $4$ to rI2 in three turns, and it gives control back to PING after each. The program, with the linkage of the next theorem, is the following.

```text
       ORIG 3000
START  JMP  PING1      3000
PING   STJ  PONGX      3001  entrance of PING
PINGX  JMP  PING1      3002
PONG   STJ  PINGX      3003  entrance of PONG
PONGX  JMP  PONG1      3004
PING1  INC1 1          3005
       JMP  PONG       3006
       INC1 10         3007
       JMP  PONG       3008
       INC1 100        3009
       JMP  PONG       3010
       HLT             3011
PONG1  INC2 1          3012
       JMP  PING       3013
       INC2 2          3014
       JMP  PING       3015
       INC2 4          3016
       JMP  PING       3017
```

The table gives the state after each transfer. The columns PINGX and PONGX show the address to which the cell of that name jumps, which is the resume point of the coroutine that is waiting.

| Transfer | Event | Next instruction | rI1 | rI2 | PINGX jumps to | PONGX jumps to |
|---|---|---|---|---|---|---|
| 0 | start | first line of PING at $3005$ | 0 | 0 | $3005$ | $3012$ |
| 1 | PING calls PONG | first line of PONG at $3012$ | 1 | 0 | $3007$ | $3012$ |
| 2 | PONG calls PING | $3007$, the line after the first call | 1 | 1 | $3007$ | $3014$ |
| 3 | PING calls PONG | $3014$, the line after the first call of PONG | 11 | 1 | $3009$ | $3014$ |
| 4 | PONG calls PING | $3009$ | 11 | 3 | $3009$ | $3016$ |
| 5 | PING calls PONG | $3016$ | 111 | 3 | $3011$ | $3016$ |
| 6 | PONG calls PING | $3011$ | 111 | 7 | $3011$ | $3018$ |

The run ends with rI1 $= 111$ and rI2 $= 7$. Control passes between the two loops six times, and each routine resumes at the line after its own last call. The whole run takes $26$ instructions, counting the first jump and the HLT. The sums $1+10+100$ and $1+2+4$ show that no addition was repeated or lost, which is the point of resuming at the right place.

The table suggests a general rule, and the next theorem states and proves it for any pair built on the same four lines. Its proof is an induction on the number of transfers, and the one fact it uses is that each STJ rewrites only the cell of the routine that is being left.

**Theorem C1.1.4.2.2 (the linkage of two coroutines, TAOCP eq. 1.4.2(1)).** Let A and B be two coroutines in MIX. Let the entrance of A be the pair STJ BX, then AX JMP A1, and let the entrance of B be the pair STJ AX, then BX JMP B1. Here A1 and B1 are the first instructions of the two routines, and the other instructions of A and B call the other routine by JMP B and JMP A. Let the two cells AX and BX be changed only by the two instructions STJ, and let the run start in A1. Then each JMP B in A, when it runs, makes B continue at the place where it last called A, or at B1 if it has not called A before, and A is continued in the same way by a JMP A in B.

Node: 1.4.2-(1) · Lean: not yet stated

The four lines of the linkage are these.

```text
A    STJ BX
AX   JMP A1
B    STJ AX
BX   JMP B1
```

This is the linkage of Section 1.4.1 for two subroutines, with one difference: the return cell of the first is the entrance cell of the second. The STJ of B stores the resume point of A in AX, and the JMP in AX is the entrance of A. So the same cell is both the place where A restarts and the cell that B writes.

*Proof.* Let $a_k$ be the address that the cell AX jumps to, and $b_k$ the address of BX, after $k$ transfers. The claim, to be proved by induction on $k$, is that $a_k$ is the first instruction A1 of A when A has not called B yet, and otherwise the instruction after A's last JMP B, and that the claim for BX is the same with B1. For $k = 0$ the cells are as set, and the claim is true. Suppose the claim holds after $k$ transfers, and that the next transfer is a jump from A to B, at the address $p$. The jump sets rJ to $p+1$. The entrance B stores rJ in AX, so $a_{k+1} = p + 1$, which is the instruction after the last JMP B of A. The cell BX is not changed, so $b_{k+1} = b_k$. Then the JMP in BX jumps to $b_k$, and by the claim this is the right place for B to continue. The case of a jump from B to A is the same with A and B exchanged. Each transfer is one of the two cases, so the claim holds for all $k$. $\square$

In the table above, transfer 3 is PING's second call of PONG, at $3008$. The entrance of PING stored $3009$ in PINGX, and the entrance of PONG did not change PONGX. Control then went through PONGX to $3014$, the line after the first call of PONG to PING, and PONG added $2$ to rI2, which gave $3$.

A transfer costs the JMP of the caller and the STJ and the jump of the entrance of the other coroutine, which take $1$, $2$ and $1$ u. So a transfer takes $4$ u and a round trip takes $8$ u, the same $4$ u as one call of a subroutine in Section 1.4.1.

### Algorithms and programs

The linkage is now proved in the abstract, and the real test is a program in which the coroutines have work to do. The program below has two coroutines and one subroutine, and it exercises the linkage on a task with a natural division of labour.

**Program C1.1.4.2.3 (the worked example, TAOCP Section 1.4.2).** The input is a line of characters of the MIX code that ends with a period. A digit $n$ in the input is not copied. It means that the next character is repeated $n+1$ times. Other characters are copied. The output is the resulting string, cut into groups of three characters. Each group is a word of $5$ bytes with the three characters in the first three bytes. The program has two coroutines. The coroutine EXPAND reads the characters through a subroutine NEXT, applies the digit rule, and passes each character of the result to GROUP. The coroutine GROUP collects the characters and punches a card of $16$ groups. The program stops after it has punched the card with the period. This chapter assumes one input card, no blank inside the text, no period right after a digit, only letters as characters that are not digits and not the period, and at most $48$ characters in the result.

Node: 1.4.2-prog-example · Lean: not yet stated

Three routines share the work. The subroutine NEXT gives the next nonblank character of the card. It keeps rI6 as the number of words of the card that were taken, and rX as the part of the current word that was not read yet. A word with only blanks left is zero in rX, so it is skipped without a test of each byte. The coroutine EXPAND keeps in rI5 the number of copies that it still has to send, and in rA the character. The coroutine GROUP keeps in rI4 the index of the output word that it fills. The two coroutines talk through the linkage of the theorem above: the linkage lines are in the middle of the listing, EXPAND calls GROUP by JMP GROUP, and GROUP calls EXPAND by JMP EXPAND.

For the test, take the input line `M1N0Q23R.` The rule gives these parts: M is copied; the digit $1$ with the next character N gives NN; the digit $0$ with Q gives Q; the digit $2$ with the next character $3$ gives 333, where the second digit is only a character to repeat; R is copied; the period is copied. The result is `MNNQ333R.` which has $9$ characters, so the card has the three groups `MNN`, `Q33` and `3R.`.

The reader is the card reader, unit $16$, and the punch is unit $17$. The words of the card are at $2000$ to $2015$, and the output words are at $2100$ to $2115$.

```text
START   ENT6 16          the card is used up
        ENTX 0
        JMP  GROUP1      start with the coroutine GROUP
NEXT    STJ  BACK        subroutine: next nonblank character in rA
LOOP    JXNZ GET         characters left in rX?
        CMP6 =16=
        JL   WORD        words left on the card?
        IN   CARD(16)    no: read a new card
        JBUS *(16)
        ENT6 0
WORD    LDX  CARD,6      take the next word
        INC6 1
        JMP  LOOP
GET     ENTA 0
        SLAX 1           the first character goes to rA
        JAZ  LOOP        skip a blank
BACK    JMP  *
EXPAND1 JMP  NEXT        the coroutine EXPAND
        CMPA =30=
        JL   PASS        code below 30: not a digit
        CMPA =39=
        JG   PASS        code above 39: not a digit
        DECA 29          a digit: rA = n+1
        STA  T
        LD5  T           rI5 = n+1
        JMP  NEXT        the character to repeat
        JMP  SEND
PASS    ENT5 1           one copy
SEND    JMP  GROUP       send the character
        DEC5 1
        J5P  SEND
        JMP  EXPAND1
GROUP   STJ  ECONT       the linkage of the theorem
GCONT   JMP  GROUP1
EXPAND  STJ  GCONT
ECONT   JMP  EXPAND1
GROUP1  ENT4 15          the coroutine GROUP: clear the output words
1H      STZ  OUTBUF,4
        DEC4 1
        J4NN 1B
        ENT4 0
2H      JMP  EXPAND      get a character
        STA  OUTBUF,4(1:1)
        CMPA PERIOD
        JE   FLUSH
        JMP  EXPAND
        STA  OUTBUF,4(2:2)
        CMPA PERIOD
        JE   FLUSH
        JMP  EXPAND
        STA  OUTBUF,4(3:3)
        CMPA PERIOD
        JE   FLUSH
        INC4 1
        CMP4 =16=
        JL   2B          next group
FLUSH   OUT  OUTBUF(17)  punch the card
        JBUS *(17)
        CMPA PERIOD
        JNE  GROUP1      more cards
        HLT
```

The cell T and the constant PERIOD (the code $40$ of the period) are two words in the data area, and T is only a cell for the digit. The names EXPAND1 and GROUP1 are the first instructions of the two coroutines, and in the linkage they play the role of A1 and B1.

Run on the line `M1N0Q23R.`, the program punches one card with the three groups `MNN`, `Q33` and `3R.`, as the rule says. The run has $18$ transfers, $9$ calls of GROUP by EXPAND and $9$ calls of EXPAND by GROUP. The first call of EXPAND by GROUP comes after the clearing of the output words, at time $72$, and the last transfer, which sends the period to GROUP, comes at time $360$. The run takes $372$ u. The table follows the six transfers that bring the first three characters M, N and N to GROUP, and shows the two cells at the time of each entrance, after its first instruction STJ.

| Transfer | Entrance | Time | rA (character) | ECONT jumps to | GCONT jumps to |
|---|---|---|---|---|---|
| 1 | EXPAND | 72 | blank | 3017 | 3042 |
| 2 | GROUP | 100 | M | 3029 | 3042 |
| 3 | EXPAND | 109 | M | 3029 | 3046 |
| 4 | GROUP | 146 | N | 3029 | 3046 |
| 5 | EXPAND | 155 | N | 3029 | 3050 |
| 6 | GROUP | 161 | N | 3029 | 3050 |

The address $3017$ is EXPAND1, the first instruction of the expander, and $3029$ is the instruction DEC5 after the call JMP GROUP in SEND. The addresses $3042$, $3046$ and $3050$ are the lines after the three calls JMP EXPAND of the grouping loop. At transfer 1 the grouper asks for its first character, and the expander starts at its first line. Between transfers 5 and 6 the expander sends the second N with no new reading, because rI5 still holds $1$ and the loop at SEND runs again.

The correctness proof splits along the three routines and joins the parts by the linkage theorem. The one subtle point is that the two coroutines share the registers, so each claim must say which registers the other routine leaves alone.

First the subroutine NEXT. Let the card text be $c_1 c_2 \cdots c_{80}$, with five characters in each word, and call the words $W_0, \ldots, W_{15}$. At each entrance to LOOP, rI6 $= j$ is the number of words of the card taken so far, and rX holds the characters of the word $W_{j-1}$ that were not read, shifted to the left, with blanks at the right. The claim is that each call returns the next nonblank character of the text that was not returned before. At the first call, rI6 $= 16$, so the lines at LOOP see rX $= 0$ and rI6 not less than $16$, and the card is read and rI6 becomes $0$. The load takes $W_0$, and the loop is entered again. If rX is not zero then some character in it is nonblank, and GET takes its first character with ENTA 0 and SLAX 1. If this character is blank, rA is $0$, JAZ goes back to LOOP, and the rest of rX is examined. Otherwise the character is returned, and rX holds the rest. If rX is zero then all of its characters are blank, and the next word is taken. Since the text has a nonblank period and the period is returned last, the loop ends. The characters come in the order of the text, and no character is returned twice.

Next the coroutine EXPAND. The claim is that the characters passed to GROUP, in order, are the characters of the string that the rule gives for the text, up to the period. At each entrance to EXPAND1, the characters of the text before the point that NEXT has reached form a complete prefix of items, where an item is a digit with the following character, or one other character. The first character of the next item is returned by the call at EXPAND1. If its code is below $30$ or above $39$ it is not a digit, rI5 is set to $1$, and the character is sent once. If it is a digit, DECA 29 gives $n+1$, and LD5 loads the low two bytes of the word T in rI5, so rI5 $= n + 1$ with $n+1 \le 10$. The second call of NEXT gives the character to repeat, SEND passes it to GROUP, and the loop DEC5 and J5P sends it $n + 1$ times in all. Then control goes to EXPAND1 for the next item. Between two sends, EXPAND needs rI5, rI6, rX and the character in rA. GROUP does not use rI5, rI6 and rX. It reads rA but never changes it, because its instructions STA, CMPA, OUT and the linkage leave rA as it is, so the loop finds the same character in rA when it sends it again. This is where the specifications of the two coroutines mesh.

Then the coroutine GROUP. The claim is that the $k$-th character that GROUP receives is stored in the byte $((k-1) \bmod 3) + 1$ of the word $\lfloor (k-1)/3 \rfloor$ of the output area, and that the card is punched when the period arrives. After the clearing loop, the output area is zero, which is blank. The three groups of lines store the characters of one word in the bytes $1$, $2$ and $3$, in turn, and after the third character they increase rI4 and go to the next word. After each store they compare with the period. When the character is the period, control goes to FLUSH and the card is punched with the characters before it and the period, and the rest of the words are blank. The stop is HLT. The case in which $k$ is large is excluded by the condition that there are at most $48$ characters, which is the capacity of one card.

*Proof.* Start at START. The coroutine GROUP starts at GROUP1, and its first JMP EXPAND runs the entrance EXPAND, which stores the resume point in GCONT and goes through ECONT to EXPAND1. By the linkage theorem every later JMP EXPAND continues EXPAND at its last call of GROUP, and every later JMP GROUP continues GROUP at its last call of EXPAND. So the characters that EXPAND sends are exactly those that GROUP receives, in the same order, and the three claims above give the result. $\square$

The running time is a sum of four pieces, and it depends on the text through a few numbers. Let the text have $L$ characters, with the period included, and let $w = \lceil L/5 \rceil$ be the number of words of the card that are read. Let $g$ be the number of digits that act as counts, let $s_\ell$ be the number of letters that are copied, so $L = s_\ell + 2g + 1$, and let $e$ be the number of characters of the result, with the period included, so $e = s_\ell + 1 + \sum (n_i + 1)$ for the digits $n_i$. Let $T' = \lfloor (e-1)/3 \rfloor$ be the number of complete groups before the one with the period. Then the program takes
$$92 + 8w + 14 s_\ell + 31 g + 15 e + 4T'$$
u from the first instruction to the HLT, if every device is ready when it is called. The sum comes from adding the four parts.

- The start takes $3$ u.
- The subroutine NEXT is called $L$ times. A call that returns a character costs STJ ($2$), JXNZ ($1$), ENTA ($1$), SLAX ($2$), JAZ ($1$) and the return jump ($1$), which is $8$ u. A load of a word costs JXNZ ($1$), CMP6 ($2$), JL ($1$), LDX ($2$), INC6 ($1$) and JMP ($1$), which is $8$ u. The first load also runs IN, JBUS and ENT6, which are $3$ u. The sum for NEXT is $8L + 8w + 3$.
- The expander has one cycle for each letter, one for each digit with its character, and one for the period. A letter costs JMP NEXT ($1$), CMPA ($2$), JL ($1$) and ENT5 ($1$), which is $5$ u. The period has the code $40$, so it costs JMP NEXT, CMPA, JL, CMPA, JG and ENT5, which is $1+2+1+2+1+1 = 8$ u. A digit costs JMP NEXT, CMPA, JL, CMPA, JG, DECA, STA, LD5, JMP NEXT and JMP SEND, which is $1+2+1+2+1+1+2+2+1+1 = 14$ u. Each of the $e$ copies costs the call JMP GROUP ($1$ u). The pair DEC5 and J5P ($2$ u) runs after every copy except the last one, since the run stops inside GROUP. Each cycle except the last ends with JMP EXPAND1 ($1$ u), which is $s_\ell + g$ times. The sum is $5 s_\ell + 8 + 14 g + e + 2(e-1) + s_\ell + g = 6 s_\ell + 15 g + 3e + 6$.
- The linkage runs $2e$ times, with STJ and JMP at $3$ u each time. The sum is $6e$.
- The grouper costs $1 + 16 \cdot 4 + 1 = 66$ u for the clearing, and $6$ u for each of the $e$ characters (JMP EXPAND, STA, CMPA, JE, which are $1+2+2+1$). Each of the $T'$ complete groups before the last adds INC4, CMP4 and JL, which are $4$ u. The flush costs OUT, JBUS, CMPA, JNE and HLT, which are $1+1+2+1+1 = 6$ u. The sum is $72 + 6e + 4T'$.

The total is $3 + (8L + 8w + 3) + (6 s_\ell + 15 g + 3e + 6) + 6e + (72 + 6e + 4T') = 84 + 8L + 8w + 6s_\ell + 15g + 15e + 4T'$. With $L = s_\ell + 2g + 1$ this becomes $92 + 8w + 14 s_\ell + 31 g + 15e + 4T'$.

For the text `M1N0Q23R.` the values are $L = 9$, $w = 2$, $s_\ell = 2$ (M and R), $g = 3$, $e = 9$ and $T' = 2$. The formula gives $92 + 16 + 28 + 93 + 135 + 8 = 372$, which is the time of the run. The formula holds beyond this one line: in $300$ random inputs that meet the conditions of the program, with up to $48$ characters in the result, the run takes exactly the time that the formula gives, and the card holds the groups that the rule prescribes.

The linkage above lets each coroutine change any register, so a value that one routine keeps in a register is lost when the other runs. The next program removes this for register A at a cost of two instructions in each entrance.

**Program C1.1.4.2.4 (a linkage that saves register A, TAOCP eq. 1.4.2(4)).** When a coroutine needs register A to be unchanged between its transfer and its return, the linkage of the theorem is changed in this way: the entrance of B stores rA in a cell HOLDA, and the entrance of A loads rA from HOLDA before the jump through AX. The entrance of B is therefore STJ AX, then STA HOLDA, then BX JMP B1, and the entrance of A is STJ BX, then LDA HOLDA, then AX JMP A1.

Node: 1.4.2-(4) · Lean: not yet stated

The two entrances in full are these.

```text
A    STJ BX
     LDA HOLDA
AX   JMP A1
B    STJ AX
     STA HOLDA
BX   JMP B1
```

The change keeps the cells of the theorem as they were and adds the two instructions that save and restore a register, the same idea as for a subroutine in Section 1.4.1. It costs $2 + 2 = 4$ u for a round trip from A to B and back.

To see the difference, let A put $5$ in rA and call B, and let B put $99$ in rA and call A. With the linkage of the theorem, when A continues, rA is $99$. With the linkage above, B's entrance stores the value $5$, and A's entrance loads it, so rA is $5$ again. The test program starts at A1, and for the plain linkage the two lines that save and restore rA are left out.

```text
A      STJ  BX
       LDA  HOLDA
AX     JMP  A1
B      STJ  AX
       STA  HOLDA
BX     JMP  B1
A1     ENTA 5
       JMP  B
       STA  RES        A stores its register
       HLT
B1     ENTA 99
       JMP  A
```

With the plain linkage the program leaves $99$ in RES and takes $12$ u up to the HLT. With the saving linkage it leaves $5$ in RES and takes $16$ u, which is $4$ u more, as the round-trip count predicts.

*Proof.* By the theorem, the transfers resume the coroutines at the right places, so only the value of rA needs an argument. Consider a call of B by A. The entrance of B runs STA HOLDA after STJ, so HOLDA gets rA as A had it. Nothing changes HOLDA before A is entered again, since only the two instructions that save and restore access it. When B calls A, the entrance of A runs LDA HOLDA, so rA is A's value. Between the two, B may change rA as it likes. The saving of B's register is not provided, and when B resumes, rA has the value that A had when it called. $\square$

The worked example also raises the question of the ideas part: what has a chain of coroutines gained over two passes? The last result states when the two forms are interchangeable and when they are not.

**Remark C1.1.4.2.5 (coroutines and passes, TAOCP Section 1.4.2).** A program of several passes, each of which reads the whole output of the pass before it, can be replaced by a chain of coroutines when each pass reads its input in the order in which it was written and never sends information back to a pass before it. The chain gives the same output. It has different costs from the passes: it saves the time and the space of the intermediate data, and it needs the programs of all the passes in memory together. The converse fails too. Two stages that send information in both directions cannot be put in the form of passes. A stage whose first item of output needs all of its input gains nothing from a chain, since it must store the whole stream.

Node: 1.4.2-informal-multipass · Lean: not yet stated

The worked example is a case. It could be done in two passes: EXPAND writes the characters of the result to a medium, and GROUP reads them from it. The coroutine version has no medium, and the two ways compare in three points. Each pass can be designed by itself, and so can each coroutine, so the design is no harder. A pass chain needs time and room for the intermediate data, and a chain of coroutines needs room for all the code at once.

The first statement holds because a pass is a deterministic function of the sequence it has read so far. Let pass 1 produce the sequence $x_1, x_2, \ldots$ and pass 2 consume it in the same order. In the coroutine chain, EXPAND passes the element $x_k$ to GROUP at the $k$-th transfer. By the linkage theorem GROUP resumes with the same state that pass 2 has after it has read $x_1, \ldots, x_{k-1}$, and the state of EXPAND is the state of pass 1 after it has written $x_k$. Both programs are deterministic, so by induction on $k$ the sequences and the final outputs agree.

A count for the worked program shows how the cost of the medium decides the time. In the worked program each character costs two calls ($1$ u each) and two entrances ($3$ u each), which is $8$ u. A two-pass version with an array of $e$ words in memory stores each character with STA and an index update and reads it with LDA and an index update, which is $2 + 1 + 2 + 1 = 6$ u. The array is cheaper by $2$ u for each character, so what the coroutines gain is the space: the two-pass version needs $e$ words for the array. If the medium is a tape, each word costs the time of writing and reading on the tape, which dominates everything else, and the advantage of coroutines grows with the cost of the medium.

The second limit is shown by a task that is not a chain. Print each of $n$ numbers divided by their sum. The first number printed depends on every input number, so any program must read all $n$ numbers before it prints the first. A chain of coroutines cannot give the numbers to the printer before the sum is known, so it needs a store of all $n$ numbers and has no advantage over a program of two passes.

### The exercises

Exercise 1 is a question of judgment and a good start: what would a short, convincing example of coroutines have to contain? Exercises 2 and 3 are about details of the worked program of Section 1.4.2, whose coroutines are called IN and OUT, and one method serves for any pair: follow the two resume cells through the first transfers, as in the tables above, and ask what each cell holds when a given instruction runs. Exercises 4 and 6 ask for the linkage on another machine and for a linkage of three coroutines, so the theorem and its proof are the material to adapt. Exercise 5 concerns the registers, and the register-saving linkage above is the starting point. Exercise 7, rated 30, is a program in the style of the worked example.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 1.4.2-1 | 10 | | informal | not yet stated | X1, 1.4.2-1 |
| 1.4.2-2 | 20 | ▶ | K3 | not yet stated | X1, 1.4.2-2 |
| 1.4.2-3 | 20 | | K2 | not yet stated | X1, 1.4.2-3 |
| 1.4.2-4 | 20 | | informal | not yet stated | X1, 1.4.2-4 |
| 1.4.2-5 | 15 | | K6 | not yet stated | X1, 1.4.2-5 |
| 1.4.2-6 | 22 | ▶ | K6 | not yet stated | X1, 1.4.2-6 |
| 1.4.2-7 | 30 | ▶ | K6 | not yet stated | X1, 1.4.2-7 |

### Lean

The Lean development models MIX and has a program logic for it, but it has no file for Section 1.4.2, so nothing in this chapter is stated or proved there. A coroutine transfer is built from STJ and a jump, both of which the model already has. The linkage theorem is a statement about the two cells AX and BX after each transfer, and it would become a family of triples of the program logic, one for each transfer. The worked program is further away, because it needs a model of the card reader and the punch with their input and output words, and the Lean model has no devices yet. The formula for the running time of the worked program therefore rests on the derivation above and on the random runs, and not on a proof assistant.

### Notes and history

The term coroutine comes from Melvin Conway, who described the idea in his paper *Design of a Separable Transition-Diagram Compiler*, *Communications of the ACM* 6 (1963), pages 396 to 408. The linkage of this section is the one that a MIX programmer can write with the tools of Section 1.4.1: two subroutine linkages that are tied together, so that each routine returns into the other.

Coroutines came into languages of the ALGOL family with the Simula languages. The book of Dahl, Dijkstra and Hoare, *Structured Programming* (1972), has examples of coroutines. A chain of coroutines resembles a pipeline of programs, as in a command that connects the output of one program to the input of the next. The stages in the middle are called filters.
