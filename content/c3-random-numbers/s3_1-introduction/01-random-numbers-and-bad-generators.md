---
title: Random numbers and two bad generators
follows: "3.1"
nodes: [3.1-def-uniform, 3.1-ex-expected-counts, 3.1-def-pseudorandom, 3.1-def-middle-square, 3.1-thm-cycle, Algorithm 3.1K, 3.1-ex-fixed-point, 3.1-alg-loop]
sources: [Knu97]
reads_with: []
requires: [P4, P2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Random numbers and two bad generators

### Overview

Section 3.1 of TAOCP gives eight uses of random numbers: simulation, sampling, numerical analysis, the testing and the design of algorithms, decisions, cryptography, graphics and music, and games. It then asks what a random number is. The answer is that a single number is never random. A sequence of numbers is random when each number is chosen with no regard for the others and with a stated chance of lying in each range. The section next tells the early history of sources: tables, machines, and rules inside the program. It studies the rule of von Neumann, the middle-square method, and a very complicated rule of the author, which fell into a fixed point at once. The section prepares the rest of Chapter 3. It uses only elementary probability (P4) and the floor and mod functions (P2).

### The ideas

**A number is not random, a sequence is.** Ask if $2$ is a random number. The question has no answer. Ask instead how a program should pick a digit. A fair way is to give each of the ten digits the chance $\tfrac1{10}$ and to make each pick independent of the earlier ones. All the statements of Chapter 3 are about a source of picks of this kind, or about a rule that imitates one.

**Counts are only about equal.** In ten random digits, the chance of exactly one zero is $\binom{10}{1} \cdot 9^9 / 10^{10} = 0.387420489$, a little under two in five. So a sample with no zero (chance $0.9^{10} \approx 0.3487$) and a sample with two zeros (chance $\binom{10}{2} 9^8/10^{10} \approx 0.1937$) are normal. A sample of exactly equal counts is rare. For one million digits the chance of exactly $100000$ zeros is $0.0013298\ldots$, about one in $752$. A good source gives counts close to the mean, and Section 3.3 measures "close".

**Past digits tell nothing.** After $999999$ zeros in a row, the next digit is a zero with chance $\tfrac1{10}$ exactly. The long run of zeros has the same chance as any other string of $999999$ digits. These two facts look odd, and both follow from independence (the theorem on strings below).

**A fixed rule makes a fixed sequence.** A program that uses a table of random digits needs memory and input time, and a device attached to the machine gives a different sequence in each run, so a bug cannot be repeated. A rule $X_{n+1}=f(X_n)$ gives the same sequence for the same start. The sequence is not random. It only looks random. Chapter 3 calls such a sequence random for short, and keeps "pseudorandom" for the moment when the difference matters.

**A rule on a finite set must loop.** If $X_n$ is one of $m$ values, the sequence repeats after at most $m$ steps. The middle-square method shows how bad a loop can be, and Section 3.2.1 will show how to make the loop as long as possible.

**Chosen at random is not random.** The author built a rule of ten stages, and two digits of $X$ choose the first stage and the number of runs. The rule is complicated, and still some number is mapped to itself. A complicated rule with no theory behind it gives no guarantee, and Section 3.2 replaces it by a simple rule with a theory.

### Definitions, results and proofs

**Definition C3.3.1.1 (uniform distribution and independent numbers, TAOCP Section 3.1).** Let $S$ be a finite set with $s$ elements. A random pick from $S$ is uniform if each element has chance $1/s$. A sequence $U_0, U_1, \ldots$ of picks from $S$ is independent and uniform if, for each $n$ and each choice $v_0, \ldots, v_{n-1}$ of elements of $S$, the chance that $U_0 = v_0, \ldots, U_{n-1}=v_{n-1}$ is $s^{-n}$.

Node: 3.1-def-uniform · Lean: not yet stated

*Explanation.* The informal picture is a list of draws that do not influence one another, each with known chances for its values. The definition makes that picture exact for a finite set. A distribution is uniform unless the text says another one. For real numbers, Section 3.2 turns an integer pick $X$ from $\{0, \ldots, m-1\}$ into the fraction $X/m$ in $[0,1)$.

*Example 1.* A fair die is a uniform pick from $\{1, \ldots, 6\}$. Two throws are independent and uniform when each of the $36$ pairs has chance $\tfrac1{36}$.

*Example 2.* Take $S=\{0,1,2\}$ and the sequence $U_0=0$, $U_1=1$, $U_2=2$, $U_3=0$ and so on without end. Each single $U_n$ is not random, and the sequence is not independent, because the chance of the pair $(0, 0)$ at positions $0$ and $1$ is $0$, not $\tfrac19$.

**Theorem C3.3.1.2 (every string and every next digit, TAOCP Section 3.1).** Let $U_0, U_1, \ldots$ be independent and uniform on the digits $\{0, \ldots, 9\}$. Then each string of $N$ digits has the chance $10^{-N}$. Also, for each string $w$ of $N$ digits and each digit $d$, the chance that $U_N=d$, given that $U_0\ldots U_{N-1}=w$, is $\tfrac1{10}$.

Node: 3.1-ex-expected-counts · Lean: not yet stated

*Explanation.* The first claim says that the string of $999999$ zeros is as likely as any other string. The second claim says that a long run does not change the next pick. Both claims are the definition read in two ways. People find them odd because a count such as "$100000$ zeros" is a set of many strings, and that set is much larger than the set that contains the one string "all zeros".

*Example.* Take $N=4$. The strings $0000$ and $3719$ both have the chance $10^{-4}$. The set of strings with four equal digits has $10$ elements and the chance $10^{-3}$. The set of strings with all four digits different has $10\cdot 9\cdot 8\cdot 7 = 5040$ elements and the chance $0.504$. If the first four picks are $0000$, the chance that the fifth is $0$ is $\dfrac{10^{-5}}{10^{-4}} = \tfrac1{10}$.

*Proof.* The first claim is the definition with $s=10$ and $n=N$. For the second claim, the chance that $U_0\ldots U_{N-1}=w$ and $U_N=d$ is $10^{-(N+1)}$ by the definition with $n=N+1$. The conditional chance is the quotient of this by the chance $10^{-N}$ of $w$, that is, $\tfrac1{10}$. $\blacksquare$

**Definition C3.3.1.3 (a pseudorandom sequence, TAOCP Section 3.1).** A sequence is generated by a rule $f$ from a start $X_0$ when $X_{n+1}=f(X_n)$ for all $n\ge0$. Such a sequence is pseudorandom when it is made in this way and is meant to be used as if it were independent and uniform.

Node: 3.1-def-pseudorandom · Lean: not yet stated

*Explanation.* The sequence depends on one number, $X_0$, and so it cannot be independent in the sense of the first definition: the chance of $X_1=v$ given $X_0=u$ is $1$ for $v=f(u)$ and $0$ for the others. The word "random" is kept for a sequence that passes the tests of Section 3.3 and behaves like a random one in the use that is made of it. Exercise 3.1-5 uses the loop below to show that such a sequence always ends in a loop.

*Example.* Let $f(x)=(3x+1) \bmod 7$ and $X_0=2$. The sequence is $2, 0, 1, 4, 6, 5, 2, 0, \ldots$. It is a loop of length $6$ from the start, and it uses six of the seven values.

**Definition C3.3.1.4 (the middle-square method, TAOCP Section 3.1).** Let the numbers have $2k$ digits in base $b$. The rule $f$ squares $X$, writes the square with $4k$ digits (with zeros on the left), and keeps the $2k$ digits in the middle, that is, the digits at the places $k$ to $3k-1$ counted from the right, starting at $0$. In symbols, $f(X) = \lfloor X^2/b^{k}\rfloor \bmod b^{2k}$.

Node: 3.1-def-middle-square · Lean: not yet stated

*Explanation.* The rule was proposed by von Neumann about 1946. The idea is that the middle of a square is a good scramble of the number. The method is easy to code, and it is poor. The next two blocks show the reason.

*Example 1.* Take $b=10$, $k=2$ and $X_0=2916$. The square is $2916^2=8503056$. Written with eight digits it is $08503056$, and the middle four digits are $5030$. Next, $5030^2=25300900$, with middle $3009$. Then $3009^2=9054081 \to 09054081$, with middle $0540$, which is the number $540$. Finally $540^2=291600 \to 00291600$, with middle $2916$. The sequence is $2916, 5030, 3009, 540, 2916, \ldots$, a loop of length $4$ that starts at once.

*Example 2.* Take $X_0=1329$. The squares are $1329^2=01766241$, $7662^2=58706244$, $7062^2=49871844$ and $8718^2=76003524$, so the sequence is $1329, 7662, 7062, 8718, 35, 12, 1, 0, 0, \ldots$. Here $35^2=1225 \to 00001225$ has the middle $0012$, $12^2=144 \to 00000144$ has the middle $0001$, and $1^2=1$ has the middle $0000$. Zero maps to zero, so the sequence has dropped to zero after seven steps and stays there.

*Example 3 (all four-digit numbers).* A program that follows the rule from each of the $10000$ starts finds that the sequence ends in one of eight loops. The table gives, for each loop, its numbers and the number of starts that end in it.

| Loop | Length | Starts that end in it |
|---|---|---|
| $2100, 4100, 6100, 8100$ | 4 | 6291 |
| $0$ | 1 | 1968 |
| $1600, 3600, 5600, 9600$ | 4 | 1360 |
| $2500$ | 1 | 130 |
| $100$ | 1 | 104 |
| $540, 2916, 3009, 5030$ | 4 | 86 |
| $7600$ | 1 | 60 |
| $3792$ | 1 | 1 |

The counts add up to $6291+1968+1360+130+104+86+60+1=10000$. The method is poor: $6291$ starts, more than three out of five, end in the same loop of length $4$, and $1968$ end at zero. The number $3792$ is a fixed point, since $3792^2=14379264$ has the middle $3792$ again.

**Theorem C3.3.1.5 (a rule on a finite set ends in a loop, TAOCP Section 3.1, exercise 3.1-6).** Let $S$ be a set with $m$ elements, let $f:S\to S$ be any function, and let $X_0\in S$ with $X_{n+1}=f(X_n)$. Then there are integers $\mu\ge0$ and $\lambda\ge1$ such that $X_0, \ldots, X_{\mu+\lambda-1}$ are all different and $X_{n+\lambda}=X_n$ for each $n\ge\mu$. Also $\mu+\lambda\le m$, and $\lambda$ is the least period of the sequence from the place $\mu$ on.

Node: 3.1-thm-cycle · Lean: not yet stated

*Explanation.* The number $\mu$ is the length of the tail, and $\lambda$ is the length of the loop (the period). The theorem is true for any rule, however complicated, and so Algorithm 3.1K below has a loop too, even if its fixed point had not been found. In Lean, Mathlib has `Function.minimalPeriod` and `Function.IsPeriodicPt` for the period of a point under $f$, but it has no statement of the tail and the loop for a function on a finite type that this chapter could name. The statement is not in Lean yet.

*Example.* With $S=\{0,\ldots,9\}$ and $f(x) = (x^2+1) \bmod 10$, start at $X_0=3$. The values are $3, 0, 1, 2, 5, 6, 7, 0$. So $X_7=X_1$, and $\mu=1$, $\lambda=6$, and $\mu+\lambda=7\le10$.

*Proof.* Among $X_0, \ldots, X_m$ there are $m+1$ values in a set of $m$ elements, so two are equal. Let $j$ be the least index such that $X_j$ equals some earlier $X_i$. Then $X_0, \ldots, X_{j-1}$ are different, $i$ is the one earlier index with $X_i=X_j$, and $j\le m$. Put $\mu=i$ and $\lambda=j-i\ge1$. Then $\mu+\lambda=j\le m$, and the values $X_0, \ldots, X_{\mu+\lambda-1}=X_{j-1}$ are different. From $X_{\mu+\lambda}=X_\mu$ and the rule, induction on $t$ gives $X_{\mu+\lambda+t}=X_{\mu+t}$ for all $t\ge0$: the step is $X_{\mu+\lambda+t+1}=f(X_{\mu+\lambda+t})=f(X_{\mu+t})=X_{\mu+t+1}$. This is the claim for $n=\mu+t$. Last, a period $\lambda'<\lambda$ from the place $\mu$ would give $X_{\mu+\lambda'}=X_\mu$, and then $j$ would not be the least index with a repeat, because $\mu+\lambda'<j$. $\blacksquare$

### Algorithms and programs

**Algorithm C3.3.1.6 (the composed generator of 1959, TAOCP Algorithm 3.1K).** The input is a ten-digit decimal number $X$ with $0\le X<10^{10}$. The output is the next number of the sequence, also a ten-digit number.

Node: Algorithm 3.1K · Lean: not yet stated

*The idea.* The algorithm is a list of ten stages $T_0, \ldots, T_9$. A digit of $X$ chooses the stage where a run starts, and another digit chooses how many runs are made. The aim was to make the result impossible to predict. The proof below shows what the stages keep true. The last paragraph of this block shows that the aim was not reached.

*The stages.* Each stage replaces $X$. The number $X$ is written with ten digits, with zeros on the left when needed.

| Stage | Name | The new $X$ |
|---|---|---|
| $T_0$ | raise | $X+5\cdot10^9$ if $X<5\cdot10^9$, else $X$ |
| $T_1$ | middle of the square | $\lfloor X^2/10^5\rfloor \bmod 10^{10}$ |
| $T_2$ | multiply | $(1001001001\,X) \bmod 10^{10}$ |
| $T_3$ | complement | $X+9814055677$ if $X<10^8$, else $10^{10}-X$ |
| $T_4$ | swap halves | $10^5\,(X \bmod 10^5)+\lfloor X/10^5\rfloor$ |
| $T_5$ | multiply | $(1001001001\,X) \bmod 10^{10}$ |
| $T_6$ | lower the digits | each nonzero digit of $X$ is lowered by $1$ |
| $T_7$ | offset | $X^2+99999$ if $X<10^5$, else $X-99999$ |
| $T_8$ | normalize | multiply $X$ by $10$ until $X\ge10^9$ |
| $T_9$ | middle of $X(X-1)$ | $\lfloor X(X-1)/10^5\rfloor \bmod 10^{10}$ |

*The steps.*

```text
Compose(X):
  Y := floor(X / 10^9)                 -- top digit, the number of extra runs
  repeat
    Z := floor(X / 10^8) mod 10        -- second digit, the first stage
    for j := Z to 9: apply T_j to X
    if Y = 0: return X
    Y := Y - 1
```

The loop makes $Y+1$ runs. A run applies the stages $T_Z, T_{Z+1}, \ldots, T_9$ in this order, with $Z$ read at the start of the run.

*A worked run.* Take $X=0123456789$. The top digit is $Y=0$ and the second digit is $Z=1$. So one run starts at $T_1$.

| After stage | $X$ |
|---|---|
| $T_1$ | 2415787501 |
| $T_2$ | 6704288501 |
| $T_3$ | 3295711499 |
| $T_4$ | 1149932957 |
| $T_5$ | 1039889957 |
| $T_6$ | 0028778846 |
| $T_7$ | 0028678847 |
| $T_8$ | 2867884700 |
| $T_9$ | 7626496262 |

For example, $T_1$: $123456789^2=15241578750190521$. Written with $20$ digits this is $00015241578750190521$, and removing the last $5$ digits and keeping $10$ gives $2415787501$. For $T_3$: $6704288501\ge10^8$, so the new value is $10^{10}-6704288501=3295711499$. For $T_7$: $28778846\ge10^5$, so $28778846-99999=28678847$. For $T_8$: $28678847$ has $8$ digits, so two multiplications by $10$ give $2867884700$. Since $Y=0$, the output is $7626496262$. A second start, $1111111111$, has $Y=1$ and $Z=1$, so it makes two runs, and the output is $6010412896$.

*Correctness.* The claim is that the algorithm is defined for each input and stops, and that every value of $X$ stays in $0\le X<10^{10}$. Consider stage by stage.

- $T_0$: if $X<5\cdot10^9$ then $X+5\cdot10^9<10^{10}$.
- $T_1$, $T_2$, $T_5$, $T_9$: the result is a remainder mod $10^{10}$. In $T_9$ the number $X(X-1)$ is not negative, since $X(X-1)\ge0$ for every integer $X\ge0$.
- $T_3$: if $X<10^8$ then $X+9814055677<9.92\cdot10^9<10^{10}$. Else $10^{10}-X$ lies in $1\ldots 9.9\cdot 10^{9}$.
- $T_4$: both halves have at most $5$ digits, so the sum is below $10^{10}$.
- $T_6$: each digit goes down or stays, so the value does not grow.
- $T_7$: if $X<10^5$ then $X\le99999$ and $X^2+99999\le99999\cdot100000<10^{10}$, and this value is at least $99999$, so it is positive. If $X\ge10^5$ then $X-99999\ge1$. So after $T_7$ the number $X$ is at least $1$.
- $T_8$: here $X\ge1$. If the run started at $T_7$ or before, $T_7$ made $X\ge1$. If the run starts at $T_8$, the second digit of $X$ is $8$, so $X\ge8\cdot10^8$. So at most $9$ multiplications by $10$ give $X\ge10^9$. The value is then below $10^{10}$ because the step that crosses $10^9$ starts from a value below $10^9$.

So $T_8$ always stops. The outer loop makes $Y+1\le10$ runs, so the algorithm stops.

*Cost.* A run applies at most $9$ stages other than $T_8$, and $T_8$ makes at most $9$ multiplications by $10$. So a run has at most $18$ arithmetic operations, and a call has at most $10\cdot18=180$, since there are at most $10$ runs.

*What goes wrong.* The theorem on loops above says that the sequence $X, f(X), f(f(X)), \ldots$ of calls ends in a loop, where $f$ is the map of this algorithm on the $10^{10}$ numbers. Algorithm C3.3.1.8 below, applied to the start $X_0=123456789$, finds a tail of $4112$ values and then a loop of length $3178$, so $7290$ different values are met in all. The sequence is not a source of "almost infinitely many" numbers. The algorithm looks random and has the same weakness as every rule on a finite set. A start such as $X=6065038420$ is worse: it is mapped to itself.

**Example C3.3.1.7 (a fixed point of the composed generator, TAOCP Section 3.1).** The number $6065038420$ is a fixed point of $f$: one call of Compose with this input returns the same number.

Node: 3.1-ex-fixed-point · Lean: not yet stated

*Explanation.* Here $Y=6$, so the call makes seven runs. The runs start at the stages $T_0, T_3, T_9, T_3, T_2, T_8, T_1$, in this order, because each run reads $Z$ from the number that the earlier run made. The last run ends with the start number. Nothing in the rule says that this could happen.

*Check.* The value of $X$ after each run, with the $Z$ that started the run, is: $Z=0$, $0323372207$; $Z=3$, $1905867781$; $Z=9$, $3319967479$; $Z=3$, $1226919902$; $Z=2$, $5870802097$; $Z=8$, $3172562687$; $Z=1$, $6065038420$. Each $Z$ is the second digit of the value before it, and the seventh run ends with the start number.

**Algorithm C3.3.1.8 (the period of a sequence with two numbers of memory, TAOCP Section 3.1, exercise 3.1-6).** The input is a rule $f$ on a finite set and a start $x_0$. The output is the tail length $\mu$ and the loop length $\lambda$ of the theorem on loops, using the memory of two values of the sequence.

Node: 3.1-alg-loop · Lean: not yet stated

*The idea.* Two pointers walk on the sequence, the slow one by one step and the fast one by two steps, until they meet. The meeting shows that both are in the loop. A second walk, from the start and from the meeting point at the same speed, finds the first place of the loop. A third walk around the loop counts it.

*The steps.*

```text
Loop(f, x0):
  slow := f(x0);  fast := f(f(x0))
  while slow != fast:  slow := f(slow);  fast := f(f(fast))
  slow := x0;  mu := 0
  while slow != fast:  slow := f(slow);  fast := f(fast);  mu := mu + 1
  fast := f(slow);  lam := 1
  while slow != fast:  fast := f(fast);  lam := lam + 1
  return (mu, lam)
```

*A worked run.* Use the middle-square rule on four digits with $x_0=9999$. The sequence is $x_0=9999, 9800, 400, 1600, 5600, 3600, 9600, 1600, 5600, 3600, 9600, \ldots$, with $x_7=x_3$.

| Walk 1: slow at $x_i$, fast at $x_{2i}$ | slow | fast |
|---|---|---|
| $i=1$ | 9800 | 400 |
| $i=2$ | 400 | 5600 |
| $i=3$ | 1600 | 9600 |
| $i=4$ | 5600 | 5600 |

They meet at $i=4$ with the value $5600$. In walk 2, the pointers start at $x_0=9999$ and $x_4=5600$ and move one step at a time: $(9800,3600)$, $(400,9600)$, $(1600,1600)$. They meet after three steps, so $\mu=3$. In walk 3, the slow pointer rests at $1600$ and the fast one moves: $5600, 3600, 9600, 1600$. It returns after four steps, so $\lambda=4$. This agrees with the table of loops above.

*Correctness.* By the theorem on loops, $x_i=x_j$ with $i<j$ holds if and only if $i\ge\mu$ and $\lambda\mid(j-i)$. Walk 1 compares $x_i$ with $x_{2i}$, so the first meeting is at the least $i\ge1$ with $i\ge\mu$ and $\lambda\mid i$. This $i$ exists, and $i\le\max(\mu,1)+\lambda-1$, so walk 1 stops. Walk 2 compares $x_k$ with $x_{i+k}$. Since $\lambda\mid i$, the two are equal if and only if $k\ge\mu$, so the first meeting is at $k=\mu$ (at once when $\mu=0$), and the counter ends at $\mu$. In walk 3 the slow pointer rests at $x_\mu$ and the fast pointer is at $x_{\mu+t}$ after $t$ steps, with the counter equal to $t$. The two meet when $\lambda\mid t$, so the first meeting is at $t=\lambda$ and the counter ends at $\lambda$.

*Cost.* Walk 1 makes $3$ evaluations of $f$ to set up and $3$ more in each further round, so $3i$ in all, where $i$ is the place of the first meeting. Walk 2 makes $2\mu$ evaluations and walk 3 makes $\lambda$. The total is $3i+2\mu+\lambda$, which is at most $3(\mu+\lambda)+2\mu+\lambda$. For the run above, $i=4$, $\mu=3$ and $\lambda=4$, so the total is $12+6+4=22$ evaluations, with $f$ applied $12$ times in walk 1, $6$ times in walk 2 and $4$ times in walk 3.

### The exercises

The table has the 23 exercises of Section 3.1. The Markers column has the symbols of the book. The Solution column links to the solutions of X2, when they are written.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 3.1-1 | 20 | ▶ | informal | not yet stated | X2, Exercise 3.1-1 |
| 3.1-2 | 22 | M | K3 | not yet stated | X2, Exercise 3.1-2 |
| 3.1-3 | 10 |  | K3 | not yet stated | X2, Exercise 3.1-3 |
| 3.1-4 | 20 |  | K3 | not yet stated | X2, Exercise 3.1-4 |
| 3.1-5 | 15 |  | K1 | not yet stated | X2, Exercise 3.1-5 |
| 3.1-6 | 21 | ▶ M | K5 | not yet stated | X2, Exercise 3.1-6 |
| 3.1-7 | 21 | ▶ M | K5 | not yet stated | X2, Exercise 3.1-7 |
| 3.1-8 | 23 |  | K3 | not yet stated | X2, Exercise 3.1-8 |
| 3.1-9 | 14 | M | K1 | not yet stated | X2, Exercise 3.1-9 |
| 3.1-10 | 16 | M | K7 | not yet stated | X2, Exercise 3.1-10 |
| 3.1-11 | 26 | ▶ M | K7 | not yet stated | X2, Exercise 3.1-11 |
| 3.1-12 | 31 | ▶ M | K7 | not yet stated | X2, Exercise 3.1-12 |
| 3.1-13 | 42 | M | K7 | not yet stated | X2, Exercise 3.1-13 |
| 3.1-14 | 38 | M | K7 | not yet stated | X2, Exercise 3.1-14 |
| 3.1-15 | 15 | M | K3 | not yet stated | X2, Exercise 3.1-15 |
| 3.1-16 | 15 |  | K3 | not yet stated | X2, Exercise 3.1-16 |
| 3.1-17 | 10 |  | K3 | not yet stated | X2, Exercise 3.1-17 |
| 3.1-18 | 20 | M | K5 | not yet stated | X2, Exercise 3.1-18 |
| 3.1-19 | 47 | HM | K9 | not yet stated | X2, Exercise 3.1-19 |
| 3.1-20 | 30 |  | K8 | not yet stated | X2, Exercise 3.1-20 |
| 3.1-21 | 40 |  | K2 | not yet stated | X2, Exercise 3.1-21 |
| 3.1-22 | 21 |  | informal | not yet stated | X2, Exercise 3.1-22 |
| 3.1-23 | 26 | ▶ M | K1 | not yet stated | X2, Exercise 3.1-23 |

Exercise 1 asks which physical methods give a fair digit, and exercise 22 asks if the values $f(0), f(1), \ldots$ of a random function make a good source: both are about what randomness means. Exercises 2 and 3 are quick computations of a probability and of a middle square, and exercise 8 asks for the full map of the two-digit middle-square method, like the table above for four digits. Exercises 4, 5, 20 and 21 are about Algorithm 3.1K. Exercise 6 is the loop theorem and the two-pointer algorithm above, and exercise 7 is a faster variant of that algorithm. Exercises 9 and 10 are the failure of the middle-square method for numbers with zeros on the left or on the right. Exercises 11 to 15 study a rule $f$ chosen at random among all $m^m$ rules: how long is the loop and how many loops there are. Exercises 16 to 19 allow $X_{n+1}$ to depend on the last $k$ values, and exercise 23 gives a coding of all the rules by sequences. Exercises 13, 14, 19 and 21 are the hardest.

### Lean

The project tamnd/taocp-lean has no file for Volume 2 at the commit that the handbook reads: its Problems folder has only sections of Chapter 1. So nothing of this chapter is stated in Lean. A Lean model needs a finite type, a function $f$ on it, and the sequence `fun n => f^[n] x0`. Mathlib has `Function.minimalPeriod` and `Function.IsPeriodicPt`, which the theorem on loops would use. The tail and loop theorem, the middle-square table and Algorithm 3.1K are not stated in Lean yet. The table of the loops of the four-digit middle-square method is a finite computation, and a proof of it in Lean would be a proof with compiled evaluation, not a proof by hand.

### Notes and history

The book names tables of random digits (a table of $40000$ digits published in 1927), the first machine that made a table (1939), the Ferranti Mark I with an instruction that gave $20$ random bits, the RAND table of a million digits (1955) and the lottery machine ERNIE. It also reports that in the early 1950s a person tried four-digit middle-square numbers and found that most starts end in one loop, and that another person studied the method in the binary system with $20$ bits and found $13$ loops, the longest of length $142$. The table of eight loops above is the full answer for four decimal digits under the rule as stated here. The loop-finding algorithm is a standard one, often credited to R. W. Floyd, and exercise 3.1-7 gives a faster variant. The statement of the theorem on the loop is the first step of the theory of Section 3.2.1, which makes the loop as long as the set allows.
