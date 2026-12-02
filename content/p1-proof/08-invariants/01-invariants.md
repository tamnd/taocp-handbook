---
title: States and invariants
sources: [Vel19, LLM18]
reads_with: [LLM18:6.1, LLM18:6.2, Vel19:6.1]
requires: [P1.4, P1.7]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## States and invariants

### Statement

To prove something about a loop one has to say what the loop looks like at a given moment, and the values of its variables settle that.

**Definition P1.8.1 (state and pass).** The *state* of a computation is the list of the values of its variables. A loop of the form *while $B$ do $S$* tests the condition $B$ on the state. If $B$ is true, the body $S$ runs, which is one *pass*, and the test is made again on the new state. If $B$ is false, the loop *exits*. Write $s_0$ for the state before the first pass, and $s_k$ for the state after $k$ passes.

The passes cannot be listed, so what can be stated is a property of the state that survives one pass.

**Definition P1.8.2 (invariant).** A statement $I$ about the state is an *invariant* of the loop if two conditions hold. First, $I$ is true of $s_0$ (initialization). Second, for every state $s$ such that $I(s)$ and $B(s)$ are true, the state $s'$ after one pass has $I(s')$ true (maintenance).

An invariant is what an induction on the number of passes needs: initialization is the base case and maintenance is the step.

**Theorem P1.8.3 (the invariant principle).** Let $I$ be an invariant of the loop. Then $I(s_k)$ is true for every $k$ for which the state $s_k$ exists. If the loop exits, in the state $s_n$ after $n$ passes, then $I(s_n)$ and not $B(s_n)$ are both true.

*Proof.* Induct on $k$. For $k = 0$, $I(s_0)$ is true by initialization. Let $k \ge 0$ and let $I(s_k)$ be true, and suppose that the state $s_{k+1}$ exists. Then pass $k + 1$ was run, so $B(s_k)$ was true. Maintenance applied to $s = s_k$ gives $I(s_{k+1})$. If the loop exits after $n$ passes, then $I(s_n)$ is true by the first part, and the test failed on $s_n$, so $B(s_n)$ is false. $\square$

The theorem does not say that the loop exits; it speaks only of the states that occur. A proof that the loop gives the right answer if it exits is a proof of partial correctness, and the question of whether it exits is the subject of the next section.

**Definition P1.8.4 (partial correctness).** A loop with the precondition $P$ (true of the first state) and the postcondition $Q$ is *partially correct* if $Q$ holds whenever the loop exits. By the theorem, it is enough to find an invariant $I$ that is true initially, so that $I \land \lnot B$ implies $Q$.

A proof of a loop thus comes down to three short checks: initialization, maintenance, and the use at exit, which shows that $I \land \lnot B$ gives what is wanted. The examples that follow all have this shape. The first is a sum, where the invariant is a closed formula that the loop builds up one term at a time.

**Example P1.8.5 (the sum of squares).** The loop is: $s \gets 0$, $i \gets 1$; while $i \le n$: $s \gets s + i^2$, $i \gets i + 1$. Take the invariant, for $n \ge 0$,
$$I:\quad s = \frac{(i - 1)\, i\, (2i - 1)}{6} \ \text{ and } \ 1 \le i \le n + 1.$$
Initially $i = 1$ and $s = 0$, and the right side is $0$. For maintenance, let $I$ hold and let the pass run. The new values are $s' = s + i^2$ and $i' = i + 1$, and $(i' - 1)\, i'\, (2i' - 1)/6 = i(i + 1)(2i + 1)/6$, which equals $(i-1)i(2i-1)/6 + i^2$ since $i(i+1)(2i+1) - (i-1)i(2i-1) = i\,(2i^2 + 3i + 1 - 2i^2 + 3i - 1) = 6i^2$. A pass runs only when $i \le n$, so the new $i$ is at most $n + 1$. At exit $i > n$ and $i \le n + 1$, so $i = n + 1$ and $s = n(n + 1)(2n + 1)/6$. For $n = 10$ this gives $385$.

Next is a loop whose invariant is a relation among three variables, and which saves multiplications.

**Example P1.8.6 (a power by squaring).** To compute $x^n$ for a natural number $n$: $r \gets 1$, $b \gets x$, $e \gets n$; while $e > 0$: if $e$ is odd, $r \gets r \cdot b$; then $b \gets b \cdot b$ and $e \gets \lfloor e / 2 \rfloor$. The invariant is
$$I:\quad r \cdot b^{e} = x^{n}.$$
Initially $1 \cdot x^n = x^n$. For maintenance, if $e = 2h$ the pass gives $r \cdot (b^2)^h = r\, b^{e}$. If $e = 2h + 1$ it gives $(r b)(b^2)^h = r\, b^{2h+1} = r\, b^e$. At exit $e = 0$, so $r = r \cdot b^0 = x^n$. For $x = 3$ and $n = 13$ the loop takes $4$ passes and gives $1594323 = 3^{13}$, where the plain loop would take $13$ multiplications.

The same device, a quantity that stays equal to the target, works for multiplication built from additions and halvings.

**Example P1.8.7 (multiplication by doubling).** To compute $m n$ from additions, doubling and halving: $x \gets m$, $y \gets n$, $z \gets 0$; while $y > 0$: if $y$ is odd, $z \gets z + x$ and $y \gets y - 1$; otherwise $x \gets 2x$ and $y \gets y / 2$. The invariant is $z + x y = m n$. Initially $0 + m n = m n$. In the odd case $(z + x) + x (y - 1) = z + x y$. In the even case $z + (2x)(y/2) = z + x y$. At exit $y = 0$, so $z = m n$. For $m = 37$ and $n = 25$ the loop takes $7$ passes and gives $925$.

In division with remainder the equation holds throughout, and the exit test supplies the inequality.

**Example P1.8.8 (division with remainder).** For $m \ge 0$ and $n > 0$: $q \gets 0$, $r \gets m$; while $r \ge n$: $r \gets r - n$, $q \gets q + 1$. The invariant is $m = q n + r$ with $r \ge 0$. Initially $m = 0 \cdot n + m$. A pass keeps $q n + r$ unchanged and keeps $r \ge 0$, since it ran only when $r \ge n$. At exit $r < n$, so $m = q n + r$ with $0 \le r < n$, which is the division theorem of Chapter 5.

### Proof

Finding an invariant is the hard part, and a method that usually works is to run the loop by hand on a small input and write the state after each pass; a relation among the variables that has the same value in each row is a candidate. For the power loop with $x = 3$ and $n = 13$ the states $(r, b, e)$ are $(1, 3, 13)$, $(3, 9, 6)$, $(3, 81, 3)$, $(243, 6561, 1)$ and $(1594323, 43046721, 0)$, and the product $r\, b^e$ is $3^{13}$ in every row.

A candidate must still pass two tests. It must be preserved by a pass, and together with $\lnot B$ it must give the postcondition. A true statement that is preserved can fail the second test: in the power loop, $r \ge 1$ is an invariant, and it says nothing about $x^n$ at exit. The opposite failure is the lesson of Chapter 4 on stronger claims: the statement that is easiest to use is often too weak to be maintained, and it has to be strengthened until both tests pass.

The Fibonacci loop shows this.

**Example P1.8.9 (a claim that is too weak).** Let the loop compute the Fibonacci number $F_n$: $u \gets 0$, $v \gets 1$, $k \gets 0$; while $k < n$: $(u, v, k) \gets (v, u + v, k + 1)$. The claim "$u = F_k$" is what is wanted at exit, but a pass takes $u' = v$, and the claim for $u'$ says $v = F_{k+1}$, which the claim itself does not give. The invariant that works is the pair of statements $u = F_k$ and $v = F_{k+1}$ together. Initially $0 = F_0$ and $1 = F_1$. A pass gives $u' = v = F_{k+1}$ and $v' = u + v = F_k + F_{k+1} = F_{k+2}$. At exit $k = n$ and $u = F_n$. For $n = 10$ the loop gives $55$ in $10$ passes.

A game or a process that repeats a step has an invariant when some quantity is unchanged by the step, and the proof is the same induction on the number of steps.

**Example P1.8.10 (a game on a board).** The numbers $1, 2, \dots, n$ are written on a board. A step erases two numbers $a$ and $b$ and writes $|a - b|$. After $n - 1$ steps one number is left. Claim: its parity is the parity of $n(n + 1)/2$. The invariant is the parity of the sum of the numbers on the board. Since $|a - b| \equiv a + b \pmod 2$, a step replaces $a + b$ in the sum by a number of the same parity, so the parity of the sum does not change. At the start the sum is $n(n+1)/2$. For $n = 7$ the sum is $28$, which is even, so the last number can never be $1$. For $n = 5$ it is $15$, odd, so the last number is odd.

An invariant can also be a congruence, as in the digit sum, where each pass discards a multiple of $9$.

**Example P1.8.11 (the digit sum).** Let $S(N)$ be the sum of the decimal digits of $N$. The loop is: $s \gets 0$, $n \gets N$; while $n > 0$: $s \gets s + (n \bmod 10)$, $n \gets \lfloor n / 10 \rfloor$. The invariant is $s + n \equiv N \pmod 9$. In a pass, write $n = 10 q + d$. The new sum $s + d + q$ differs from $s + n = s + 10 q + d$ by $9q$, so the residue mod $9$ is kept. At exit $n = 0$, so $S(N) \equiv N \pmod 9$. For $N = 98765$ the digit sum is $35$, and both $98765$ and $35$ leave the remainder $8$ on division by $9$.

### Examples

The first loop is a search, where the invariant says that the answer is correct for the part of the list already seen.

**Example P1.8.12 (the maximum of a list).** For a list $a_1, \dots, a_n$ with $n \ge 1$: $m \gets a_1$, $i \gets 2$; while $i \le n$: if $a_i > m$ then $m \gets a_i$; $i \gets i + 1$. The invariant is $m = \max(a_1, \dots, a_{i-1})$ with $2 \le i \le n + 1$. Initially $m = a_1 = \max(a_1)$. In a pass, the new value is $\max(m, a_i) = \max(a_1, \dots, a_i)$. At exit $i = n + 1$ and $m = \max(a_1, \dots, a_n)$.

The second has an invariant that is an inequality, which the exit test sharpens into a pair.

**Example P1.8.13 (the integer square root).** For $n \ge 0$: $a \gets 0$; while $(a + 1)^2 \le n$: $a \gets a + 1$. The invariant is $a^2 \le n$. Initially $0 \le n$. A pass runs only when $(a+1)^2 \le n$, which is the new $a'^2 \le n$. At exit $(a + 1)^2 > n$ also holds, so $a^2 \le n < (a + 1)^2$ and $a = \lfloor \sqrt n \rfloor$. For $n = 1000$ the loop takes $31$ passes and gives $31$.

What an invariant cannot do is shown by a loop that never exits, which satisfies every postcondition vacuously.

**Example P1.8.14 (a loop that never exits).** The loop *while $i \ne 10$ do $i \gets i + 2$*, started with $i = 1$, has the invariant "$i$ is odd". At exit $i = 10$ would hold, which contradicts the invariant, so the loop can never exit. A proof of partial correctness is then true for the empty reason, since there is no exit at which the postcondition could fail. This is why the next section adds the proof that a loop ends.

### Exercises

Exercises 1 to 5 apply the three checks to the loops of the text; Exercise 2 asks for the table that the search for an invariant begins with. Exercises 6 and 7 use invariants for a game and for a congruence, and Exercise 8 for a search. Exercises 9 and 10 test the proofs of the section: the induction behind the invariant principle, and why a weak claim is not maintained.

1. [10] For the loop $s \gets 0$, $i \gets 1$; while $i \le n$: $s \gets s + i$, $i \gets i + 1$, give an invariant and prove that $s = n(n + 1)/2$ at exit.
2. [12] Run the power loop of the text for $x = 2$ and $n = 10$, and write the state $(r, b, e)$ at the start of each pass.
3. [14] Carry out the three checks (initialization, maintenance, use at exit) for the multiplication loop with the invariant $z + xy = mn$.
4. [14] Prove the loop for the integer square root, and find the number of passes for $n = 1000$.
5. [15] Prove the loop for division with remainder, with the invariant $m = qn + r$ and $r \ge 0$.
6. [M18] Numbers $1, \dots, n$ are on a board, and a step replaces $a$ and $b$ by $|a - b|$. Prove that the last number has the parity of $n(n+1)/2$, and decide whether the last number can be $1$ when $n = 7$.
7. [M20] Prove by an invariant that the digit sum $S(N)$ satisfies $S(N) \equiv N \pmod 9$, and use it to prove that $N$ is divisible by $9$ iff $S(N)$ is.
8. [M22] Prove the loop for the maximum of a list, with the invariant of the text.
9. [M25] Prove the invariant principle in the form: if $I$ is an invariant, then for all $k$ such that $s_k$ exists, $I(s_k)$ holds, by induction on $k$. Write the induction as the proof of a statement $P(k)$, and say which hypothesis of the definition is used in the base case and in the step.
10. [M25] Prove the loop for the Fibonacci numbers, and show that the claim "$u = F_k$" alone is not an invariant by giving a state in which $u = F_k$ holds and $u' \ne F_{k+1}$ after one pass.

### Lean

To prove a loop correct in Lean, write it as a recursive function whose arguments are the variables. The invariant then becomes a lemma about the function. For the power loop with the three arguments $r$, $b$ and $e$, the lemma says that the value of the function is $r \cdot b^e$. It is proved by strong induction on $e$, because the recursive call has $e / 2$, and the arithmetic of division and remainder is closed by the tactic `omega`. Chapter 9 gives the code. The project's Lean file for Section 1.2.1 carries the same method to the extended Euclid algorithm: it has an invariant `AlgInv` and a variant `phi`, which Section 3 describes.

### Notes and history

The idea of proving a program by statements attached to its points is due to Goldstine and von Neumann (1947), who drew flow charts with assertions, and to Floyd (1967) and Hoare (1969), who made the method general. TAOCP uses it in Section 1.2.1, where the assertions are written on the arrows of a flow chart, as Section 3 of this chapter describes. The word *invariant* for a statement that a loop keeps true is now used in all textbooks, including Lehman, Leighton and Meyer, where the same method is applied to state machines.
