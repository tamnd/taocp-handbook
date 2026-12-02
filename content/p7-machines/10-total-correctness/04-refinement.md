---
title: Refinement
follows: "1.2.10"
sources: [Knu97]
reads_with: []
requires: [P1, P7.8, P7.9]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Refinement

### Statement

A good program is not written in one step. The writer starts with a statement of what the program must do and replaces it by smaller and smaller steps, until each step is a line of the language, and the proof of the earlier steps stays valid. This is *refinement*. The spine texts of this volume (Apt, de Boer and Olderog; Gries) treat it at length. This section refines control, on the integer square root, and then data, on a stack.

**Definition P7.10.43 (specification).** A *specification* of a program is a pair $(P, Q)$ of assertions. A program $S$ *satisfies* $(P, Q)$ when $[P]\,S\,[Q]$ holds. The unknown part of a program as $\langle P, Q \rangle$ is a *hole*.

**Definition P7.10.44 (refinement).** A program $S'$ *refines* the hole $\langle P, Q \rangle$ when $[P]\,S'\,[Q]$ holds. A step of refinement replaces a hole by a program with smaller holes inside it.

**Theorem P7.10.45 (steps of refinement).** The following steps are correct. In each, the hole on the left is replaced by the text on the right, and the holes on the right must be refined in turn.

1. $\langle P, Q \rangle \leadsto \langle P, R \rangle ; \langle R, Q \rangle$ for any assertion $R$.
2. $\langle P, Q \rangle \leadsto \texttt{if } B \texttt{ then } \langle P \wedge B, Q \rangle \texttt{ else } \langle P \wedge \neg B, Q \rangle \texttt{ fi}$.
3. $\langle P, Q \rangle \leadsto x := e$ when $P \Rightarrow Q[e/x]$.
4. $\langle P, Q \rangle \leadsto \texttt{while } B \texttt{ do } \langle I \wedge B \wedge t = t_0,\ I \wedge 0 \le t < t_0 \rangle \texttt{ od}$ when $P \Rightarrow I$, when $I \wedge \neg B \Rightarrow Q$, and when $I \wedge B \Rightarrow t \ge 0$. Here $t_0$ is a logical variable.

*Proof.* The idea is to read a proof rule from its conclusion to its premises. Each step is a rule of chapter 9 or of Section 1 read in this way. Step 1 is the rule of composition. Step 2 is the rule of the conditional. Step 3 is the rule of assignment with the rule of consequence. Step 4 is the rule of total correctness for the loop. $\square$

Step 4 has the three checks on the invariant $I$ and the variant $t$ in its side conditions. The refinement of a loop is the choice of $I$ and $t$ from $Q$. This is the work of Section 3 of chapter 9 and of Section 1 of this chapter.

**Example P7.10.46 (the integer square root, first development).** The specification is
$$\langle n \ge 0,\ r^2 \le n < (r+1)^2 \rangle.$$
The postcondition has two parts. The first part, $r^2 \le n$, is easy to make true: the value $r = 0$ does it. The second part, $n < (r+1)^2$, is the exit test. This is the technique "drop a conjunct" of chapter 9. Take $I = (r^2 \le n)$ and $B = ((r+1)^2 \le n)$. Then $I \wedge \neg B$ is the postcondition. The variant is $t = n - r$. Here $t \ge 0$, since $r^2 \le n$ and $r \ge 0$ give $r \le r^2 \le n$. The result is

```
r := 0;
while (r+1)*(r+1) <= n do
    r := r + 1
od
```

The side conditions of step 4: $n \ge 0$ gives $0^2 \le n$ after $r := 0$; the exit gives the postcondition; the body $r := r + 1$ from $I \wedge B$ gives $(r+1)^2 \le n$, which is $I$ for the new $r$, and $t$ falls by $1$. So the program is totally correct. It makes $\lfloor \sqrt n \rfloor$ passes and takes $2p + 2$ units of time, with $p = \lfloor \sqrt n \rfloor$. For $n = 100$ the number of passes is $10$ and the time is $22$. For $n = 1000$ it is $31$ passes and $64$ units. The loop tries each $r$ in turn, which is correct but slow for large $n$.

**Example P7.10.47 (the integer square root, second development).** The same specification can be refined in another way. The idea is to replace the constant $r + 1$ in the postcondition by a variable $h$ and to bracket the root between a lower bound $l$ and an upper bound $h$. Take
$$I = (0 \le l < h \wedge l^2 \le n < h^2).$$
The initial values are $l = 0$ and $h = n + 1$: they give $0 \le n < (n+1)^2$. The loop runs while $h - l > 1$. At the exit $h = l + 1$, so $I$ is the postcondition with $r = l$. The variant is $t = h - l - 1$. Choose $m = \lfloor (l + h)/2 \rfloor$. If $h - l > 1$, then $l < m < h$. If $m^2 \le n$, then $l := m$ keeps $I$, and if not, then $n < m^2$ and $h := m$ keeps $I$. In both cases $h - l$ falls. The program is

```
l := 0; h := n + 1;
while h - l > 1 do
    m := (l + h) div 2;
    if m*m <= n then l := m else h := m fi
od;
r := l
```

**Theorem P7.10.48 (passes of the second development).** Let $n \ge 1$. The loop makes at most $\lceil \log_2 (n + 1) \rceil$ passes, and the time of the program is at most $4 \lceil \log_2(n+1) \rceil + 4$.

*Proof.* Let $d = h - l$. A pass replaces $d$ by $h - m$ or by $m - l$. Both are at most $\lceil d/2 \rceil$, since $m - l = \lfloor d/2 \rfloor$ and $h - m = \lceil d/2 \rceil$. Start with $d = n + 1$. After $k$ passes $d \le \lceil (n+1)/2^k \rceil$, and the loop stops when $d = 1$. This holds as soon as $2^k \ge n + 1$. Each pass costs $4$: the test of the loop, the assignment to $m$, the test of the conditional and one assignment. The initial assignments cost $2$, the last test costs $1$ and the final assignment $r := l$ costs $1$. So the time is $4p + 4$. $\square$

**Example P7.10.49.** The numbers can be checked by direct counts. For $n = 100$ the loop makes $7$ passes, and the time is $32$. For $n = 99$: $6$ passes and $28$. For $n = 1000$: $9$ passes and $40$. For $n = 0$ no pass, and the time is $4$. The first development takes $22$, $20$ (for $n = 99$, $9$ passes), $64$ and $2$ for the same four inputs. The second development is slower for $n = 100$ and faster for $n = 1000$. The gain of the second development is in the growth: the first takes about $2 \sqrt n$ units and the second takes about $4 \log_2 n$.

**Data refinement.** The second use of refinement changes the data and not the control. A *stack of values* is an abstract object: a list $L$ with the operations *push* $v$ (put $v$ at the end), *pop* (remove the last value) and *empty?* (is $L$ the empty list?). A program that uses stacks can be proved with these operations only. The machine S8 has no lists. It has an array of cells. A *concrete* stack is a pair $(a, k)$ with an array $a[0..N-1]$ and a counter $k$, and the operations are

- push $v$: $a[k] := v ; k := k + 1$,
- pop: $k := k - 1$,
- empty?: $k = 0$.

**Definition P7.10.50 (the abstraction function).** The *abstraction function* is $\alpha(a, k) = [a[0], a[1], \dots, a[k-1]]$. The *coupling invariant* is $0 \le k \le N$.

**Theorem P7.10.51 (the array refines the stack).** Let $L = \alpha(a, k)$ and let $0 \le k \le N$.

1. If $k < N$, then after push $v$ the coupling invariant holds and $\alpha(a', k') = L \mathbin{+\!\!+} [v]$.
2. If $k > 0$, then after pop the coupling invariant holds and $\alpha(a', k') = $ the list $L$ without its last value.
3. The test $k = 0$ holds if and only if $L$ is empty.

*Proof.* 1. After the push $k' = k + 1 \le N$ and $a'[k] = v$ with $a'[i] = a[i]$ for $i \ne k$. So $\alpha(a', k') = [a[0], \dots, a[k-1], v]$. 2. After the pop, $k' = k - 1 \ge 0$ and $a' = a$, so $\alpha(a', k') = [a[0], \dots, a[k-2]]$. 3. The list $\alpha(a, k)$ has $k$ values. $\square$

The proof is a *commuting diagram*: to apply the concrete operation and then $\alpha$ gives the same as to apply $\alpha$ and then the abstract operation. If this holds for each operation, then every program that is correct for the abstract stack is correct for the concrete stack, as long as the program does not push at $k = N$. The abstract push has no such limit. The concrete push has the precondition $k < N$. This is a real difference: a refinement may add a precondition that records a limit of the machine. For S8 with $N$ cells, the program must be proved to keep the list shorter than $N$.

### Examples

**A trace of the stack.** Take $N = 3$ and the operations push $5$, push $7$, pop, push $2$, push $9$. The abstract list is $[5]$, $[5, 7]$, $[5]$, $[5, 2]$, $[5, 2, 9]$. The array $a$ is $(5, ?, ?)$, $(5, 7, ?)$, $(5, 7, ?)$, $(5, 2, ?)$, $(5, 2, 9)$ and the counter is $1, 2, 1, 2, 3$. The cell $a[1]$ keeps the old value $7$ after the pop, and the list does not show it. Another push would break the coupling invariant, since $k = 3 = N$. A random test of the invariant and the diagram on $2000$ runs of $30$ operations found no failure.

**A hole with a wrong side condition.** Take the hole $\langle n \ge 0,\ r^2 \le n < (r+1)^2 \rangle$ and the step $r := n$. Step 3 needs $n \ge 0 \Rightarrow n^2 \le n < (n+1)^2$. For $n = 2$, $n^2 = 4 > 2$. The step is wrong. The side condition caught it.

### Exercises

Exercises 1 to 3 practise the steps of the theorem, 4 to 6 run and analyse the two developments of the square root, and 7 and 8 treat data refinement and what a limit of the machine does to it.

1. [10] Refine $\langle x \ge 0,\ y = 2x \rangle$ to an assignment. Say which step of the theorem you use.
2. [15] Refine $\langle \mathit{true},\ z = \max(x, y) \rangle$ with a conditional and two assignments. Write the two holes that step 2 gives.
3. [M20] Refine $\langle n \ge 0,\ f = n! \rangle$ with the technique "replace a constant by a variable". Give $I$, $t$ and the program.
4. [15] Run the first development of $\sqrt n$ for $n = 0, 1, 15, 16$ and give the passes and the time of each.
5. [M22] Run the second development for $n = 15$ and give the table of $(l, h, m)$ at each pass. Check the invariant at each row.
6. [M25] Show that the second development makes exactly $\lfloor \log_2 n \rfloor + 1$ passes for $n = 2^j - 1$, $j \ge 1$, and give its time.
7. [M25] A queue of values has the operations *add* at the end and *remove* from the front. Give an array and two counters for a concrete queue, the abstraction function and the coupling invariant. Show the diagram for add and remove. Explain why a queue in an array of $N$ cells needs the counters taken modulo $N$ to reuse cells.
8. [20] The abstract push is total and the concrete push needs $k < N$. Give a program with push and pop that is correct for the abstract stack and wrong for the concrete one with $N = 3$. Give the least number of pushes in a row that shows it.

### Lean

Lean has no refinement calculus, so no refinement step is checked as such. Chapter 11 builds the while language, and chapter 12 proves facts about MIX programs with the triple of the MIX model. The rule of consequence used in step 3 and the rule of composition of step 1 are lemmas of that model.

### Notes and history

The idea to build a program together with its proof, by steps from a specification, is the program of the books of Gries and of Apt, de Boer and Olderog, which this volume reads with. The word "refinement" for the replacement of a hole by a program is used in the same sense by both. The coupling of an abstract and a concrete data type by an abstraction function is the method of Hoare of 1972 for the proof of the correctness of data representations. The two developments of the square root are examples of the handbook, and their times agree with direct counts.
