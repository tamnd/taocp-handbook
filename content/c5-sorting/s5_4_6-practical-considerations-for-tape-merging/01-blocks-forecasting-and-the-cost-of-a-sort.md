---
title: "Blocks, forecasting and the time of a tape sort"
follows: "5.4.6"
nodes: [5.4.6-def-overhead, 5.4.6-prop-time, Algorithm 5.4.6F, 5.4.6-prop-buffers, 5.4.6-def-hangup, 5.4.6-thm-hangup, 5.4.6-prop-rate]
sources: [Knu98]
reads_with: []
requires: [P3, P4, C5.5.4.1, C5.5.4.4, C5.5.4.5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Blocks, forecasting and the time of a tape sort

### Overview

The earlier sections of Section 5.4 count passes, but a pass over $N$ records of $C$ characters does not take $NC\tau$ units of time on a real tape unit. The tape holds the data in blocks, the unit leaves a gap of fixed length after each block, and the program needs a short time to start the next transfer. The block size is the memory divided by the number of buffers, so a merge of many tapes has small blocks and a large share of gap time. A method with few passes can therefore lose to a method with more passes on fewer tapes.

To compare methods one needs a formula for the time of a whole sort, which comes first. The merge itself needs a rule that tells it which block to read next, and the forecasting algorithm gives it: it reads ahead the block that will be needed soonest, and $2P$ input buffers always suffice for $P$ files, whereas $2P-1$ can fail. With the time formula and exact pass counts from own programs the methods of the earlier sections can then be compared, forward and backward. The last question is what happens when memory allows fewer buffers, and a Markov model of the stops answers it.

### The ideas

**Gap and block.** A tape unit reads or writes a block of $B$ characters in $B\tau$ time units. Between two blocks it passes a gap that costs $\gamma$ units. Each block also needs $\sigma$ units of computing time that cannot overlap with the transfer, for example to start the next transfer. A pass that moves $B$ characters of data takes $B+\gamma+\sigma$ units of character time, and the ratio of the two is the overhead ratio $\omega$.

**Memory is shared.** A merge of $P$ files needs one input buffer per file at least. To keep the tape moving it needs two buffers per file, because the next block must be on its way while the program uses the current one. It also needs two output buffers. So $B$ is about $M/(C(2P+2))$ records.

**Forecasting.** The merge must read the block that it needs next. Among the files whose blocks are not all read, the file whose last key in memory is the smallest runs out first, so the merge reads the next block of that file. No other file can need a block earlier.

**Fewer buffers.** With fewer than $2P$ input buffers a read may find no free buffer, and the tape stops. A Markov chain gives the mean number of such stops.

### Definitions, results and proofs

A block of $B$ characters costs more than its $B$ characters, and the first definition puts a number on the excess.

**Definition C5.5.4.6.1 (overhead ratio).** Let a file be stored in blocks of $B$ characters. Let $\gamma$ be the gap time and $\sigma$ the computing time per block, both measured in the time of one character. The overhead ratio of a transfer is $\omega=(B+\gamma+\sigma)/B$. For the input of the unsorted file and for the output of the sorted file the program uses its own block sizes $B_i$ and $B_o$ and the ratios $\omega_i=(B_i+\gamma)/B_i$ and $\omega_o=(B_o+\gamma)/B_o$, without $\sigma$.

Node: 5.4.6-def-overhead · Lean: not yet stated

The time of one pass over $N$ records of $C$ characters is $NC\omega\tau$ when $\tau$ is the time of one character, so a bigger block lowers $\omega$ and raises the memory use. Let $B=10000$, $\gamma=400$ and $\sigma=250$. Then $\omega=10650/10000=1.065$, and a pass over $60000$ records of $80$ characters at $\tau=1/60000$ takes $80\cdot1.065=85.2$ time units. With $B=14960$ and the same $\gamma$ and $\sigma$ the ratio is $\omega=15610/14960\approx1.0434$, smaller because the block is bigger.

With $\omega$ in hand, the time of a whole sort is the sum of three phases.

**Proposition C5.5.4.6.2 (time of a sort, TAOCP eq. 5.4.6-(9)).** Let a sort do one input pass, then $\pi$ merge passes and $\pi'$ rewind passes, then write the sorted file and rewind it. A merge pass moves all data once. A rewind pass is a rewind of all data and takes $\rho$ times the time of a merge pass. The number $\pi'$ counts the rewinds after the distribution and between the merges, and it does not count the rewind of the sorted file. Then the time is
$$NC\omega_i\tau+(\pi+\rho\pi')NC\omega\tau+(1+\rho)NC\omega_o\tau.$$

Node: 5.4.6-prop-time · Lean: not yet stated

The proof only adds the three phases.

*Proof.* The input phase reads the original file once, in blocks of size $B_i$, so it takes $NC\omega_i\tau$. The merge phase takes $\pi NC\omega\tau$ for the merge passes and, by the definition of the rewind pass, $\rho\pi'NC\omega\tau$ for the rewinds. The last phase writes $NC$ characters in blocks of size $B_o$, which takes $NC\omega_o\tau$, and rewinds the output tape, which takes $\rho NC\omega_o\tau$. The three times add. $\square$

The model takes the pass counts as inputs, and the tables below use them in a fixed way. The number $\pi$ is the merge cost divided by $S$ minus one, because the last merge writes the sorted file and belongs to the output phase. The number $\pi'$ is the rewind weight divided by $S$, with $S$ the number of initial runs, and the rewind weight leaves out the rewind of the sorted file, because the factor $1+\rho$ of the last term already counts it. For example, a balanced merge of $S=10$ runs on $T=4$ tapes rewinds the weights $5,6,6,8$ before its four merge passes, so $\pi=40/10-1=3$ and $\pi'=25/10=2.5$.

The time formula assumes the merge keeps the tape moving, and that needs a rule for the next read.

**Algorithm C5.5.4.6.3 (forecast merge, TAOCP Algorithm 5.4.6F).** Input: $P$ sorted files in blocks of $b$ records each, a memory of $2P$ input buffers and 2 output buffers of $b$ records. Output: the merge of the files, written block by block.

Node: Algorithm 5.4.6F · Lean: not yet stated

Each file keeps a queue of blocks in memory, and the first block of the queue is the current block. A read of the next block of some file is in flight during each cycle. The program picks the file for that read by forecasting: among the files that have blocks left on tape, it takes the file with the smallest last key in memory. A cycle ends when the program has filled one output buffer, and the read that was in flight then arrives.

```text
procedure ForecastMerge(files, b):
    for each file i:
        read its first block into a buffer;  last[i] <- the last key of that block
    m <- the file with blocks left that has the least last[m]
    if m exists: start reading the next block of file m into a free buffer
    t <- 0
    repeat until all records are written:
        while output buffer t is not full and records remain:
            for each file whose current block is empty:
                if the file has no blocks left: free the buffer; the file is finished
                else: the next block must be in memory (claim (ii) below);
                      free the buffer of the empty block and make the next block current
            move the record of least key among the current blocks to output buffer t
        wait until the read in flight ends; append its block to the queue of file m
        last[m] <- the last key of that block
        free every buffer whose block is empty and whose next block is in memory or does not exist
        m <- the file with blocks left that has the least last[m]
        if m exists: start reading the next block of file m into a free buffer (claim (i) below)
        start writing output buffer t;  t <- 1 - t
```

The keys are taken to be distinct, and equal keys are the subject of Exercise 5.4.6-5. While a cycle fills its output buffer, the records in the input buffers and in the output buffer of the cycle make exactly $P$ blocks of data, as long as every earlier cycle has started a read. At the start this holds with the $P$ first blocks. A cycle moves $b$ records from the input buffers to the output buffer, and at its end the output buffer leaves and one block of $b$ records arrives. The output so far is the least part of the merge, because every record that is not in memory has a key above the last key in memory of its file. When a cycle starts no read, no file has blocks left on tape, and from then on the claims below have nothing to prove.

The validity proof follows the counting argument of TAOCP Section 5.4.6 and needs two claims. (ii) Whenever the output buffer is not full and the current block of a file with blocks left on tape is empty, the next block of that file is in memory. (i) Each forecast finds a free buffer. The first claim says that the forecast always reads early enough, and the second that it always has room. Both come from counting records against the exact total $Pb$.

*Proof of validity with $2P$ buffers.* For (ii), take the first time it fails, for the file $i$. All records of file $i$ in memory have been written, so the key $\mathrm{last}[i]$ has been written, and with it every record of a smaller key. Let $j\ne i$ be a file with $k\ge2$ blocks in memory, and let $c_k$ be the last of them. The forecast chose $c_k$ when $\mathrm{last}[j]$ was the last key of the block $c_{k-1}$ before it. At that time file $i$ also had blocks on tape, so this key was less than $\mathrm{last}[i]$ at that time, which is at most $\mathrm{last}[i]$ now. So the blocks $c_1,\ldots,c_{k-1}$ have been written completely, and the records of file $j$ that are not written all lie in $c_k$. So each file $j\ne i$ has at most $b$ records in memory that are not written, and file $i$ has none. The input buffers then hold at most $(P-1)b$ records, the output buffer holds fewer than $b$, and the total is less than $Pb$, against the count above.

For (i), look at a forecast, after the arrival and the releases at the end of a cycle. The input buffers hold exactly $Pb$ records. A buffer is busy when it holds data or when it is the empty current block of a file whose next block is still on tape. By (ii) and the release rules, at most one buffer is busy and empty: the block that lost its last record with the last record of the cycle. Its file has no other block in memory. Every file has at most one busy buffer that holds data and is not full, its current block. Suppose all $2P$ buffers are busy. If no busy buffer is empty, at most $P$ of them are not full, so at least $P$ are full and the other buffers hold at least one record each, and the data is at least $Pb+P$. If one busy buffer is empty, the other $2P-1$ busy buffers belong to the other $P-1$ files. For $P=1$ this is impossible. For $P\ge2$ at least $P$ of them are full and the other $P-1$ hold at least one record each, so the data is at least $Pb+P-1$. Each case contradicts the count $Pb$. $\square$

A small run shows the forecast at work. Take $P=2$ and $b=2$ with the files $[2,5,9,14,20,23]$ and $[1,6,7,12,13,21]$. The next table lists the state at the start of each cycle. The column "reads" is the file whose block is in flight during the cycle, and a queue is a list of blocks with the current block first.

| Cycle | Output buffer | Reads | Queue of file 1 | Queue of file 2 | Records written |
|---|---|---|---|---|---|
| 1 | 0 | file 1 | $[2,5]$ | $[1,6]$ | $1,2$ |
| 2 | 1 | file 2 | $[5],[9,14]$ | $[6]$ | $5,6$ |
| 3 | 0 | file 2 | $[9,14]$ | $[7,12]$ | $7,9$ |
| 4 | 1 | file 1 | $[14]$ | $[12],[13,21]$ | $12,13$ |
| 5 | 0 | none | $[14],[20,23]$ | $[21]$ | $14,20$ |
| 6 | 1 | none | $[23]$ | $[21]$ | $21,23$ |

At the start the last keys are 5 and 6, so the first read is the next block of file 1, which is $[9,14]$. After cycle 1 the last keys are 14 and 6, so the read is of file 2, which is $[7,12]$. After cycle 2 they are 14 and 12, so file 2 again, with $[13,21]$. After cycle 3 they are 14 and 21, so file 1, with $[20,23]$. After that no file has blocks left on tape. The output is $1,2,5,6,7,9,12,13,14,20,21,23$, which is the merge.

Every block of the input is read once: $P$ blocks at the start and one block in each cycle until the tapes are empty. Each cycle writes one output block, so $N$ records give $\lceil N/b\rceil$ cycles, and each record leaves memory after one choice of the least of at most $P$ first keys.

One buffer fewer breaks the guarantee, and a concrete input shows it.

**Proposition C5.5.4.6.4 (a program with $2P-1$ input buffers fails, Exercise 5.4.6-3).** Algorithm C5.5.4.6.3 with $2P-1$ input buffers does not always find a free buffer for a read. For $P=2$ and $b=2$, the files $[1,3,4,5,6,7]$ and $[2,8]$ are an input on which it fails with 3 input buffers.

Node: 5.4.6-prop-buffers · Lean: not yet stated

The proof follows the algorithm by hand on the given input.

*Proof.* The blocks are $[1,3],[4,5],[6,7]$ for file 1 and $[2,8]$ for file 2. The program reads $[1,3]$ and $[2,8]$ into two buffers. The last keys are 3 and 8, so the first forecast is file 1, and the block $[4,5]$ goes into the third buffer. During cycle 1 the output buffer receives 1 and 2, and the buffers of the current blocks hold $[3]$ and $[8]$. No buffer is empty. The block $[4,5]$ arrives, and now the last keys are 5 for file 1 and file 2 has no block left on tape. The forecast is file 1 with the block $[6,7]$, but the three buffers hold $[3]$, $[8]$ and $[4,5]$. No buffer is free, and the read cannot start. With a fourth buffer the read starts and the merge ends with $1,\ldots,8$. $\square$

With $2P-1$ buffers, 1671 of 1952 random inputs for $P=2$ and $b=2$ and 661 of 1880 for $P=3$ and $b=3$ leave a read without a free buffer, and no input does for $b=1$.

When memory is tight the program has some spare buffers but fewer than $P$, and the number of stops can be modelled by a chain on the number of spare buffers that hold a block read ahead.

**Definition C5.5.4.6.5 (reading hangup).** A merge reads from $P$ files with $P+Q$ input buffers, so that $Q$ buffers are spare. In each cycle one block is read and $k$ files empty their current block. Let the state $s$ with $0\le s\le Q-1$ be the number of spare buffers that hold a block read ahead. In the model, $k$ has the probability $p_k=\binom Pk P^{-k}(1-1/P)^{P-k}$ for $0\le k\le P$. From the state $s$ the next state is $\max(0,s+1-k)$. If $s+1-k=Q$ the model counts one hangup and the state stays $Q-1$. The number $a^{(Q)}_n$ is the mean number of hangups in $n$ cycles that start in the state 0.

Node: 5.4.6-def-hangup · Lean: not yet stated

A hangup is a cycle in which the read finds all spare buffers full. Each of the $P$ files is equally likely to empty its block in a cycle, which gives the binomial law. Let $Q=1$. The only state is 0, and a hangup happens exactly when $k=0$, so $a^{(1)}_n=np_0$. Let $P=2$ and $Q=2$, so $p_0=1/4$, $p_1=1/2$, $p_2=1/4$. The states are 0 and 1. In the first cycle the state is 0, so $s+1-k=1-k\le1$ and there is no hangup, and the state becomes 1 with probability $1/4$. In the second cycle a hangup happens in the state 1 with $k=0$, which has the probability $1/4\cdot1/4$. So $a^{(2)}_1=0$ and $a^{(2)}_2=1/16$.

#### The generating-function step

For $Q=1$ the answer is immediate, and for $Q=2$ the chain has two states, so it reduces to one recurrence that can be solved in closed form.

**Theorem C5.5.4.6.6 (hangups for $Q=1$ and $Q=2$, TAOCP eq. 5.4.6-(10)).** For $Q=1$ the generating function is $\sum_na^{(1)}_nz^n=p_0z/(1-z)^2$. For $Q=2$,
$$a^{(2)}_n=\frac{p_0^2n}{1-p_1}-\frac{p_0^2(1-p_1^n)}{(1-p_1)^2},\qquad \sum_{n\ge0}a^{(2)}_nz^n=\frac{p_0^2z^2}{(1-z)^2(1-p_1z)}.$$

Node: 5.4.6-thm-hangup · Lean: not yet stated

The key idea is to write the chain for $Q=2$ as one recurrence for the probability $u_m$ of the state 1 after $m$ cycles, sum it to get $a_n$, and turn the two sums into generating functions.

*Proof.* The case $Q=1$ is the first case of Definition C5.5.4.6.5, and $\sum_nnp_0z^n=p_0z/(1-z)^2$.

For $Q=2$ the states are 0 and 1. From the state 0 the chain goes to 1 if $k=0$ (probability $p_0$) and stays in 0 otherwise. From the state 1 with $k=0$ there is a hangup and the chain stays in 1. With $k=1$ it stays in 1, and with $k\ge2$ it goes to 0. So from the state 1 the chain stays in 1 with probability $p_0+p_1$. Let $u_m$ be the probability of the state 1 after $m$ cycles, with $u_0=0$. Then
$$u_{m+1}=p_0(1-u_m)+(p_0+p_1)u_m=p_0+p_1u_m.$$
The solution is $u_m=p_0(1-p_1^m)/(1-p_1)$. A hangup in the cycle $m+1$ happens in the state 1 with $k=0$, so $a_n=p_0\sum_{m=0}^{n-1}u_m$. Summing the geometric series gives
$$a_n=\frac{p_0^2}{1-p_1}\Bigl(n-\frac{1-p_1^n}{1-p_1}\Bigr),$$
which is the stated formula.

For the generating function, let $U(z)=\sum_mu_mz^m$. The recurrence gives $U(z)=p_0z/((1-z)(1-p_1z))$. Since $a_n-a_{n-1}=p_0u_{n-1}$, the series $G(z)=\sum_na_nz^n$ satisfies $(1-z)G(z)=p_0zU(z)$, so $G(z)=p_0^2z^2/((1-z)^2(1-p_1z))$. $\square$

For $P=2$ and $n=2$: $\frac{(1/16)\cdot2}{1/2}-\frac{(1/16)(1-1/4)}{1/4}=\frac14-\frac3{16}=\frac1{16}$, which is the value found above. For $P=5$ and $n=3$ the formula gives $0.25873$, which is the entry of Table 5.

#### The asymptotic step

For large $n$ the term $p_1^n$ is small, so for $Q=2$
$$a^{(2)}_n=\alpha_2n+\beta_2+O(p_1^n),\qquad \alpha_2=\frac{p_0^2}{1-p_1},\quad\beta_2=-\frac{p_0^2}{(1-p_1)^2}.$$
The slope $\alpha_Q$ is the mean number of hangups per cycle in the steady state. For $Q=3$ it has a closed form.

**Proposition C5.5.4.6.7 (steady hangup rate for $Q=3$, TAOCP Section 5.4.6, Exercise 5.4.6-15).** The steady rate is $\alpha_3=p_0^3/((1-p_1)^2-p_0p_2)$.

Node: 5.4.6-prop-rate · Lean: not yet stated

The key idea is to find the steady probabilities of the three states from the balance of flow across two cuts. The rate is then $p_0$ times the probability of the top state.

*Proof.* The states are 0, 1, 2. From 2 a hangup happens with $k=0$. Let $x,y,z$ be the steady probabilities of the states 0, 1, 2 and let $w=1-p_0-p_1$. The flow up from $\{0,1\}$ to 2 is $p_0y$. The flow down from 2 to $\{0,1\}$ is $z(p_2+(1-p_0-p_1-p_2))=zw$, because from 2 the chain goes to 1 with $k=2$ and to 0 with $k\ge3$. So $y=zw/p_0$. The flow up from 0 to $\{1,2\}$ is $p_0x$. The flow down from $\{1,2\}$ to 0 is $yw+z(1-p_0-p_1-p_2)$, because from 1 the chain goes to 0 with $k\ge2$. So $p_0x=yw+z(w-p_2)$. Put $z=1$. Then $y=w/p_0$ and $x=(w^2/p_0+w-p_2)/p_0$, and
$$x+y+z=\frac{w^2+2p_0w+p_0^2-p_0p_2}{p_0^2}=\frac{(w+p_0)^2-p_0p_2}{p_0^2}=\frac{(1-p_1)^2-p_0p_2}{p_0^2}.$$
The hangup rate is $p_0z/(x+y+z)$ with the normalisation, which is the stated value. $\square$

For $P=5$: $p_0^3=0.035184$, $(1-p_1)^2=0.348572$, $p_0p_2=0.067109$, so $\alpha_3=0.035184/0.281463=0.125005$. The difference $a_{401}-a_{400}$ of the exact values is also $0.125005$, in agreement with the table of steady rates below.

### Algorithms and programs

The numbers in the tables below follow these rules. The balanced merge uses $T/2$ input tapes and $T/2$ output tapes and deals the runs to the output tapes in turn. The polyphase rows use the smallest perfect distribution with at least $S$ runs, and the backward polyphase row skips the levels $n$ with $n\bmod T=1$. The cascade rows use the smallest perfect cascade distribution with at least $S$ runs. In both polyphase rows and in the forward cascade row the real runs take the $S$ places of the perfect distribution that are merged the fewest times, and ties go to the tape with the smaller number first and then to the place nearer the front of the tape. In the backward cascade row the real runs fill the tapes in order up to their perfect counts and the dummy runs lie on top. The oscillating rows use Algorithm C5.5.4.5.5. A backward method whose last merge would give a descending run rewinds its input tapes before the last merge and reads them forward.

The number $\pi$ is the merge cost divided by $S$, minus 1, and the number $\pi'$ is the rewind weight divided by $S$. The length of a tape is the weight written on it since its last rewind. The tapes that must rewind between two phases rewind together, so such a group costs the largest length among its tapes. In the balanced merge all tapes rewind after each pass. In the polyphase merge the output tape and the emptied input tape rewind after each phase. In the forward cascade merge a tape that empties inside a phase and then receives output in the same phase rewinds alone before it is written, and at the end of each phase the tapes written in the phase rewind together with the next output tape. All forward methods also rewind their input tapes after the distribution. The rewind of the sorted file is not counted, as Proposition C5.5.4.6.2 says.

### Tables

#### Table 1: number of initial runs

The parameters are $N=60000$ records and a replacement selection with $P'=1100$ records in memory. The runs come from random keys, and the direction of the runs flips after every $g$ runs for the backward methods. The row "flip after 5" has $g=5$ and the row "flip after 1" has $g=1$. The values are the means of 30 inputs. The formula $N/(2P')+7/6$ is the approximation of the number of runs for the first row, with its constant taken from the section.

| Run direction | Mean $S$ | Least | Greatest |
|---|---|---|---|
| always ascending | 28.07 | 28 | 29 |
| flip after 5 runs | 30.00 | 30 | 30 |
| flip after every run | 37.00 | 37 | 37 |
| formula $N/(2P')+7/6$ | 28.44 | | |

With the flip after every 5 runs $S$ grows from 28 to 30, and with the flip after every run it grows to 37.

#### Table 2: merge and rewind passes ($T=4$)

Each cell is $\pi/\pi'$.

| Method | $S=10$ | $S=20$ | $S=40$ | $S=80$ | $S=160$ | $S=320$ |
|---|---|---|---|---|---|---|
| balanced forward | 3.000/2.500 | 4.000/3.000 | 5.000/3.500 | 6.000/4.000 | 7.000/4.500 | 8.000/5.000 |
| balanced backward | 3.000/0.000 | 4.000/0.800 | 5.000/0.000 | 6.000/0.800 | 7.000/0.000 | 8.000/0.800 |
| polyphase forward | 1.400/2.000 | 2.000/2.550 | 2.600/3.050 | 3.300/3.763 | 4.000/4.456 | 4.716/5.153 |
| polyphase backward | 1.400/0.000 | 2.200/0.000 | 2.600/0.000 | 3.300/0.000 | 4.000/0.000 | 4.588/0.000 |
| cascade forward | 1.600/2.700 | 2.400/4.350 | 3.125/5.300 | 3.812/6.537 | 4.631/7.075 | 5.213/6.850 |
| cascade backward | 2.000/0.500 | 3.000/0.000 | 4.000/0.475 | 5.000/0.000 | 6.000/0.450 | 6.000/0.447 |
| oscillating | 1.400/0.400 | 1.850/0.450 | 2.550/0.225 | 3.000/0.000 | 3.831/0.506 | 4.494/0.253 |

#### Table 3: merge and rewind passes ($T=6$)

| Method | $S=10$ | $S=20$ | $S=40$ | $S=80$ | $S=160$ | $S=320$ |
|---|---|---|---|---|---|---|
| balanced forward | 2.000/1.700 | 2.000/1.200 | 3.000/1.850 | 3.000/1.350 | 4.000/1.856 | 5.000/2.600 |
| balanced backward | 2.000/0.900 | 2.000/0.450 | 3.000/0.000 | 3.000/0.000 | 4.000/0.506 | 5.000/0.000 |
| polyphase forward | 0.700/1.000 | 1.200/1.550 | 1.600/1.875 | 2.125/2.438 | 2.594/2.900 | 3.131/3.416 |
| polyphase backward | 0.700/0.000 | 1.200/0.000 | 1.600/0.000 | 2.125/0.000 | 2.550/0.000 | 3.131/0.000 |
| cascade forward | 0.900/1.900 | 1.700/3.350 | 1.850/2.725 | 2.688/4.412 | 2.844/3.850 | 3.656/5.162 |
| cascade backward | 1.000/0.000 | 2.000/0.350 | 2.000/0.300 | 3.000/0.000 | 3.000/0.000 | 4.000/0.294 |
| oscillating | 0.700/0.100 | 0.950/0.050 | 1.500/0.500 | 1.875/0.312 | 2.375/0.156 | 2.766/0.078 |

In both tables the polyphase backward row has no rewind weight, as Proposition C5.5.4.4.6 says. The oscillating row has the least number of merge passes for every $S$ from 20 up in both tables, and it ties with polyphase at $S=10$. Its rewind weight is at most 0.506 of a pass.

#### Table 4: total time of a sort in the model

The parameters are $N=60000$, $C=80$, $M=120000$ characters of memory, $B_i=B_o=4000$, $\gamma=400$, $\sigma=250$, $\rho=0.4$, $\tau=1/60000$ and $T=6$. The block size is $B=\lfloor M/(C(2P+2))\rfloor C$, and the number of records in the sorting memory is $P'=(M-2B_i-2B)/C$. The number $S$ is the mean over 8 inputs, rounded, with the direction flip after 5 runs for the backward methods. Times are in time units, and one pass of $NC\tau$ is 80 units. The values of $\pi'$ include the rewind after the distribution.

| Method | $P$ | $B$ | $P'$ | $S$ | $\omega$ | $\pi$ | $\pi'$ | Input | Merge | Output | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| balanced forward | 3 | 14960 | 1026 | 30 | 1.0434 | 3.000 | 2.033 | 88.0 | 318.3 | 123.2 | 529.5 |
| balanced backward | 3 | 14960 | 1026 | 32 | 1.0434 | 3.000 | 0.000 | 88.0 | 250.4 | 123.2 | 461.6 |
| polyphase forward | 5 | 10000 | 1150 | 27 | 1.0650 | 1.407 | 1.667 | 88.0 | 176.7 | 123.2 | 387.9 |
| polyphase backward | 5 | 10000 | 1150 | 29 | 1.0650 | 1.483 | 0.000 | 88.0 | 126.3 | 123.2 | 337.5 |
| cascade forward | 5 | 10000 | 1150 | 27 | 1.0650 | 1.778 | 2.852 | 88.0 | 248.7 | 123.2 | 459.9 |
| cascade backward | 5 | 10000 | 1150 | 29 | 1.0650 | 2.000 | 0.310 | 88.0 | 181.0 | 123.2 | 392.2 |
| oscillating | 5 | 10000 | 1150 | 29 | 1.0650 | 1.310 | 0.310 | 88.0 | 122.2 | 123.2 | 333.4 |

The input time is $NC\omega_i\tau=88.0$ for every method with $\omega_i=1.1$, and the output time is $(1+\rho)NC\omega_o\tau=123.2$, so the merge time is the only part that depends on the method. The oscillating sort has the smallest merge time and the smallest total, and backward polyphase is about 4 units behind. The forward balanced merge is the slowest, 529.5 against 333.4 for the oscillating sort. The forward cascade merge has a larger $\pi'$ than the forward polyphase merge, because a tape that empties inside a phase rewinds before the merge goes on.

#### Table 5: hangups for $P=5$

Exact values of $a^{(Q)}_n$ from the chain, with the probabilities $p_0,\ldots,p_5=0.32768,\ 0.4096,\ 0.2048,\ 0.0512,\ 0.0064,\ 0.00032$.

| $n$ | $Q=1$ | $Q=2$ | $Q=3$ |
|---|---|---|---|
| 1 | 0.32768 | 0 | 0 |
| 2 | 0.65536 | 0.10737 | 0 |
| 3 | 0.98304 | 0.25873 | 0.03518 |
| 5 | 1.63840 | 0.60485 | 0.18327 |
| 10 | 3.27680 | 1.51067 | 0.73668 |

Next to them stand the asymptotic values. For $Q=2$ the formula gives $\alpha_2=0.18187$ and $\beta_2=-0.30804$, so $a^{(2)}_{10}\approx1.5106$, which matches the table. The steady rate $\alpha_Q$ for each $P$ is in the next table, from $a_{401}-a_{400}$ computed with fractions.

| $P$ | $\alpha_1$ | $\alpha_2$ | $\alpha_3$ | $\alpha_4$ | $\alpha_5$ | $\alpha_6$ |
|---|---|---|---|---|---|---|
| 2 | 0.2500 | 0.1250 | | | | |
| 3 | 0.2963 | 0.1580 | 0.1071 | | | |
| 4 | 0.3164 | 0.1732 | 0.1184 | 0.0900 | | |
| 5 | 0.3277 | 0.1819 | 0.1250 | 0.0952 | 0.0769 | |
| 6 | 0.3349 | 0.1875 | 0.1293 | 0.0987 | 0.0798 | 0.0670 |

The rate falls with $Q$ but is not zero at $Q=P$. The model has no forecasting, so it does not describe the case of $2P$ buffers, where Algorithm C5.5.4.6.3 has no hangup. It is a model for a program with few spare buffers.

### The exercises

The 16 exercises of Section 5.4.6 follow the order of the section. Exercises 5.4.6-1 and 5.4.6-2 are about blocks and the charts that show them, from the number of characters on a tape to a blank buffer in a line of a chart. Exercises 5.4.6-3 to 5.4.6-5 return to forecasting, with $2P-1$ buffers, a single file and equal keys. Exercises 5.4.6-6 to 5.4.6-9 and 5.4.6-13 test the merge methods against the machine, with an overlapped rewind, a distribution with insertion, runs on different tapes, backward polyphase on six tapes and the oscillating sort on four reels. Exercises 5.4.6-10 to 5.4.6-12 are about rewinding, and the last three turn to the hangup formula for two spare buffers, its generating function and a full chart study. No solution of this section has been written yet.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.4.6-1 | 13 |  | characters per tape for block size $n$ | not yet stated | not yet in X3 |
| 5.4.6-2 | 15 |  | a blank buffer in a line of a chart | not yet stated | not yet in X3 |
| 5.4.6-3 | 20 |  | the forecast merge with $2P-1$ buffers | not yet stated | not yet in X3 |
| 5.4.6-4 | 20 |  | the forecast merge for one file | not yet stated | not yet in X3 |
| 5.4.6-5 | 21 | ▶ | equal keys in forecasting | not yet stated | not yet in X3 |
| 5.4.6-6 | 22 |  | cascade merge with overlapped rewind | not yet stated | not yet in X3 |
| 5.4.6-7 | 26 | ▶ | distribution and insertion in an example | not yet stated | not yet in X3 |
| 5.4.6-8 | 20 |  | consecutive runs on different tapes | not yet stated | not yet in X3 |
| 5.4.6-9 | 22 | ▶ | backward polyphase on six tapes | not yet stated | not yet in X3 |
| 5.4.6-10 | 23 | M | the rewind length of about 54 percent | not yet stated | not yet in X3 |
| 5.4.6-11 | 23 |  | rewind at low and high speed | not yet stated | not yet in X3 |
| 5.4.6-12 | 40 |  | six tapes used as three pairs | not yet stated | not yet in X3 |
| 5.4.6-13 | 20 |  | the oscillating sort of five tapes on four reels | not yet stated | not yet in X3 |
| 5.4.6-14 | 19 | M | the formula for two spare buffers | not yet stated | not yet in X3 |
| 5.4.6-15 | 29 | HM | the generating function of the hangup count | not yet stated | not yet in X3 |
| 5.4.6-16 | 41 |  | a chart study for 100000 records | not yet stated | not yet in X3 |

### Lean

This part has no Lean counterpart, so its numbers rest on the proofs and the exact computations above. The proof of Theorem C5.5.4.6.6 is a recurrence for a two-state chain and a geometric sum, and the project has no model of a Markov chain with these states to carry it. The forecasting algorithm would first need a model of buffers and blocks.

### Notes and history

The section shows that the best method by passes is not always the best method by time. The block size shrinks when more tapes are read at once, so $\omega$ grows with $P$, and the polyphase and cascade methods pay for their small number of passes with a larger ratio than the balanced merge. The comparison of Table 4 and the exact numbers of Tables 2 and 3 are additions of the handbook, computed for the parameters stated with them. The validity proof of Algorithm C5.5.4.6.3 follows the counting argument of the section, adapted to the release rules of the steps above. The Markov model of the hangup count and the formulas of Theorem C5.5.4.6.6 and Proposition C5.5.4.6.7 are those of the section, and the proofs here are the handbook's own.
